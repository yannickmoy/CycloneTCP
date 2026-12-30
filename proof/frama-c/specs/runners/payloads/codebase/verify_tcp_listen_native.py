"""Original TCP listener/state/event bodies, full frames and partial error inputs."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'core__net.c';src=profile/'native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include "core/tcp_misc.h"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(TCP_TRACE_LEVEL==0 && TCP_DEFAULT_SYN_QUEUE_SIZE<=TCP_MAX_SYN_QUEUE_SIZE,"Reviewed profile");
static Socket sock,expected;static NetInterface iface,iface_before;static TcpSynQueueItem opaque,opaque_before;static unsigned long success,errors;
static void check(uint32_t state,uint32_t backlog,unsigned pattern){
 memset(&sock,(backlog+17)&255,sizeof sock);memset(&iface,(backlog+11)&255,sizeof iface);memset(&opaque,(backlog+7)&255,sizeof opaque);sock.state=(TcpState)state;
 if(state==TCP_STATE_CLOSED){sock.eventMask=0;sock.interface=pattern&1?&iface:NULL;iface.linkState=(int32_t)backlog;sock.synQueue=pattern&2?&opaque:NULL;}
 memcpy(&expected,&sock,sizeof sock);memcpy(&iface_before,&iface,sizeof iface);memcpy(&opaque_before,&opaque,sizeof opaque);error_t result;
 if(state==TCP_STATE_CLOSED){uint32_t count=backlog?backlog:TCP_DEFAULT_SYN_QUEUE_SIZE;expected.synQueueSize=count<TCP_MAX_SYN_QUEUE_SIZE?count:TCP_MAX_SYN_QUEUE_SIZE;expected.state=TCP_STATE_LISTEN;expected.eventFlags=0;result=NO_ERROR;success++;}else{result=ERROR_ALREADY_CONNECTED;errors++;}
 assert(tcpListen(&sock,backlog)==result);assert(!memcmp(&sock,&expected,sizeof sock));assert(!memcmp(&iface,&iface_before,sizeof iface));assert(!memcmp(&opaque,&opaque_before,sizeof opaque));
}
int main(void){
 for(uint32_t i=0;i<65536;i++)for(unsigned p=0;p<4;p++){check(TCP_STATE_CLOSED,p&1?~(i*65537U):i*65537U,p);check(p&1?~(i*65537U):i*65537U,i,p);check((uint32_t)(i%12),i,p);}
 Socket partial;partial.state=TCP_STATE_ESTABLISHED;assert(tcpListen(&partial,UINT32_MAX)==ERROR_ALREADY_CONNECTED);errors++;
 static const Socket readonly={.state=(TcpState)UINT32_MAX};assert(tcpListen((Socket*)&readonly,0)==ERROR_ALREADY_CONNECTED);errors++;
 Socket fresh;fresh.state=TCP_STATE_CLOSED;fresh.eventMask=0;fresh.interface=NULL;fresh.synQueue=NULL;assert(tcpListen(&fresh,0)==NO_ERROR);assert(fresh.synQueueSize==TCP_DEFAULT_SYN_QUEUE_SIZE&&fresh.eventFlags==0&&fresh.state==TCP_STATE_LISTEN);success++;
 printf("success_calls=%lu; error_calls=%lu; original bodies, full frames, fulluint32 states/backlogs and readonly/partial error inputs passed\n",success,errors);
}
''');extra={src,control,pathlib.Path(__file__),run/'run-inputs.json',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['core/tcp.c','core/tcp_misc.c','../Common/os_port_none.c','-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');text=(w/'run.log').read_text();counts={key:int(value) for key,value in re.findall(r'(success_calls|error_calls)=(\d+);',text)};assert len(counts)==2;v.write_json(w/'result.json',{**counts,'original_sources':True,'omitted_definitions':[],'traps':[]});print(text,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
