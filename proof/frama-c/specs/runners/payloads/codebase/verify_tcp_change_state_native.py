"""ASan/UBSan original TCP state changes and zero-mask event helper, without callee traps."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'core__net.c';src=profile/'native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include "core/tcp_misc.h"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(sizeof(TcpState)==4 && sizeof(size_t)==8,"Reviewed profile");
static Socket s,expected;static NetInterface iface,expected_iface;static TcpSynQueueItem opaque;static unsigned long calls;
static void check(uint32_t bits,unsigned full,unsigned previous){
 memset(&s,0x39,sizeof s);memset(&iface,0x75,sizeof iface);
 TcpState next=(TcpState)(full?bits*65537U:bits);TcpState old=(TcpState)(previous==0?TCP_STATE_LAST_ACK:previous==1?TCP_STATE_TIME_WAIT:previous==2?TCP_STATE_CLOSED:previous==3?TCP_STATE_ESTABLISHED:previous==4?bits*65537U:UINT32_MAX);
 s.state=old;s.eventMask=0;s.closedFlag=(int32_t)(bits*65537U);s.resetFlag=(int32_t)~(bits*65537U);
 s.sndUser=full?0:bits*65537U;s.sndNxt=~(bits*65537U);s.sndUna=bits*65537U+1U;s.txBufferSize=full?SIZE_MAX:(size_t)bits*UINT64_C(0x100000001);s.rcvUser=full?UINT32_MAX:bits;s.synQueue=full?&opaque:NULL;s.interface=previous%2?&iface:NULL;iface.linkState=(int32_t)(bits*65537U);s.userEvent=(OsEvent *)&iface.linkState;
 memcpy(&expected,&s,sizeof s);memcpy(&expected_iface,&iface,sizeof iface);expected.state=next;expected.eventFlags=0;
 if(next==TCP_STATE_CLOSED){if(old==TCP_STATE_LAST_ACK || old==TCP_STATE_TIME_WAIT)expected.closedFlag=TRUE;else expected.resetFlag=TRUE;}
 tcpChangeState(&s,next);assert(!memcmp(&s,&expected,sizeof s) && !memcmp(&iface,&expected_iface,sizeof iface));calls++;
}
int main(void){
 for(uint32_t bits=0;bits<65536;bits++)for(unsigned full=0;full<2;full++)for(unsigned previous=0;previous<6;previous++)check(bits,full,previous);
 Socket fresh;fresh.interface=NULL;fresh.eventMask=0;tcpChangeState(&fresh,TCP_STATE_SYN_SENT);assert(fresh.state==TCP_STATE_SYN_SENT && fresh.eventFlags==0);calls++;
 Socket proper;proper.state=TCP_STATE_LAST_ACK;proper.interface=NULL;proper.eventMask=0;tcpChangeState(&proper,TCP_STATE_CLOSED);assert(proper.state==TCP_STATE_CLOSED && proper.closedFlag==TRUE && proper.eventFlags==0);calls++;
 Socket reset;reset.state=(TcpState)UINT32_MAX;reset.interface=NULL;reset.eventMask=0;tcpChangeState(&reset,TCP_STATE_CLOSED);assert(reset.state==TCP_STATE_CLOSED && reset.resetFlag==TRUE && reset.eventFlags==0);calls++;
 Socket listener;TcpSynQueueItem partial_queue;static const NetInterface readonly_iface={.linkState=-1};listener.interface=(NetInterface *)&readonly_iface;listener.eventMask=0;listener.synQueue=&partial_queue;listener.userEvent=(OsEvent *)&readonly_iface.linkState;tcpChangeState(&listener,TCP_STATE_LISTEN);assert(listener.state==TCP_STATE_LISTEN && listener.eventFlags==0 && readonly_iface.linkState==-1);calls++;
 printf("actual_calls=%lu; fullwidth old/new states,conditional flags,zero mask,unused event alias,opaque queue,readonly and partial inputs,complete frames passed\n",calls);
}
''');extra={src,control,pathlib.Path(__file__),run/'run-inputs.json',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['core/tcp_misc.c','../Common/os_port_none.c','-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');text=(w/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m;v.write_json(w/'result.json',{'actual_calls':int(m[1]),'scope':'Actual state-change and event-update source, zero mask, original no-RTOS osSetEvent body linked but never called. Complete Socket/interface frames, no trapped or omitted functions.'});print(text,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
