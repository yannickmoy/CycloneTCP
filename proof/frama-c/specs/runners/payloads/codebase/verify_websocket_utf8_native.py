"""Finite decoder-state, empty-input, byte-stream and object-frame controls."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);a=p.parse_args();run=a.run.resolve();out=a.out.resolve();out.mkdir();profile=run/'web_socket__web_socket_misc.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "web_socket/web_socket_misc.c"
#include <assert.h>
#include <stdint.h>
#include <limits.h>
#include <stdio.h>
#include <string.h>
_Static_assert(WEB_SOCKET_SUPPORT==ENABLED && sizeof(uint_t)==4 && sizeof(size_t)==8 && sizeof(WebSocketUtf8Context)==12,"Reviewed profile");
static unsigned long count=0;
static bool_t reference(WebSocketUtf8Context *s,const uint8_t *d,size_t n,size_t rem){
 size_t pos=0;bool_t ok=TRUE;
 while(pos<n && ok){
  if(s->utf8CharIndex==0){
   unsigned first=d[pos],width=first<128?1:(first>=192&&first<224)?2:(first>=224&&first<240)?3:(first>=240&&first<248)?4:0;
   if(width){s->utf8CharSize=width;unsigned mask=width==1?128:width==2?32:width==3?16:8;unsigned weight=width==1?1:width==2?64:width==3?4096:262144;s->utf8CodePoint=(d[pos]%mask)*weight;}else ok=FALSE;
   if(n<=rem && pos+s->utf8CharSize>rem)ok=FALSE;
   s->utf8CharIndex=s->utf8CharSize-1;
  }else if(d[pos]>=128 && d[pos]<192){
   s->utf8CharIndex--;unsigned weight=s->utf8CharIndex==0?1:s->utf8CharIndex==1?64:4096;
   s->utf8CodePoint|=(d[pos]%64)*weight;
   uint32_t cp=s->utf8CodePoint;
   if((s->utf8CharSize==2 && cp<128)||(s->utf8CharSize==3 && s->utf8CharIndex<2 && cp<2048)||(s->utf8CharSize==4 && s->utf8CharIndex<3 && cp<65536)||(cp>=55296 && cp<57344)||cp>1114111)ok=FALSE;
  }else ok=FALSE;
  pos++;
 }
 return ok;
}
static void check(const uint8_t *data,size_t n,size_t rem,uint_t idx,uint_t size,uint32_t cp){
 WebSocketUtf8Context objects[3],expected[3];memset(objects,0xA7,sizeof objects);objects[1].utf8CharIndex=idx;objects[1].utf8CharSize=size;objects[1].utf8CodePoint=cp;memcpy(expected,objects,sizeof objects);
 bool_t want=reference(&expected[1],data,n,rem);bool_t got=webSocketCheckUtf8Stream(&objects[1],data,n,rem);count++;assert(got==want);assert(memcmp(objects,expected,sizeof objects)==0);assert(!got||!n||objects[1].utf8CharIndex<=3);
}
int main(void){
 uint8_t bytes[12];const uint32_t sizes[]={0,1,2,3,4,5,UINT32_MAX};const uint32_t cps[]={0,127,128,2047,2048,0xD800,0x110000,UINT32_MAX};const size_t rems[]={0,1,2,4,12,SIZE_MAX};
 assert(webSocketCheckUtf8Stream(NULL,NULL,0,SIZE_MAX)==TRUE);count++;
 WebSocketUtf8Context fresh;assert(webSocketCheckUtf8Stream(&fresh,NULL,0,0)==TRUE);count++;
 fresh.utf8CharIndex=0;fresh.utf8CharSize=0;bytes[0]=0x80;assert(webSocketCheckUtf8Stream(&fresh,bytes,1,0)==FALSE);assert(fresh.utf8CharIndex==UINT_MAX);count++;
 fresh.utf8CharIndex=2;fresh.utf8CharSize=UINT_MAX;bytes[0]=0x41;assert(webSocketCheckUtf8Stream(&fresh,bytes,1,SIZE_MAX)==FALSE);assert(fresh.utf8CharIndex==2);count++;
 for(unsigned word=0;word<65536;word++){bytes[0]=word/256;bytes[1]=word%256;for(unsigned z=0;z<6;z++)check(bytes,2,rems[z],0,0,0);}
 for(unsigned byte=0;byte<256;byte++)for(unsigned idx=0;idx<4;idx++)for(unsigned sz=0;sz<7;sz++)for(unsigned cp=0;cp<8;cp++)for(unsigned z=0;z<6;z++){bytes[0]=byte;check(bytes,1,rems[z],idx,sizes[sz],cps[cp]);}
 for(unsigned seed=0;seed<256;seed++)for(unsigned pattern=0;pattern<2;pattern++){
  for(unsigned i=0;i<12;i++)bytes[i]=(uint8_t)(pattern?seed+37*i:seed);
  for(unsigned n=0;n<=12;n++)for(unsigned idx=0;idx<4;idx++)for(unsigned z=0;z<6;z++)check(bytes,n,rems[z],idx,sizes[seed%7],cps[seed%8]);
 }
 unsigned long unicode_calls=0;
 for(uint32_t cp=0;cp<=0x10FFFF;cp++){
  if(cp>=0xD800&&cp<0xE000)continue;unsigned n;
  if(cp<0x80){n=1;bytes[0]=cp;}else if(cp<0x800){n=2;bytes[0]=0xC0+cp/64;bytes[1]=0x80+cp%64;}else if(cp<0x10000){n=3;bytes[0]=0xE0+cp/4096;bytes[1]=0x80+(cp/64)%64;bytes[2]=0x80+cp%64;}else{n=4;bytes[0]=0xF0+cp/262144;bytes[1]=0x80+(cp/4096)%64;bytes[2]=0x80+(cp/64)%64;bytes[3]=0x80+cp%64;}
  for(unsigned split=0;split<=n;split++){
   WebSocketUtf8Context state={0,0,0};assert(webSocketCheckUtf8Stream(&state,bytes,split,n)==TRUE);count++;unicode_calls++;
   assert(webSocketCheckUtf8Stream(&state,bytes+split,n-split,n-split)==TRUE);count++;unicode_calls++;
   assert(state.utf8CharIndex==0 && state.utf8CodePoint==cp);
  }
 }
 unsigned long alias_calls=0;
 for(unsigned seed=0;seed<256;seed++)for(unsigned idx=0;idx<4;idx++)for(unsigned off=0;off<12;off++)for(unsigned z=0;z<6;z++){
  WebSocketUtf8Context objects[3],expected[3];memset(objects,seed,sizeof objects);objects[1].utf8CharIndex=idx;objects[1].utf8CharSize=sizes[seed%7];objects[1].utf8CodePoint=cps[seed%8];memcpy(expected,objects,sizeof objects);
  bool_t want=reference(&expected[1],(uint8_t *)&expected[1]+off,12-off,rems[z]);bool_t got=webSocketCheckUtf8Stream(&objects[1],(uint8_t *)&objects[1]+off,12-off,rems[z]);count++;alias_calls++;assert(got==want && memcmp(objects,expected,sizeof objects)==0);
 }
 printf("actual_calls=%lu; unicode_calls=%lu; alias_calls=%lu; state/return oracle, all scalar Unicode values and every fragment split, empty and unwritten rejection paths, complete context/neighbor frames passed\n",count,unicode_calls,alias_calls);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__),run/'run-inputs.json'};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before);cmd=shlex.split(native.read_text());cmd.remove('-fsyntax-only');cmd[-1]=str(control);cmd+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:v.command_run(cmd,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();m=re.search(r'actual_calls=(\d+); unicode_calls=(\d+); alias_calls=(\d+);',text);assert m;v.write_json(out/'result.json',{'actual_calls':int(m[1]),'unicode_calls':int(m[2]),'alias_calls':int(m[3]),'scope':'Finite native checks only; every two-byte input, one-byte state partitions, longer patterns, every Unicode scalar and two-chunk split, context byte aliases, empty calls and minimal initialized rejected state. Full object/neighbor frames.'});print(text,flush=True)
