"""ASan/UBSan checks of original TCP send-window and actual persist/timer/clock bodies."""
import argparse,pathlib,json,sys,shlex
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'core__net.c';src=profile/'native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include "core/tcp_misc.h"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(sizeof(systime_t)==4 && sizeof(bool_t)==4 && TCP_DEFAULT_PROBE_INTERVAL==1000 && TCP_WINDOW_SCALE_SUPPORT==ENABLED,"Reviewed profile");
_Static_assert(OS_SYSTICKS_TO_MS(UINT32_MAX)==UINT32_MAX,"Identity no-RTOS conversion");
static Socket state,expected;
static unsigned long calls;
static int nonnegative(uint32_t a,uint32_t b){return (uint32_t)(a-b)<UINT32_C(2147483648);}
static void check(uint16_t offered,uint8_t shift,uint32_t oldseq,uint32_t oldack,uint32_t seq,uint32_t ack,uint32_t current,uint32_t maximum,uint32_t ticks,unsigned offset){
 union {TcpHeader header; unsigned char bytes[sizeof(TcpHeader)+4];} packet;
 TcpHeader *h=(TcpHeader *)(packet.bytes+offset);
 memset(&packet,0x71,sizeof packet);h->window=offered;h->seqNum=seq;h->ackNum=ack;
 unsigned char previous_packet[sizeof packet];memcpy(previous_packet,&packet,sizeof packet);
 memset(&state,0x39,sizeof state);state.sndWndShift=shift;state.sndWl1=oldseq;state.sndWl2=oldack;state.sndWnd=current;state.maxSndWnd=maximum;memcpy(&expected,&state,sizeof state);
 uint32_t window=(uint32_t)((uint64_t)offered*((uint64_t)1<<shift));
 int same=seq==oldseq && ack==oldack;
 int progress=!same && nonnegative(seq,oldseq) && nonnegative(ack,oldack);
 int update=(same && window>current)||progress;
 if(update){expected.sndWnd=window;expected.sndWl1=seq;expected.sndWl2=ack;expected.maxSndWnd=window>maximum?window:maximum;}
 if(progress && window==0 && current!=0){expected.wndProbeCount=0;expected.wndProbeInterval=1000;expected.persistTimer.startTime=ticks;expected.persistTimer.interval=1000;expected.persistTimer.running=TRUE;}
 systemTicks=ticks;tcpUpdateSendWindow(&state,h);calls++;
 assert(!memcmp(&state,&expected,sizeof state) && !memcmp(&packet,previous_packet,sizeof packet) && systemTicks==ticks);
}
int main(void){
 const uint32_t distances[]={0,1,UINT32_C(2147483647),UINT32_C(2147483648),UINT32_C(2147483649),UINT32_MAX};
 for(uint32_t bits=0;bits<65536;bits++)for(unsigned shift=0;shift<32;shift++){
  uint32_t pattern=bits*65537U;
  unsigned d=bits%6,e=(bits/6)%6;
  check((uint16_t)bits,(uint8_t)shift,pattern,~pattern,pattern+distances[d],~pattern+distances[e],pattern,~pattern,pattern,0);
 }
 const uint16_t windows[]={0,1,2,32767,32768,65534,65535};
 const uint32_t limits[]={0,1,65535,65536,UINT32_C(2147483647),UINT32_C(2147483648),UINT32_MAX};
 const unsigned offsets[]={0,1,3};
 for(unsigned w=0;w<7;w++)for(unsigned shift=0;shift<32;shift++)for(unsigned d=0;d<6;d++)for(unsigned e=0;e<6;e++)for(unsigned c=0;c<7;c++)for(unsigned o=0;o<3;o++)
  check(windows[w],shift,UINT32_MAX,UINT32_C(2147483648),UINT32_MAX+distances[d],UINT32_C(2147483648)+distances[e],limits[c],limits[6-c],limits[c],offsets[o]);
 static const Socket readonly_stale={.sndWndShift=31,.sndWl1=1};static const TcpHeader stale={.seqNum=0,.window=2};tcpUpdateSendWindow((Socket *)&readonly_stale,&stale);calls++;
 static const Socket readonly_equal={.sndWndShift=31,.sndWl1=0,.sndWl2=0,.sndWnd=UINT32_MAX};static const TcpHeader equal={.seqNum=0,.ackNum=0,.window=2};tcpUpdateSendWindow((Socket *)&readonly_equal,&equal);calls++;
 assert(calls==2266498UL);printf("actual_calls=%lu; all scaled shift counts, full uint16 windows, modular sequence boundaries, wrap-to-zero persist paths, packed offsets, readonly inactive cases and complete frames passed\n",calls);
}
''');extra={src,control,pathlib.Path(__file__),run/'run-inputs.json',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['core/tcp_misc.c','core/net_misc.c','../Common/os_port_none.c','-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');assert 'actual_calls=2266498;' in (w/'run.log').read_text();v.write_json(w/'result.json',{'actual_calls':2266498,'scope':'Original TCP send-window, persist, net timer and no-RTOS clock bodies. All uint16 window values and all 32 defined shifts; modular sequence boundary combinations, zero-window persist, packed offsets, readonly inactive paths, whole Socket and packet frames. Stable single-thread clock; no concurrent-clock claim.'});print((w/'run.log').read_text(),flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
