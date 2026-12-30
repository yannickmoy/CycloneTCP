"""Check actual NTP timeout/retry behavior, modulo doubling and full frames."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'nts__nts_client_misc.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "nts/nts_client_misc.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#if !defined(USE_NO_RTOS) || NET_RTOS_SUPPORT != DISABLED || defined(__linux__) || defined(__FreeBSD__) || defined(_WIN32)
#error Requires actual no-RTOS branch and pinned clock
#endif
_Static_assert(sizeof(systime_t)==4 && (systime_t)-1>0 && OS_SYSTICKS_TO_MS(123)==123 && NTS_CLIENT_MAX_NTP_RETRANSMIT_TIMEOUT==15000,"Reviewed clock/cap profile");
static uint32_t mod32(uint64_t n){return (uint32_t)(n%UINT64_C(4294967296));}
static int expired(uint32_t tick,uint32_t start,uint32_t limit){uint64_t deadline=((uint64_t)start+limit)%UINT64_C(4294967296);uint64_t d=((uint64_t)tick+UINT64_C(4294967296)-deadline)%UINT64_C(4294967296);return d<UINT64_C(2147483648);}
int main(void){
 NtsClientContext c,expected;unsigned long count=0,timeouts=0,blocked=0,retries=0;uint32_t deltas[]={0,UINT32_MAX,0x7fffffffU,0x80000000U};
 for(unsigned part=0;part<3;part++)for(uint32_t seed=0;seed<256;seed++)for(unsigned li=0;li<6;li++)for(unsigned ri=0;ri<8;ri++)for(unsigned edge=0;edge<8;edge++){
  uint32_t start=part==0?seed:part==1?seed*0x01010101U:UINT32_MAX-seed;
  uint32_t limits[]={0,1,UINT32_MAX,0x80000000U,seed*0x01010101U,7};uint32_t retryLimits[]={0,1,UINT32_MAX,0x80000000U,15000,15001,0x7fffffffU,seed*0x01010101U};
  uint32_t retryStart=mod32((uint64_t)start+0x80000001U);uint32_t tick=mod32((uint64_t)(edge<4?mod32((uint64_t)start+limits[li]):mod32((uint64_t)retryStart+retryLimits[ri]))+deltas[edge%4]);
  memset(&c,(unsigned char)seed,sizeof c);c.startTime=start;c.timeout=limits[li];c.retransmitStartTime=retryStart;c.retransmitTimeout=retryLimits[ri];memcpy(&expected,&c,sizeof c);systemTicks=tick;error_t wanted;
  if(expired(tick,start,limits[li])){wanted=ERROR_TIMEOUT;timeouts++;}
  else if(expired(tick,retryStart,retryLimits[ri])){wanted=NO_ERROR;retries++;uint32_t doubled=mod32((uint64_t)retryLimits[ri]*2);expected.retransmitTimeout=doubled<15000?doubled:15000;expected.state=NTS_CLIENT_STATE_NTP_SENDING;expected.timestamp=tick;}
  else{wanted=ERROR_WOULD_BLOCK;blocked++;}
  assert(ntsClientCheckNtpTimeout(&c)==wanted);count++;assert(memcmp(&c,&expected,sizeof c)==0);assert(systemTicks==tick);
 }
 {NtsClientContext fresh;fresh.startTime=0;fresh.timeout=0;fresh.retransmitStartTime=0;fresh.retransmitTimeout=7;systemTicks=0;assert(ntsClientCheckNtpTimeout(&fresh)==ERROR_TIMEOUT);assert(fresh.retransmitTimeout==7);count++;}
 {NtsClientContext fresh;fresh.startTime=0;fresh.timeout=1;fresh.retransmitStartTime=0;fresh.retransmitTimeout=1;systemTicks=0;assert(ntsClientCheckNtpTimeout(&fresh)==ERROR_WOULD_BLOCK);assert(fresh.retransmitTimeout==1);count++;}
 {NtsClientContext fresh;fresh.startTime=0;fresh.timeout=1;fresh.retransmitStartTime=0;fresh.retransmitTimeout=0;systemTicks=0;assert(ntsClientCheckNtpTimeout(&fresh)==NO_ERROR);assert(fresh.retransmitTimeout==0 && fresh.state==NTS_CLIENT_STATE_NTP_SENDING && fresh.timestamp==0);count++;}
 {NtsClientContext fresh;fresh.startTime=0;fresh.timeout=1;fresh.retransmitStartTime=0x80000000U;fresh.retransmitTimeout=0x80000000U;systemTicks=0;assert(ntsClientCheckNtpTimeout(&fresh)==NO_ERROR);assert(fresh.retransmitTimeout==0 && fresh.state==NTS_CLIENT_STATE_NTP_SENDING && fresh.timestamp==0);count++;}
 {NtsClientContext fresh;fresh.startTime=0;fresh.timeout=1;fresh.retransmitStartTime=1;fresh.retransmitTimeout=UINT32_MAX;systemTicks=0;assert(ntsClientCheckNtpTimeout(&fresh)==NO_ERROR);assert(fresh.retransmitTimeout==15000 && fresh.state==NTS_CLIENT_STATE_NTP_SENDING && fresh.timestamp==0);count++;}
 assert(count==294917 && timeouts && blocked && retries);printf("actual_calls=%lu; primary_timeout=%lu; would_block=%lu; retransmit=%lu; five minimal cases; modulo oracle and complete frames passed\n",count,timeouts,blocked,retries);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__),run/'run-inputs.json'};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before);a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['../Common/os_port_none.c','-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();m=re.search(r'actual_calls=(\d+); primary_timeout=(\d+); would_block=(\d+); retransmit=(\d+);',text);assert m;v.write_json(out/'result.json',{'actual_calls':int(m[1]),'primary_timeout':int(m[2]),'would_block':int(m[3]),'retransmit':int(m[4]),'minimal_controls':5,'scope':'Three timestamp partitions, all256 old context byte patterns, six primary timeout and eight retransmission timeout choices, eight signed-boundary offsets, all three return paths; five minimally initialized controls including uint32 doubling overflow. Independent uint64 modulo/sign-threshold oracle, complete context/tick frames, actual clock and state helper; sequential no-RTOS only.'});print(text)
