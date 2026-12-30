"""Exercise original no-RTOS TCP wait and event helpers with full-object frames."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'core__net.c';src=profile/'native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include "core/tcp_misc.h"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(sizeof(OsEvent)==4 && sizeof(systime_t)==4 && TCP_TRACE_LEVEL==0,"Reviewed profile");
static Socket sock,expected;static NetInterface iface,iface_before;static NetContext context,context_before;static unsigned long waits,nulls,helpers;
static void check(uint32_t x,unsigned pattern){
 memset(&sock,(x+17)&255,sizeof sock);memset(&iface,(x+11)&255,sizeof iface);memset(&context,(x+7)&255,sizeof context);
 sock.netContext=&context;sock.interface=pattern&1?&iface:NULL;sock.state=pattern<12?(TcpState)pattern:(TcpState)x;sock.sndUser=x;sock.sndNxt=~x;sock.sndUna=x^0x80000000U;sock.txBufferSize=pattern&1?SIZE_MAX:(size_t)x;sock.rcvUser=~x;sock.synQueue=pattern&1?(TcpSynQueueItem*)&context:NULL;iface.linkState=(int32_t)x;
 memcpy(&expected,&sock,sizeof sock);memcpy(&iface_before,&iface,sizeof iface);memcpy(&context_before,&context,sizeof context);expected.eventMask=0;expected.eventFlags=0;expected.event=0;
 assert(tcpWaitForEvents(&sock,0,x)==0);waits++;assert(!memcmp(&sock,&expected,sizeof sock));assert(!memcmp(&iface,&iface_before,sizeof iface));assert(!memcmp(&context,&context_before,sizeof context));
 assert(tcpWaitForEvents(NULL,x,~x)==0);nulls++;
 OsEvent event=x;assert(osWaitForEvent(&event,~x)==(x!=0));assert(event==0);helpers++;event=~x;osResetEvent(&event);assert(event==0);helpers++;
}
int main(void){
 for(uint32_t i=0;i<65536;i++)for(unsigned p=0;p<16;p++)check(p&1?~(i*65537U):i*65537U,p);
 Socket partial;NetContext untouched;partial.netContext=&untouched;partial.state=TCP_STATE_CLOSED;partial.interface=NULL;assert(tcpWaitForEvents(&partial,0,UINT32_MAX)==0);assert(partial.event==0&&partial.eventMask==0&&partial.eventFlags==0);waits++;
 OsEvent unwritten;osResetEvent(&unwritten);assert(unwritten==0);helpers++;
 printf("wait_calls=%lu; null_calls=%lu; helper_calls=%lu; original bodies, full frames, partial inputs and fullwidth patterns passed\n",waits,nulls,helpers);
}
''');extra={src,control,pathlib.Path(__file__),run/'run-inputs.json',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['core/tcp_misc.c','core/net.c','../Common/os_port_none.c','-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');text=(w/'run.log').read_text();counts={key:int(value) for key,value in re.findall(r'(wait_calls|null_calls|helper_calls)=(\d+);',text)};assert len(counts)==3;v.write_json(w/'result.json',{**counts,'original_sources':True,'omitted_definitions':[],'traps':[]});print(text,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
