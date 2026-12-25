"""Exercise the global callback setter without invoking callbacks."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();fn='webSocketRegisterRandCallback';profile=run/'web_socket__web_socket.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "web_socket/web_socket.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
static unsigned invoked;
static error_t callbackA(uint8_t *data,size_t length){(void)data;(void)length;invoked++;return NO_ERROR;}
static error_t callbackB(uint8_t *data,size_t length){(void)data;(void)length;invoked++;return ERROR_FAILURE;}
int main(void) {
 WebSocketRandCallback callbacks[]={NULL,callbackA,callbackB};unsigned calls=0;
 unsigned char before[sizeof webSocketTable];
 for(unsigned pattern=0;pattern<256;pattern++)for(unsigned old=0;old<3;old++)for(unsigned next=0;next<3;next++) {
  memset(webSocketTable,pattern,sizeof webSocketTable);memcpy(before,webSocketTable,sizeof webSocketTable);webSockRandCallback=callbacks[old];
  error_t result=webSocketRegisterRandCallback(callbacks[next]);calls++;
  assert(result==(next?NO_ERROR:ERROR_INVALID_PARAMETER));assert(webSockRandCallback==callbacks[next?next:old]);assert(memcmp(before,webSocketTable,sizeof webSocketTable)==0);assert(invoked==0);
 }
 assert(calls==2304);printf("actual_calls=%u; exact callback/return values, global table frames and zero callback invocations passed\n",calls);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve(),b/'websocket-global-callback-contexts.json'};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m;v.write_json(out/'result.json',{'function':fn,'actual_calls':int(m[1]),'inputs_unchanged':True,'scope':'Three old/new callback choices (NULL/two actual functions), 256 global socket-table byte patterns, complete table frame and callback counter unchanged. ASan/UBSan; no callback invoked.'});print(text)
