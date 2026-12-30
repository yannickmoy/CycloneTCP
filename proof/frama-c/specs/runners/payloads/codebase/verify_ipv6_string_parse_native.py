"""Exercise the original IPv6 parser with an independent component grammar oracle."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();src=run/'ipv6__ipv6.c/native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include "ipv6/ipv6.h"
#include "cpu_endian.h"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
_Static_assert(sizeof(Ipv6Addr)==16 && _Alignof(Ipv6Addr)==1 && sizeof(uint_t)==4,"Reviewed IPv6 layout");
static unsigned long regular,compressed_cases,mutations,short_cases,aliases,partial,swaps;
static int nibble(unsigned char c){if(c>='0'&&c<='9')return c-'0';if(c>='A'&&c<='F')return c-'A'+10;if(c>='a'&&c<='f')return c-'a'+10;return -1;}
static int components(const char *p,const char *end,uint16_t words[8],unsigned *count){
 *count=0;if(p==end)return 1;
 while(p<end){const char *q=p;while(q<end && *q!=':')q++;size_t digits=(size_t)(q-p);if(digits<1 || digits>4 || *count>=8)return 0;unsigned value=0;for(const char *c=p;c<q;c++){int n=nibble((unsigned char)*c);if(n<0)return 0;value=value*16+(unsigned)n;}words[(*count)++]=(uint16_t)value;p=q;if(p<end){p++;if(p==end)return 0;}}
 return 1;
}
static error_t oracle(const char *s,unsigned char bytes[16]){
 const char *end=s+strlen(s),*gap=NULL;for(const char *p=s;p<end;p++)if(*p==':' && p+1<end && p[1]==':'){gap=p;break;}
 uint16_t left[8],right[8],words[8];unsigned nleft,nright=0;
 if(gap){if(!components(s,gap,left,&nleft)||!components(gap+2,end,right,&nright)||nleft+nright>=8)return ERROR_INVALID_SYNTAX;}
 else {if(!components(s,end,left,&nleft)||nleft!=8)return ERROR_INVALID_SYNTAX;}
 for(unsigned i=0;i<8;i++)words[i]=i<nleft?left[i]:i>=8-nright?right[i-(8-nright)]:0;
 for(unsigned i=0;i<8;i++){bytes[2*i]=(unsigned char)(words[i]/256);bytes[2*i+1]=(unsigned char)(words[i]%256);}return NO_ERROR;
}
static void format(char text[96],const uint16_t words[8],unsigned first,unsigned count,unsigned upper){
 size_t n=0;text[0]=0;
 for(unsigned i=0;i<8;){if(count && i==first){text[n++]=':';text[n++]=':';text[n]=0;i+=count;continue;}if(n && text[n-1]!=':')text[n++]=':';int wrote=snprintf(text+n,96-n,upper?"%04X":"%x",(unsigned)words[i++]);assert(wrote>0 && (size_t)wrote<96-n);n+=(size_t)wrote;}
 text[n]=0;
}
static void check(const char *text){
 size_t n=strlen(text);assert(n<96);char saved[96];memcpy(saved,text,n+1);
 struct { uint64_t before;Ipv6Addr addr;uint64_t after; } frame,expected;memset(&frame,0xa5,sizeof frame);memcpy(&expected,&frame,sizeof frame);error_t wanted=oracle(text,expected.addr.b);error_t actual=ipv6StringToAddr(text,&frame.addr);assert(actual==wanted);assert(!memcmp(&frame,&expected,sizeof frame));assert(!memcmp(saved,text,n+1));
}
static void alias_case(const uint16_t words[8],unsigned offset){
 union { Ipv6Addr addr;char bytes[100]; } storage,expected;memset(&storage,0xa5,sizeof storage);char text[96];format(text,words,0,0,offset%2);strcpy(storage.bytes+offset,text);memcpy(&expected,&storage,sizeof storage);unsigned char wanted[16];assert(oracle(text,wanted)==NO_ERROR);memcpy(expected.bytes,wanted,16);assert(ipv6StringToAddr(storage.bytes+offset,&storage.addr)==NO_ERROR);assert(!memcmp(&storage,&expected,sizeof storage));aliases++;
}
int main(void){
 char text[96];uint16_t words[8];
 for(unsigned n=0;n<65536;n++){
  for(unsigned i=0;i<8;i++)words[i]=(uint16_t)(n^(i*0x1234U));
  for(unsigned upper=0;upper<2;upper++){format(text,words,0,0,upper);check(text);regular++;}
  for(unsigned offset=0;offset<4;offset++)alias_case(words,offset);
  assert(swapInt16((uint16_t)n)==(uint16_t)((n%256)*256+n/256));swaps++;
 }
 for(unsigned n=0;n<256;n++)for(unsigned first=0;first<8;first++)for(unsigned count=1;count<=8-first;count++)for(unsigned upper=0;upper<2;upper++){
  for(unsigned i=0;i<8;i++)words[i]=(uint16_t)(n*257U+i);for(unsigned i=first;i<first+count;i++)words[i]=0;format(text,words,first,count,upper);check(text);compressed_cases++;
 }
 const char base[]="1234:5678:9abc:def0:1111:2222:3333:4444";
 for(unsigned pos=0;pos<sizeof base;pos++)for(unsigned c=0;c<256;c++){memcpy(text,base,sizeof base);text[pos]=(char)c;text[sizeof base]=0;check(text);mutations++;}
 const unsigned char alphabet[]={0,'0','1','9',':',' ','.','+','g','A','a','F','f',128,254,255};
 for(unsigned n=0;n<4096;n++){text[0]=alphabet[n%16];text[1]=alphabet[n/16%16];text[2]=alphabet[n/256];text[3]=0;check(text);short_cases++;}
 const char *edges[]={"",":","::",":::","1::","::1","1:2:3:4:5:6:7","1:2:3:4:5:6:7:8","1:2:3:4:5:6:7:8:","1:2:3:4:5:6:7:8::","1:2:3:4:5:6:7:8:9","1::2::3","10000::","::ffff:192.0.2.1","fe80::1%1","abcd:EF01::2345"};
 for(unsigned i=0;i<sizeof edges/sizeof edges[0];i++){check(edges[i]);short_cases++;}
 Ipv6Addr unwritten;assert(ipv6StringToAddr("::1",&unwritten)==NO_ERROR);for(unsigned i=0;i<15;i++)assert(unwritten.b[i]==0);assert(unwritten.b[15]==1);partial++;
 printf("regular=%lu; compressed=%lu; mutations=%lu; short=%lu; aliases=%lu; partial=%lu; swaps=%lu; original parser and endian body, independent component grammar, exact bytes and full initialized frames passed; source/output aliases are outside the separated formal contract\n",regular,compressed_cases,mutations,short_cases,aliases,partial,swaps);
}
''');extra={src,control,pathlib.Path(__file__),run/'run-inputs.json',run/'ipv6__ipv6.c/config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['ipv6/ipv6.c',str(r.parent/'Common/cpu_endian.c'),'-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');counts={k:int(n) for k,n in re.findall(r'(regular|compressed|mutations|short|aliases|partial|swaps)=(\d+);',(w/'run.log').read_text())};assert len(counts)==7;counts.update(actual_source_bodies=True,omitted_definitions=[]);v.write_json(w/'result.json',counts);print(counts,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
