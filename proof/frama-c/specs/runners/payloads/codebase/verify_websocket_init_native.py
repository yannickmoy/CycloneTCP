"""Exercise the global callback setter without invoking callbacks."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();fn='webSocketInit';profile=run/'web_socket__web_socket.c';native=profile/'native-command.txt';control=out/'control.c'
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
 assert(webSocketInit()==NO_ERROR);calls++;
 const unsigned char *bytes=(const unsigned char *)webSocketTable;
 for(size_t i=0;i<sizeof webSocketTable;i++)assert(bytes[i]==0);
 for(unsigned seed=0;seed<256;seed++)for(unsigned cb=0;cb<3;cb++)for(unsigned mode=0;mode<2;mode++) {
  unsigned char *p=(unsigned char *)webSocketTable;
  for(size_t i=0;i<sizeof webSocketTable;i++)p[i]=(unsigned char)(mode?seed+37*i:seed);
  webSockRandCallback=callbacks[cb];
  for(unsigned repeat=0;repeat<2;repeat++){
   assert(webSocketInit()==NO_ERROR);calls++;
   for(size_t i=0;i<sizeof webSocketTable;i++)assert(bytes[i]==0);
   assert(webSockRandCallback==callbacks[cb]);assert(invoked==0);
  }
 }
 assert(calls==3073);printf("actual_calls=%u; table_bytes=%zu; all bytes zero, callback preserved, zero callback invocations\n",calls,sizeof webSocketTable);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve(),b/'websocket-init-contexts.json'};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-fno-builtin-memset','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m;v.write_json(out/'result.json',{'function':fn,'actual_calls':int(m[1]),'inputs_unchanged':True,'scope':'Initial global state; 256 constant/patterned byte seeds; three callback choices; repeated initialization; full table bytes including padding zero; callback unchanged and never called. ASan/UBSan.'});print(text)
