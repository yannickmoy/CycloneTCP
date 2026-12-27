"""Check actual WebSocket/socket timeout setters with complete object frames."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'web_socket__web_socket.c';src=profile/'native-command.txt';control=w/'control.c';control.write_text(r'''#include "web_socket/web_socket.h"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(WEB_SOCKET_SUPPORT==ENABLED && sizeof(systime_t)==4,"Reviewed enabled profile and timeout width");
static WebSocket ws,expected_ws;static Socket standalone,expected_socket;static NetContext context,expected_context;static const NetContext readonly_context={0};
static unsigned long active,null_socket,null_handle,direct,embedded;
static void check(uint32_t value,unsigned pattern,unsigned mode){
 memset(&ws,pattern&255,sizeof ws);memset(&standalone,(pattern+3)&255,sizeof standalone);memset(&context,(pattern+7)&255,sizeof context);
 Socket *s=mode==2?&context.socketTable[0]:&standalone;s->netContext=mode==3?(NetContext *)&readonly_context:&context;ws.socket=mode?s:NULL;
 memcpy(&expected_ws,&ws,sizeof ws);memcpy(&expected_socket,&standalone,sizeof standalone);memcpy(&expected_context,&context,sizeof context);expected_ws.timeout=value;
 if(mode){Socket *expected_s=mode==2?&expected_context.socketTable[0]:&expected_socket;expected_s->timeout=value;active++;}else null_socket++;
 assert(webSocketSetTimeout(&ws,value)==NO_ERROR);assert(!memcmp(&ws,&expected_ws,sizeof ws));assert(!memcmp(&standalone,&expected_socket,sizeof standalone));assert(!memcmp(&context,&expected_context,sizeof context));
 assert(webSocketSetTimeout(NULL,value)==ERROR_INVALID_PARAMETER);null_handle++;assert(!memcmp(&ws,&expected_ws,sizeof ws));assert(!memcmp(&context,&expected_context,sizeof context));
 assert(socketSetTimeout(NULL,value)==ERROR_INVALID_PARAMETER);direct++;embedded+=mode==2;
}
int main(void){
 for(uint32_t i=0;i<65536;i++)for(unsigned mode=0;mode<4;mode++)check(i*UINT32_C(65537),i,mode);
 WebSocket partial;partial.socket=NULL;assert(webSocketSetTimeout(&partial,UINT32_MAX)==NO_ERROR);assert(partial.timeout==UINT32_MAX);null_socket++;
 Socket p;p.netContext=(NetContext *)&readonly_context;partial.socket=&p;assert(webSocketSetTimeout(&partial,0)==NO_ERROR);assert(partial.timeout==0 && p.timeout==0);active++;
 assert(socketSetTimeout(&p,UINT32_MAX)==NO_ERROR);assert(p.timeout==UINT32_MAX);direct++;
 printf("active=%lu; null_socket=%lu; null_handle=%lu; direct=%lu; embedded=%lu; original bodies, fullwidth timeout patterns, complete frames, partial inputs and readonly network contexts passed\n",active,null_socket,null_handle,direct,embedded);
}
''');extra={src,control,pathlib.Path(__file__),run/'run-inputs.json',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['web_socket/web_socket.c','core/socket.c','core/net.c','../Common/os_port_none.c','-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');text=(w/'run.log').read_text();counts={key:int(value) for key,value in re.findall(r'(active|null_socket|null_handle|direct|embedded)=(\d+);',text)};assert len(counts)==5;v.write_json(w/'result.json',{**counts,'original_sources':True,'omitted_definitions':[],'traps':[]});print(text,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
