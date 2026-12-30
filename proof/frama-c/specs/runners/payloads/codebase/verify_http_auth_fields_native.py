"""Check actual HTTP authentication state setters; callback pointers are never invoked."""
import argparse,pathlib,json,sys,shlex
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'http__http_client.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "http/http_client.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include <limits.h>
#if HTTP_CLIENT_AUTH_SUPPORT != ENABLED || HTTP_CLIENT_DIGEST_AUTH_SUPPORT != ENABLED
#error Check enabled setters
#endif
static unsigned calls,callback_calls;
static error_t first_callback(uint8_t *p,size_t n){(void)p;(void)n;callback_calls++;return NO_ERROR;}
static error_t second_callback(uint8_t *p,size_t n){(void)p;(void)n;callback_calls++;return NO_ERROR;}
static void check_modes(uint_t value,char_t first,unsigned old,unsigned pattern) {
 HttpClientContext context,expected;memset(&context,pattern,sizeof context);
 context.authParams.username[0]=first;context.authParams.selectedMode=(HttpAuthMode)old;
 memcpy(&expected,&context,sizeof context);expected.authParams.allowedModes=value;
 if(value==HTTP_AUTH_MODE_BASIC && first!=0)expected.authParams.selectedMode=HTTP_AUTH_MODE_BASIC;
 error_t result=httpClientSetAllowedAuthModes(&context,value);calls++;assert(result==NO_ERROR);
 assert(memcmp(&context,&expected,sizeof context)==0);
 result=httpClientSetAllowedAuthModes(NULL,value);calls++;assert(result==ERROR_INVALID_PARAMETER);
 assert(memcmp(&context,&expected,sizeof context)==0);
}
int main(void) {
 HttpClientContext context,expected;HttpClientRandCallback choices[]={NULL,first_callback,second_callback};
 for(unsigned pattern=0;pattern<256;pattern++)for(unsigned choice=0;choice<3;choice++) {
  memset(&context,pattern,sizeof context);memcpy(&expected,&context,sizeof context);expected.randCallback=choices[choice];
  error_t result=httpClientRegisterRandCallback(&context,choices[choice]);calls++;assert(result==NO_ERROR);
  assert(memcmp(&context,&expected,sizeof context)==0);
  result=httpClientRegisterRandCallback(NULL,choices[choice]);calls++;assert(result==ERROR_INVALID_PARAMETER);
  assert(memcmp(&context,&expected,sizeof context)==0);
 }
 const uint32_t high[]={0,65536,UINT32_MAX-65535};const char_t names[]={0,1,-1,CHAR_MAX};
 for(unsigned part=0;part<3;part++)for(unsigned low=0;low<65536;low++)for(unsigned first=0;first<4;first++)
  check_modes(high[part]+low,names[first],UINT32_MAX-low,low%256);
 const unsigned old[]={0,1,2,INT32_MAX,UINT32_MAX};
 for(unsigned first=0;first<256;first++)for(unsigned o=0;o<5;o++)
  check_modes(HTTP_AUTH_MODE_BASIC,(char_t)(unsigned char)first,old[o],first);
 assert(callback_calls==0);assert(calls==1576960);
 printf("calls=%u; full object frames, full first-byte domain, uint32 partitions and zero callback invocations passed\n",calls);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after
v.write_json(out/'result.json',{'inputs_unchanged':True,'actual_calls':1576960,'scope':'Actual enabled HTTP field setters only; full object frames and three uint32 partitions, all 256 first-byte representations, nullable callback storage without invocation.'});print((out/'run.log').read_text())
