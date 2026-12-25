"""Check wrapper delegation, range bounds and complete context frames against actual helpers."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'core__net.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "core/net.c"
#include <assert.h>
#include <stdint.h>
#include <limits.h>
#include <stdio.h>
#include <string.h>
#ifndef _OS_PORT_NONE_H
#error Reviewed no-RTOS backend required
#endif
_Static_assert(sizeof(bool_t)==4 && (bool_t)-1<0 && sizeof(((NetContext*)0)->randState.s)==36,"Reviewed context fields");
int main(void){
 NetContext contexts[3],expected[3];unsigned long words=0,ranges=0;
 const bool_t running[]={INT_MIN,-1,0,1,INT_MAX};
 for(uint32_t seed=0;seed<512;seed++)for(unsigned flag=0;flag<5;flag++)for(unsigned slot=0;slot<3;slot++){
  memset(contexts,(unsigned char)seed,sizeof contexts);contexts[slot].running=running[flag];contexts[slot].entropy=(seed&1)?UINT32_MAX-seed:seed*1048577U;
  for(unsigned k=0;k<36;k++)contexts[slot].randState.s[k]=(uint8_t)(seed+37*k);
  memcpy(expected,contexts,sizeof contexts);uint32_t reference=netGenerateRand(&expected[slot]);uint32_t actual=netGetRand(&contexts[slot]);words++;
  assert(actual==reference);assert(memcmp(contexts,expected,sizeof contexts)==0);
  const uint32_t bounds[][2]={{0,0},{UINT32_MAX,0},{0,UINT32_MAX},{0,1},{UINT32_MAX-1,UINT32_MAX},{seed,seed+256},{0x80000000U,0x80000001U},{UINT32_MAX-seed,seed}};
  for(unsigned k=0;k<8;k++){
   memcpy(expected,contexts,sizeof contexts);uint32_t minimum=bounds[k][0],maximum=bounds[k][1];reference=netGenerateRandRange(&expected[slot],minimum,maximum);actual=netGetRandRange(&contexts[slot],minimum,maximum);ranges++;
   assert(actual==reference);assert(maximum>minimum?(minimum<=actual && actual<=maximum):actual==minimum);assert(memcmp(contexts,expected,sizeof contexts)==0);
  }
 }
 NetContext minimal;minimal.running=0;assert(netGetRandRange(&minimal,17,17)==17);ranges++;
 minimal.running=INT_MIN;assert(netGetRandRange(&minimal,UINT32_MAX,0)==UINT32_MAX);ranges++;
 minimal.running=INT_MAX;assert(netGetRandRange(&minimal,UINT32_MAX,UINT32_MAX)==UINT32_MAX);ranges++;
 assert(words==7680 && ranges==61443);printf("word_calls=%lu; range_calls=%lu; actual_calls=%lu; actual-helper delegation, bounds, complete context frames and unwritten fallback controls passed\n",words,ranges,words+ranges);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__),run/'run-inputs.json'};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['core/net_misc.c','../Common/os_port_none.c','-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();m=re.search(r'word_calls=(\d+); range_calls=(\d+); actual_calls=(\d+);',text);assert m;v.write_json(out/'result.json',{'actual_calls':int(m[3]),'per_function':{'netGetRand':int(m[1]),'netGetRandRange':int(m[2])},'scope':'512 seeds/all256 byte patterns, five signed running flags, three context positions, eight full-width/reversed/equal/edge intervals; actual helper delegation and complete three-context frame comparisons; three minimally initialized fallback controls. ASan/UBSan. These checks cover wrapper functional behavior and range bounds.'});print(text)
