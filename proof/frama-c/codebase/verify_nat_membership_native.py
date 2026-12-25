"""Check actual NAT membership functions with pointer identities and bounded-table safety controls."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'nat__nat_misc.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "nat/nat_misc.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include <limits.h>
_Static_assert(NAT_SUPPORT==ENABLED && NAT_MAX_PRIVATE_INTERFACES==4,"Reviewed enabled four-slot profile");
int main(void) {
 NatContext context,before;NetInterface nodes[3],nodes_before[3];
 NetInterface *choices[]={NULL,nodes,nodes+1,nodes+2,nodes+3};
 const bool_t enabled[]={0,1,-1,2,INT_MIN,INT_MAX,-42,42};const uint_t counts[]={0,1,2,3,4,5,UINT_MAX-1,UINT_MAX};
 unsigned public_calls=0,private_calls=0,excluded_shapes=0;memset(nodes,0x55,sizeof nodes);memcpy(nodes_before,nodes,sizeof nodes);
 for(unsigned pattern=0;pattern<256;pattern++)for(unsigned on=0;on<8;on++)for(unsigned stored=0;stored<5;stored++)for(unsigned query=0;query<5;query++) {
  memset(&context,pattern,sizeof context);context.running=enabled[on];context.publicInterface=choices[stored];memcpy(&before,&context,sizeof context);
  bool_t want=enabled[on]!=0 && stored==query?TRUE:FALSE;
  bool_t result=natIsPublicInterface(&context,choices[query]);public_calls++;assert(result==want);
  result=natIsPublicInterface(NULL,choices[query]);public_calls++;assert(result==FALSE);
  assert(memcmp(&context,&before,sizeof context)==0);assert(memcmp(nodes,nodes_before,sizeof nodes)==0);
 }
 for(unsigned tuple=0;tuple<625;tuple++)for(unsigned on=0;on<8;on++)for(unsigned n=0;n<8;n++)for(unsigned query=0;query<5;query++) {
  memset(&context,tuple%256,sizeof context);context.running=enabled[on];context.numPrivateInterfaces=counts[n];unsigned digits=tuple;
  for(unsigned k=0;k<4;k++){context.privateInterfaces[k]=choices[digits%5];digits/=5;}
  unsigned limit=counts[n]<4?counts[n]:4;unsigned matches=0;
  for(unsigned k=limit;k>0;k--)matches+=context.privateInterfaces[k-1]==choices[query];
  if(enabled[on]!=0 && counts[n]>4 && matches==0){excluded_shapes++;continue;}
  memcpy(&before,&context,sizeof context);bool_t want=enabled[on]!=0 && matches!=0?TRUE:FALSE;
  bool_t result=natIsPrivateInterface(&context,choices[query]);private_calls++;assert(result==want);
  result=natIsPrivateInterface(NULL,choices[query]);private_calls++;assert(result==FALSE);
  assert(memcmp(&context,&before,sizeof context)==0);assert(memcmp(nodes,nodes_before,sizeof nodes)==0);
 }
 assert(public_calls==102400);printf("public_calls=%u; private_calls=%u; excluded_oversized_missing_shapes=%u; full frames and pointer identity oracles passed\n",public_calls,private_calls,excluded_shapes);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();m=re.search(r'public_calls=(\d+); private_calls=(\d+); excluded_oversized_missing_shapes=(\d+);',text);assert m
v.write_json(out/'result.json',{'inputs_unchanged':True,'actual_calls':int(m[1])+int(m[2]),'public_calls':int(m[1]),'private_calls':int(m[2]),'excluded_oversized_missing_shapes':int(m[3]),'scope':'Actual enabled membership functions, signed enable extremes, five pointer identities including NULL/one-past, every four-slot tuple and eight counts. Active over-capacity counts without an in-bounds match are outside the memory-safety contract and not executed. Full context/pointee frames checked.'});print(text)
