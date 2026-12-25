"""Check actual WebSocket byte-to-hex encoding under ASan/UBSan."""
import argparse,pathlib,json,sys,shlex
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'web_socket__web_socket_auth.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''
#include "web_socket/web_socket_auth.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(sizeof(size_t)==8 && sizeof(uint8_t)==1,"Reviewed widths");
static unsigned calls;
static void check(const uint8_t *input,size_t n,unsigned offset) {
 uint8_t source[512],saved[512];char dest[1100],expected[1100];
 const char digits[]="0123456789abcdef";
 assert(n<=sizeof source && offset+2*n+1<=sizeof dest);
 memset(source,0xCC,sizeof source);if(n)memcpy(source,input,n);memcpy(saved,source,sizeof source);
 memset(dest,0xA5,sizeof dest);memcpy(expected,dest,sizeof dest);
 for(size_t j=0;j<n;j++){expected[offset+2*j]=digits[source[j]/16];expected[offset+2*j+1]=digits[source[j]%16];}
 expected[offset+2*n]=0;webSocketConvertArrayToHexString(source,n,dest+offset);calls++;
 assert(memcmp(source,saved,sizeof source)==0);assert(memcmp(dest,expected,sizeof dest)==0);
}
int main(void) {
 uint8_t input[512];
 for(unsigned n=0;n<=64;n++)for(unsigned seed=0;seed<256;seed++){
  for(unsigned i=0;i<n;i++)input[i]=(uint8_t)(seed+37*i);
  check(input,n,seed%32);
 }
 for(unsigned pair=0;pair<65536;pair++){input[0]=pair>>8;input[1]=pair;check(input,2,pair%32);}
 for(unsigned i=0;i<256;i++)input[i]=i;check(input,256,7);
 char empty[2]={'x','!'};webSocketConvertArrayToHexString(NULL,0,empty);calls++;assert(empty[0]==0&&empty[1]=='!');
 empty[0]='x';webSocketConvertArrayToHexString(input+512,0,empty);calls++;assert(empty[0]==0&&empty[1]=='!');
 assert(calls==82179);printf("calls=%u; all octet pairs, 0..64 lengths, all-octet vector, NULL/one-past empty inputs and complete frames passed\n",calls);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after
v.write_json(out/'result.json',{'inputs_unchanged':True,'actual_valid_calls':82179,'scope':'Separate buffers; all 65536 octet pairs, 65 lengths times 256 patterned seeds, 256-octet vector, NULL and one-past empty inputs. Exact lowercase output, terminator, full source/destination frame.'});print((out/'run.log').read_text())
