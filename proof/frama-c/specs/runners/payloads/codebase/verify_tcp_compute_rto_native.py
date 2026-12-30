"""ASan/UBSan checks of TCP RTT arithmetic, branch guards and complete Socket frames."""
import argparse,pathlib,json,sys,shlex
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'core__net.c';src=profile/'native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include "core/tcp_misc.h"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(sizeof(systime_t)==4 && sizeof(bool_t)==4 && TCP_MIN_RTO==1000 && TCP_MAX_RTO==60000 && TCP_TRACE_LEVEL==0,"Reviewed profile");
_Static_assert(OS_SYSTICKS_TO_MS(UINT32_MAX)==UINT32_MAX,"Identity no-RTOS conversion");
static Socket state,expected;
static unsigned long calls;
static uint32_t wrap(uint64_t n){return (uint32_t)(n % UINT64_C(4294967296));}
static void check(int32_t busy,uint32_t ack,uint32_t seq,uint32_t start,uint32_t ticks,uint32_t smoothed,uint32_t variance,uint32_t timeout){
 memset(&state,0x39,sizeof state);state.rttBusy=busy;state.sndUna=ack;state.rttSeqNum=seq;state.rttStartTime=start;state.srtt=smoothed;state.rttvar=variance;state.rto=timeout;memcpy(&expected,&state,sizeof state);
 uint32_t distance=wrap(UINT64_C(4294967296)+ack-seq);bool_t active=busy!=0 && distance!=0 && distance<UINT32_C(2147483648);
 if(active){
  uint32_t measured=wrap(UINT64_C(4294967296)+ticks-start);
  if(smoothed==0 && variance==0){expected.srtt=measured;expected.rttvar=measured/2;}
  else{uint32_t delta=measured>=smoothed?measured-smoothed:smoothed-measured;expected.rttvar=wrap((uint64_t)variance*3+delta)/4;expected.srtt=wrap((uint64_t)smoothed*7+measured)/8;}
  uint32_t value=wrap((uint64_t)expected.srtt+(uint64_t)expected.rttvar*4);expected.rto=value<1000?1000:value>60000?60000:value;expected.rttBusy=0;
 }
 systemTicks=ticks;bool_t result=tcpComputeRto(&state);calls++;
 assert(result==active && !memcmp(&state,&expected,sizeof state) && systemTicks==ticks);
}
int main(void){
 const uint32_t distances[]={0,1,UINT32_C(2147483647),UINT32_C(2147483648),UINT32_C(2147483649),UINT32_MAX};
 const int32_t busy[]={0,INT32_MIN,INT32_MAX};
 for(uint32_t bits=0;bits<65536;bits++)for(unsigned d=0;d<6;d++)for(unsigned k=0;k<3;k++)for(unsigned first=0;first<2;first++){
  uint32_t pattern=bits*65537U;check(busy[k],pattern+distances[d],pattern,~pattern,pattern,first?0:pattern,first?0:~pattern,17);
 }
 const uint32_t edges[]={0,1,999,1000,1001,59999,60000,60001,UINT32_C(2147483647),UINT32_C(2147483648),UINT32_MAX-1,UINT32_MAX};
 for(unsigned a=0;a<12;a++)for(unsigned s=0;s<12;s++)for(unsigned v=0;v<12;v++)for(unsigned t=0;t<12;t++)check(-17,0,UINT32_MAX,edges[a],edges[t],edges[s],edges[v],UINT32_MAX);
 static const Socket readonly_idle={.rttBusy=0};assert(tcpComputeRto((Socket *)&readonly_idle)==FALSE);calls++;
 static const Socket readonly_pending={.rttBusy=-17,.sndUna=0,.rttSeqNum=0};assert(tcpComputeRto((Socket *)&readonly_pending)==FALSE);calls++;
 assert(calls==2380034UL);printf("actual_calls=%lu; wrap-aware sequence and clock arithmetic, fullwidth estimator patterns, boundary combinations, read-only inactive inputs and complete frames passed\n",calls);
}
''');extra={src,control,pathlib.Path(__file__),run/'run-inputs.json',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['core/tcp_misc.c','../Common/os_port_none.c','-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');assert 'actual_calls=2380034;' in (w/'run.log').read_text();v.write_json(w/'result.json',{'actual_calls':2380034,'scope':'Original TCP body and actual no-RTOS clock with identity tick conversion; modulo arithmetic oracle,65536 patterns,6 modular sequence distances,3 full signed busy states,first/subsequent estimates,12^4 clock/estimator boundaries,readonly inactive cases and full Socket byte frames. Single-thread stable tick input; no asynchronous-clock claim.'});print((w/'run.log').read_text(),flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
