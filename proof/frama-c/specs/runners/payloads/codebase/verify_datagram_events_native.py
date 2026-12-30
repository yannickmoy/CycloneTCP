"""Original UDP/raw event updates under a zero mask, with complete frames."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'core__net.c';src=profile/'native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include "core/raw_socket.h"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(UDP_SUPPORT==ENABLED && RAW_SOCKET_SUPPORT==ENABLED,"Both backends enabled");
static Socket sock,expected;static NetInterface iface,iface_before;static SocketQueueItem opaque,opaque_before;static unsigned long udp_calls,raw_calls;
static void check(uint32_t bits,unsigned pattern,unsigned operation){
 memset(&sock,(bits+17)&255,sizeof sock);memset(&iface,(bits+11)&255,sizeof iface);memset(&opaque,(bits+7)&255,sizeof opaque);sock.eventMask=0;sock.eventFlags=bits;sock.interface=pattern&1?&iface:NULL;iface.linkState=(int32_t)bits;sock.receiveQueue=pattern&2?&opaque:NULL;
 memcpy(&expected,&sock,sizeof sock);memcpy(&iface_before,&iface,sizeof iface);memcpy(&opaque_before,&opaque,sizeof opaque);expected.eventFlags=0;
 if(operation){rawSocketUpdateEvents(&sock);raw_calls++;}else{udpUpdateEvents(&sock);udp_calls++;}
 assert(!memcmp(&sock,&expected,sizeof sock));assert(!memcmp(&iface,&iface_before,sizeof iface));assert(!memcmp(&opaque,&opaque_before,sizeof opaque));
}
int main(void){
 for(uint32_t i=0;i<65536;i++)for(unsigned p=0;p<4;p++)for(unsigned op=0;op<2;op++)check(p&1?~(i*65537U):i*65537U,p,op);
 Socket partial;partial.eventMask=0;partial.interface=NULL;partial.receiveQueue=NULL;udpUpdateEvents(&partial);udp_calls++;assert(partial.eventFlags==0);rawSocketUpdateEvents(&partial);raw_calls++;assert(partial.eventFlags==0);
 printf("udp_calls=%lu; raw_calls=%lu; original bodies, full frames, full signed link patterns and uninitialized unused fields passed\n",udp_calls,raw_calls);
}
''');extra={src,control,pathlib.Path(__file__),run/'run-inputs.json',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['core/udp.c','core/raw_socket.c','../Common/os_port_none.c','-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');text=(w/'run.log').read_text();counts={key:int(value) for key,value in re.findall(r'(udp_calls|raw_calls)=(\d+);',text)};assert len(counts)==2;v.write_json(w/'result.json',{**counts,'original_sources':True,'omitted_definitions':[],'traps':[]});print(text,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
