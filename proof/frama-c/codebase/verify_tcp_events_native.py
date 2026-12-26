"""ASan/UBSan original TCP event updates with a zero event mask and actual no-RTOS stores linked."""
import argparse,pathlib,json,sys,shlex,subprocess,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'core__net.c';src=profile/'native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include "core/tcp_misc.h"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(sizeof(OsEvent)==4 && sizeof(TcpState)==4 && sizeof(size_t)==8,"Reviewed profile");
static Socket socket_state,socket_expected;static NetInterface iface,iface_expected;static TcpSynQueueItem opaque;static unsigned long calls;
static void check(uint32_t bits,unsigned full,unsigned linked,unsigned pattern){
 memset(&socket_state,0x39,sizeof socket_state);memset(&iface,0x75,sizeof iface);
 socket_state.state=(TcpState)(full?bits*65537U:bits);socket_state.eventMask=0;
 socket_state.sndUser=pattern?0:bits*65537U;socket_state.sndNxt=~(bits*65537U);socket_state.sndUna=bits*65537U+1U;
 socket_state.txBufferSize=pattern?SIZE_MAX:(size_t)bits*UINT64_C(0x100000001);socket_state.rcvUser=pattern?UINT32_MAX:bits;
 socket_state.synQueue=pattern?&opaque:NULL;socket_state.interface=linked?&iface:NULL;
 iface.linkState=(int32_t)(bits*65537U);socket_state.userEvent=(OsEvent *)&iface.linkState;
 memcpy(&socket_expected,&socket_state,sizeof socket_state);socket_expected.eventFlags=0;memcpy(&iface_expected,&iface,sizeof iface);
 tcpUpdateEvents(&socket_state);assert(!memcmp(&socket_state,&socket_expected,sizeof socket_state) && !memcmp(&iface,&iface_expected,sizeof iface));calls++;
}
int main(void){
 for(uint32_t bits=0;bits<65536;bits++)for(unsigned full=0;full<2;full++)for(unsigned linked=0;linked<2;linked++)for(unsigned pattern=0;pattern<2;pattern++)check(bits,full,linked,pattern);
 Socket partial;partial.state=TCP_STATE_CLOSED;partial.eventMask=0;partial.interface=NULL;tcpUpdateEvents(&partial);assert(partial.eventFlags==0);calls++;
 Socket listener;TcpSynQueueItem partial_queue;listener.state=TCP_STATE_LISTEN;listener.eventMask=0;listener.interface=NULL;listener.synQueue=&partial_queue;tcpUpdateEvents(&listener);assert(listener.eventFlags==0);calls++;
 static const NetInterface readonly_iface={.linkState=-1};partial.interface=(NetInterface *)&readonly_iface;partial.userEvent=(OsEvent *)&readonly_iface.linkState;tcpUpdateEvents(&partial);assert(partial.eventFlags==0 && readonly_iface.linkState==-1);calls++;
 printf("actual_calls=%lu; fullwidth state/window/buffer/link patterns,zero mask,unused event alias,opaque queue,readonly and partial inputs,complete frames passed\n",calls);
}
''');extra={src,control,pathlib.Path(__file__),run/'run-inputs.json',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['core/tcp_misc.c','../Common/os_port_none.c','-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');text=(w/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m;v.write_json(w/'result.json',{'actual_calls':int(m[1]),'scope':'Actual source, zero event mask, full original no-RTOS osSetEvent body linked but never called. Complete Socket/interface frames, no trapped or omitted functions.'});print(text,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
