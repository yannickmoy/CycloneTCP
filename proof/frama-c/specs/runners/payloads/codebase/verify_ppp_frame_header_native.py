"""Check actual PPP parser with an arithmetic oracle, exhaustive byte pairs and legal aliases."""
import argparse,pathlib,json,shlex,sys
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'ppp__ppp.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "ppp/ppp.c"
#include <assert.h>
#include <stdlib.h>
#include <stdio.h>
#include <string.h>
#include <stdint.h>
#include <stddef.h>
_Static_assert(sizeof(size_t)==8 && sizeof(uint16_t)==2,"Reviewed x86_64 layout");
static unsigned long calls;
static size_t reference(const uint8_t *f,size_t length,uint16_t *value){
 size_t start=0;if(length>=2 && f[0]==255 && f[1]==3)start=2;
 if(length<=start)return 0;
 if(f[start]%2){*value=f[start];return start+1;}
 if(length-start<2)return 0;
 *value=(uint16_t)(256*f[start]+f[start+1]);return start+2;
}
static void check(uint8_t *buffer,unsigned offset,size_t length){
 struct Output {uint64_t left;uint16_t value;uint64_t right;} actual,want;
 memset(&actual,0xa7,sizeof actual);memcpy(&want,&actual,sizeof actual);uint8_t old[16];memcpy(old,buffer,16);
 size_t expected=reference(buffer+offset,length,&want.value);size_t got=pppParseFrameHeader(buffer+offset,length,&actual.value);calls++;
 assert(got==expected && memcmp(&want,&actual,sizeof actual)==0 && memcmp(buffer,old,16)==0);
}
int main(void){
 uint8_t buffer[16];const unsigned offsets[]={0,1,3};
 for(unsigned pair=0;pair<65536;pair++)for(unsigned prefix=0;prefix<2;prefix++)for(unsigned slot=0;slot<3;slot++)for(unsigned length=0;length<=5;length++){
  memset(buffer,0xa7,sizeof buffer);uint8_t *f=buffer+offsets[slot];
  if(prefix){f[0]=255;f[1]=3;f[2]=(uint8_t)(pair/256);f[3]=(uint8_t)pair;}
  else{f[0]=(uint8_t)(pair/256);f[1]=(uint8_t)pair;f[2]=44;f[3]=17;}
  check(buffer,offsets[slot],length);
 }
 for(unsigned pair=0;pair<65536;pair++){
  uint16_t word=0;uint8_t *bytes=(uint8_t *)&word;bytes[0]=(uint8_t)(pair/256);bytes[1]=(uint8_t)pair;
  uint8_t old[2];memcpy(old,bytes,2);uint16_t expected=word;size_t n=reference(old,2,&expected);
  assert(pppParseFrameHeader(bytes,2,&word)==n && word==expected);calls++;
  struct Alias {uint16_t output;uint8_t tail[2];} actual,want;
  _Static_assert(sizeof(struct Alias)==4 && offsetof(struct Alias,tail)==2,"Alias object layout");
  bytes=(uint8_t *)&actual;bytes[0]=255;bytes[1]=3;bytes[2]=(uint8_t)(pair/256);bytes[3]=(uint8_t)pair;memcpy(&want,&actual,sizeof actual);
  uint8_t original[4];memcpy(original,&actual,4);n=reference(original,4,&want.output);
  assert(pppParseFrameHeader(bytes,4,&actual.output)==n && memcmp(&actual,&want,4)==0);calls++;
 }
 assert(pppParseFrameHeader(NULL,0,NULL)==0);calls++;
 const uint16_t readonly=42;uint8_t incomplete[3]={255,3,0};
 assert(pppParseFrameHeader(incomplete,2,(uint16_t *)&readonly)==0 && readonly==42);calls++;
 assert(pppParseFrameHeader(incomplete,3,(uint16_t *)&readonly)==0 && readonly==42);calls++;
 const uint8_t cases[5][4]={{33,0,0,0},{2,0,0,0},{255,4,0,0},{255,3,33,0},{255,3,2,0}};
 const unsigned storage[5]={1,2,2,3,4};const unsigned sizes[5]={1,2,1,3,4};const unsigned values[5]={33,512,255,33,512};
 for(unsigned k=0;k<5;k++){
  uint8_t *f=malloc(storage[k]);assert(f);memcpy(f,cases[k],storage[k]);uint16_t value;
  assert(pppParseFrameHeader(f,SIZE_MAX,&value)==sizes[k] && value==values[k]);calls++;free(f);
 }
 uint8_t one=33;uint16_t fresh;assert(pppParseFrameHeader(&one,1,&fresh)==1 && fresh==33);calls++;
 uint16_t alias=0;uint8_t *bytes=(uint8_t *)&alias;bytes[0]=2;bytes[1]=0;
 assert(pppParseFrameHeader(bytes,2,&alias)==2 && alias==512 && bytes[0]==0);calls++;
 assert(calls==2490378UL);printf("actual_calls=%lu; exhaustive direct/prefixed pairs, lengths0..5, offsets0/1/3,131072 legal aliases, exact read-prefix allocations with SIZE_MAX, full input/output frames; alias counterexample2to0\n",calls);
}
''')
extra={native,control,run/'run-inputs.json',profile/'config/net_config.h',pathlib.Path(__file__)};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
try:
 a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')];v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);assert before==after
assert 'actual_calls=2490378;' in (out/'run.log').read_text();v.write_json(out/'result.json',{'function':'pppParseFrameHeader','actual_calls':2490378,'inputs_unchanged':True,'alias_counterexample':{'original_first_byte':2,'resulting_first_byte':0,'protocol':512,'size':2},'scope':'Actual parser, arithmetic oracle, exhaustive direct/prefixed protocol pairs at lengths0..5 and offsets0/1/3, full frame checks, legal aliases, exact1/2/3/4byte allocations with advertisedSIZE_MAX.'});print((out/'run.log').read_text(),flush=True)
