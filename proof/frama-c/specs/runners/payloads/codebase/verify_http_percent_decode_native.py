"""Exercise actual HTTP percent decoding with a separate two-octet conversion oracle."""
import argparse,pathlib,json,sys,shlex,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'http__http_server_misc.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "http/http_server_misc.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include <locale.h>
static int space(unsigned c){return c==' ' || c=='\t' || c=='\n' || c=='\r' || c=='\v' || c=='\f';}
static int digit(unsigned c){if(c>='0'&&c<='9')return (int)c-'0';if(c>='a'&&c<='f')return (int)c-'a'+10;if(c>='A'&&c<='F')return (int)c-'A'+10;return -1;}
static unsigned char pair_value(unsigned a,unsigned b){unsigned bytes[2]={a,b},value=0,k=0;int negative=0;while(k<2 && space(bytes[k]))k++;if(k<2 && (bytes[k]=='+'||bytes[k]=='-')){negative=bytes[k]=='-';k++;}while(k<2){int d=digit(bytes[k]);if(d<0)break;value=value*16+(unsigned)d;k++;}return (unsigned char)(negative?0u-value:value);}
static error_t oracle(const unsigned char *in,unsigned char *out,size_t cap){size_t i=0,k=0;while(in[k] && i<cap){if(in[k]=='+'){out[i]=' ';k++;}else if(in[k]=='%' && in[k+1] && in[k+2]){out[i]=pair_value(in[k+1],in[k+2]);k+=3;}else{out[i]=in[k];k++;}i++;}if(i==cap)return ERROR_FAILURE;out[i]=0;return NO_ERROR;}
int main(int argc,char **argv){
 assert(setlocale(LC_ALL,"C")!=NULL);
 if(argc>1){
  /* Outside the allowed overlap condition: output starts ahead of input. */
  char bad[5]={'%','2','5',0,'A'};return httpDecodePercentEncodedString(bad,bad+3,2);
 }
 unsigned long calls=0;unsigned char data[64],expected[64],source[8],savedSource[8];
 for(unsigned pair=0;pair<65536;pair++)for(size_t cap=0;cap<8;cap++)for(unsigned mode=0;mode<4;mode++){
  unsigned char original[5]={'%',(unsigned char)pair,(unsigned char)(pair>>8),'+',0};
  memset(data,0xA7,sizeof data);memset(source,0xB6,sizeof source);memcpy(source,original,sizeof original);
  char *out=(char *)data+8;const char *in=(const char *)source;
  if(mode){size_t start=mode==1?8:mode==2?12:9;memcpy(data+start,original,sizeof original);in=(const char *)data+start;}
  memcpy(expected,data,sizeof data);memcpy(savedSource,source,sizeof source);error_t want=oracle(original,expected+8,cap);
  assert(httpDecodePercentEncodedString(in,out,cap)==want);calls++;
  assert(memcmp(data,expected,sizeof data)==0);assert(memcmp(source,savedSource,sizeof source)==0);
 }
 char out[8],unused;
 assert(httpDecodePercentEncodedString(NULL,out,SIZE_MAX)==ERROR_INVALID_PARAMETER);calls++;
 assert(httpDecodePercentEncodedString(&unused+1,NULL,SIZE_MAX)==ERROR_INVALID_PARAMETER);calls++;
 assert(httpDecodePercentEncodedString(NULL,NULL,SIZE_MAX)==ERROR_INVALID_PARAMETER);calls++;
 const char firstOnly='x';assert(httpDecodePercentEncodedString(&firstOnly,out+8,0)==ERROR_FAILURE);calls++;
 static const char empty[]="";assert(httpDecodePercentEncodedString(empty,(char *)empty,0)==ERROR_FAILURE);calls++;
 assert(httpDecodePercentEncodedString(empty,out,1)==NO_ERROR && out[0]==0);calls++;
 assert(httpDecodePercentEncodedString("%41",out,8)==NO_ERROR && out[0]=='A' && out[1]==0);calls++;
 assert(calls==2097159UL);printf("actual_calls=%lu; C locale, all two-octet percent inputs, eight capacities, disjoint/self/two backward overlaps, exact full frames and guard controls passed\n",calls);
}
''')
lib=pathlib.Path('/opt/frama-c/share/frama-c/share/libc');extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve(),lib/'stdlib.h',lib/'__fc_strto_axiomatic.h',lib/'errno.h'};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:
 v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
 negative_failed=False
 try:v.command_run([str(out/'control'),'forward-overlap'],out,'outside-precondition-forward')
 except RuntimeError:negative_failed=True
 log=(out/'outside-precondition-forward.log').read_text();assert negative_failed and 'stack-buffer-overflow' in log and 'httpDecodePercentEncodedString' in log
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after
v.write_json(out/'result.json',{'inputs_unchanged':True,'actual_calls':2097159,'outside_precondition_controls':1,'scope':'Original body/libc in C locale. Separate two-octet ASCII conversion oracle with whitespace, sign, hexadecimal prefix behavior. All65536 percent-following byte pairs, eight capacities, four disjoint/self/backward layouts (2097152), seven NULL/zero/readonly controls. Full input/output frames. ASan/UBSan. Forward-overlap diagnostic is outside the proposed contract, excluded from valid-call count, and triggers stack-buffer-overflow after overwriting the original NUL with a decoded percent sign. Other locales and arbitrary long strings not exhaustively tested.'});print((out/'run.log').read_text());print('Separate forward-overlap control reproduced stack-buffer-overflow outside the overlap precondition.')
