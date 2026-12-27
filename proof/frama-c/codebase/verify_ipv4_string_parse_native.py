"""Exercise original IPv4 parser against a component-based byte oracle."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();src=run/'ipv4__ipv4.c/native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include "ipv4/ipv4.h"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
_Static_assert(sizeof(Ipv4Addr)==4 && sizeof(int_t)==4,"Reviewed integer sizes");
static unsigned long regular,range_cases,mutations,short_cases,leading_zeroes,partial;
static error_t oracle(const char *text,unsigned char result[4]){
 const unsigned char *p=(const unsigned char*)text;
 for(unsigned index=0;index<4;index++){
  const unsigned char *end=p;unsigned n=0;int overflow=0;
  while(*end>='0' && *end<='9'){if(!overflow){n=n*10+(*end-'0');if(n>255)overflow=1;}end++;}
  if(end==p || overflow)return ERROR_INVALID_SYNTAX;
  if(*end=='.'){result[index]=n;p=end+1;}
  else if(*end==0 && index==3){result[3]=n;return NO_ERROR;}
  else return ERROR_INVALID_SYNTAX;
 }
 return ERROR_INVALID_SYNTAX;
}
static void check(const char *text){
 size_t n=strlen(text);assert(n<2048);char saved[2048];memcpy(saved,text,n+1);
 struct { uint32_t before;Ipv4Addr addr;uint32_t after; } frame,expected;
 memset(&frame,0xa5,sizeof frame);memcpy(&expected,&frame,sizeof frame);error_t wanted=oracle(text,(unsigned char*)&expected.addr);
 error_t actual=ipv4StringToAddr(text,&frame.addr);assert(actual==wanted);assert(!memcmp(&frame,&expected,sizeof frame));assert(!memcmp(saved,text,n+1));
}
int main(void){
 char text[2048];
 for(unsigned n=0;n<65536;n++){
  unsigned a=n/256,b=n%256;
  for(unsigned k=0;k<4;k++){
   unsigned octets[4]={a,b,(a+b)%256,(a^b)};unsigned shift=octets[k];octets[k]=k%2?255:0;
   snprintf(text,sizeof text,"%u.%u.%u.%u",octets[0],octets[1],octets[2],octets[3]);check(text);regular++;
   octets[k]=n;snprintf(text,sizeof text,"%u.%u.%u.%u",octets[0],octets[1],octets[2],octets[3]);check(text);range_cases++;(void)shift;
  }
 }
 const char base[]="123.45.67.89";
 for(unsigned pos=0;pos<sizeof base;pos++)for(unsigned c=0;c<256;c++){memcpy(text,base,sizeof base);text[pos]=(char)c;text[sizeof base]=0;check(text);mutations++;}
 const unsigned char alphabet[]={0,'0','1','9','.', ' ', '-', '+', 'x','\t','\n',127,128,254,255,'5'};
 for(unsigned n=0;n<4096;n++){text[0]=alphabet[n%16];text[1]=alphabet[n/16%16];text[2]=alphabet[n/256];text[3]=0;check(text);short_cases++;}
 for(unsigned n=0;n<=1024;n++){memset(text,'0',n);strcpy(text+n,"1.002.003.004");check(text);leading_zeroes++;}
 const char *edges[]={"", ".", "...", "1.2.3", "1.2.3.4.", "1.2.3.4.5", "1.2.3.256", "0000000000000000000000000000000000000.0.0.0", "255.255.255.255", "1.2.3.4x", " 1.2.3.4", "1.2.3.4 ", "1.2.3.9999999999999999999999999"};
 for(unsigned i=0;i<sizeof edges/sizeof edges[0];i++){check(edges[i]);short_cases++;}
 Ipv4Addr output;assert(ipv4StringToAddr("1.2.3.4",&output)==NO_ERROR);const unsigned char bytes[4]={1,2,3,4};assert(!memcmp(&output,bytes,4));partial++;
 printf("regular=%lu; range=%lu; mutations=%lu; short=%lu; leading_zeroes=%lu; partial=%lu; actual parser, component oracle, partial error writes, whole output frames and immutable inputs passed\n",regular,range_cases,mutations,short_cases,leading_zeroes,partial);
}
''');extra={src,control,pathlib.Path(__file__),run/'run-inputs.json',run/'ipv4__ipv4.c/config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['ipv4/ipv4.c','-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');counts={k:int(n) for k,n in re.findall(r'(regular|range|mutations|short|leading_zeroes|partial)=(\d+);',(w/'run.log').read_text())};assert len(counts)==6;counts.update(actual_source_bodies=True,omitted_definitions=[]);v.write_json(w/'result.json',counts);print(counts,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
