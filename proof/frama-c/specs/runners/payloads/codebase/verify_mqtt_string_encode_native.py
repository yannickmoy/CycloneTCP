"""Check string serialization with header-before-source semantics and complete byte/cursor frames."""
import argparse,pathlib,json,sys,shlex,re,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'mqtt__mqtt_client_misc.c';src=profile/'native-command.txt';control=w/'control.c'
control.write_text(r'''#include "mqtt/mqtt_client_misc.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
_Static_assert(sizeof(size_t)==8 && __BYTE_ORDER__==__ORDER_LITTLE_ENDIAN__,"Reviewed layout");
static unsigned long calls;
static void cursor_bytes(uint8_t *p,size_t n){for(unsigned k=0;k<8;k++)p[k]=(uint8_t)(n>>(8*k));}
static void bytes(uint8_t *out,size_t n,const uint8_t *src,size_t length){
 out[n]=(uint8_t)((length/256)%256);out[n+1]=(uint8_t)(length%256);
 for(size_t k=0;k<length;k++)out[n+2+k]=src[k];
}
int main(int argc,char **argv){
 if(argc>1){uint8_t *out=malloc(16),*source=malloc(16);assert(out && source);memset(out,0,16);memset(source,0x71,16);size_t pos=argv[1][4]=='1'?SIZE_MAX-1:0;size_t len=argv[1][4]=='1'?0:SIZE_MAX-1;
  error_t e=mqttSerializeString(out,0,&pos,source,len);printf("unexpected=%d\n",e);free(source);free(out);return 0;}
 uint8_t out[80],want[80],source[96],oldsource[96];
 for(unsigned seed=0;seed<65536;seed++)for(unsigned pi=0;pi<3;pi++)for(unsigned li=0;li<5;li++)for(unsigned ci=0;ci<6;ci++){
  const size_t positions[]={0,3,16},lengths[]={0,1,2,8,32};size_t n=positions[pi],len=lengths[li],sum=n+2+len;size_t caps[]={0,n,sum-1,sum,sum+1,SIZE_MAX},cap=caps[ci],pos=n;
  memset(out,seed%256,sizeof out);memcpy(want,out,sizeof out);for(unsigned k=0;k<96;k++)source[k]=(uint8_t)((k&1)?(seed>>8)+k/2:seed+k/2);memcpy(oldsource,source,96);
  const uint8_t *s=len==0 && (seed&1)?source+96:source;unsigned ok=sum<=cap;if(ok)bytes(want+8,n,s,len);
  assert(mqttSerializeString(out+8,cap,&pos,s,len)==(ok?NO_ERROR:ERROR_BUFFER_OVERFLOW));calls++;assert(pos==(ok?sum:n) && memcmp(out,want,80)==0 && memcmp(source,oldsource,96)==0);
 }
 for(unsigned part=0;part<3;part++)for(uint64_t seed=0;seed<65536;seed++){
  size_t value=part==0?(size_t)seed:part==1?(size_t)(seed*UINT64_C(0x0001000100010001)):SIZE_MAX-(size_t)seed;
  if((size_t)(value+2)>0){size_t pos=value;assert(mqttSerializeString(NULL,0,&pos,NULL,0)==ERROR_BUFFER_OVERFLOW && pos==value);calls++;pos=0;assert(mqttSerializeString(NULL,0,&pos,NULL,value)==ERROR_BUFFER_OVERFLOW && pos==0);calls++;}
 }
 uint8_t *arena=malloc(160),expected[160];assert(arena);
 for(unsigned pattern=0;pattern<256;pattern++)for(unsigned pi=0;pi<4;pi++)for(unsigned li=0;li<6;li++)for(unsigned ci=0;ci<3;ci++){
  size_t positions[]={0,30,31,32},lengths[]={0,1,8,16,32,64};size_t n=positions[pi],len=lengths[li],sum=n+2+len,cap=ci==0?0:ci==1?sum:SIZE_MAX;
  memset(arena,pattern,160);for(unsigned k=0;k<96;k++)source[k]=(uint8_t)(pattern+k);size_t *pos=(size_t *)(arena+32);*pos=n;memcpy(expected,arena,160);unsigned ok=sum<=cap;
  if(ok){bytes(expected,n,source,len);cursor_bytes(expected+32,sum);}
  assert(mqttSerializeString(arena,cap,pos,source,len)==(ok?NO_ERROR:ERROR_BUFFER_OVERFLOW));calls++;assert(*pos==(ok?sum:n) && memcmp(arena,expected,160)==0);
 }free(arena);
 for(unsigned pattern=0;pattern<256;pattern++)for(size_t n=0;n<=8;n++)for(size_t len=0;len<=8;len++)for(unsigned mode=0;mode<2;mode++){
  size_t pos=n,sum=n+2+len,cap=mode?sum:sum-1;uint8_t oldpos[8];cursor_bytes(oldpos,n);memset(out,pattern,80);memcpy(want,out,80);if(mode)bytes(want+8,n,oldpos,len);
  assert(mqttSerializeString(out+8,cap,&pos,&pos,len)==(mode?NO_ERROR:ERROR_BUFFER_OVERFLOW));calls++;assert(pos==(mode?sum:n) && memcmp(out,want,80)==0);
 }
 for(unsigned pattern=0;pattern<256;pattern++)for(unsigned pi=0;pi<3;pi++)for(unsigned mode=0;mode<3;mode++)for(unsigned ok=0;ok<2;ok++){
  size_t positions[]={0,1,7};size_t n=positions[pi],len=mode==2?2:1,offset=n+(mode==1),sum=n+2+len,pos=n;
  memset(out,pattern,80);memcpy(want,out,80);if(ok)bytes(want+8,n,want+8+offset,len);
  assert(mqttSerializeString(out+8,ok?sum:sum-1,&pos,out+8+offset,len)==(ok?NO_ERROR:ERROR_BUFFER_OVERFLOW));calls++;assert(pos==(ok?sum:n) && memcmp(out,want,80)==0);
 }
 for(unsigned seed=0;seed<65536;seed++){
  for(unsigned k=0;k<80;k++)out[k]=(uint8_t)(seed/(k+1)+k*17);memcpy(want,out,80);bytes(want+8,32,want+8,16);size_t pos=32;
  assert(mqttSerializeString(out+8,64,&pos,out+8,16)==NO_ERROR && pos==50);calls++;assert(memcmp(out,want,80)==0);
 }
 uint8_t *large=malloc(70000),*largesrc=malloc(70000),*largeold=malloc(70000);assert(large && largesrc && largeold);
 for(size_t len=65535;len<=65537;len++)for(size_t n=0;n<=1;n++){
  for(size_t k=0;k<70000;k++)largesrc[k]=(uint8_t)(k*17);memset(large,0x91,70000);memcpy(largeold,large,70000);bytes(largeold,n,largesrc,len);size_t pos=n;
  assert(mqttSerializeString(large,70000,&pos,largesrc,len)==NO_ERROR && pos==n+2+len);calls++;assert(memcmp(large,largeold,70000)==0);
 }free(large);free(largesrc);free(largeold);
 uint8_t fresh[4];size_t pos=0;assert(mqttSerializeString(fresh,4,&pos,fresh,2)==NO_ERROR && pos==4 && fresh[0]==0 && fresh[1]==2 && fresh[2]==0 && fresh[3]==2);calls++;
 uint8_t fresh2[3];pos=0;assert(mqttSerializeString(fresh2,3,&pos,fresh2+1,1)==NO_ERROR && pos==3 && fresh2[0]==0 && fresh2[1]==1 && fresh2[2]==1);calls++;
 static const size_t ro=SIZE_MAX;assert(mqttSerializeString(NULL,0,(size_t *)&ro,NULL,0)==ERROR_BUFFER_OVERFLOW && ro==SIZE_MAX);calls++;
 pos=62;assert(mqttSerializeString(out+8,64,&pos,source+96,0)==NO_ERROR && pos==64);calls++;
 printf("actual_calls=%lu; header-before-source and cursor-overlay oracle, byte frames, full-width errors, aliases and lengths crossing65535\n",calls);
}
''')
extra={src,control,pathlib.Path(__file__),profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');negative=[]
 for mode in ['wrap1','wrap2']:
  a=[str(w/'control'),mode];v.write_json(w/(mode+'.json'),a)
  with (w/(mode+'.log')).open('w') as stream:status=subprocess.run(a,cwd=r,stdout=stream,stderr=subprocess.STDOUT,timeout=30)
  log=(w/(mode+'.log')).read_text();assert status.returncode!=0 and (('AddressSanitizer' in log and ('buffer-overflow' in log or 'negative-size-param' in log)) or ('runtime error:' in log and ('offset' in log or 'pointer' in log)));negative.append({'mode':mode,'returncode':status.returncode,'scope':'Outside destination/source validity requirements; modular capacity addition admits invalid access. No reachability claim.'})
 v.write_json(w/'negative-controls.json',negative)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
text=(w/'run.log').read_text();count=65536*3*5*6+(3*65536*2-2)+256*4*6*3+256*9*9*2+256*3*3*2+65536+6+4;assert f'actual_calls={count};' in text;v.write_json(w/'result.json',{'actual_calls':count,'inputs_unchanged':True,'negative_calls_outside_contract':2});print(text,flush=True)
