"""Check actual NAT rule removal and pinned lock bodies with ASan/UBSan."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'nat__nat.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "nat/nat.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#if !defined(USE_NO_RTOS)
#error Requires pinned no-RTOS locks
#endif
_Static_assert(sizeof(uint_t)==4 && (uint_t)-1>0,"Reviewed full-width index/count");
int main(void) {
 static NetContext net;NetContext net_before;NatContext context,expected;NatPortForwardingRule rules[4],expected_rules[4];unsigned long calls=0;
 memset(&net,0xA5,sizeof net);memcpy(&net_before,&net,sizeof net);
 for(unsigned part=0;part<3;part++)for(uint32_t seed=0;seed<65536;seed++) {
  uint_t index=part==0?seed:part==1?(seed<<16)|seed:UINT32_MAX-seed;
  assert(natClearPortForwardingRule(NULL,index)==ERROR_INVALID_PARAMETER);calls++;
  for(uint_t count=0;count<=4;count++) {
   memset(&context,seed%256,sizeof context);memset(rules,(seed+97)%256,sizeof rules);context.numPortForwardingRules=count;
   if(index<count){context.netContext=&net;context.portForwardingRules=rules;}
   memcpy(&expected,&context,sizeof context);memcpy(expected_rules,rules,sizeof rules);
   if(index<count)expected_rules[index].protocol=IPV4_PROTOCOL_NONE;
   error_t error=natClearPortForwardingRule(&context,index);calls++;
   assert(error==(index<count?NO_ERROR:ERROR_INVALID_PARAMETER));assert(memcmp(&context,&expected,sizeof context)==0);assert(memcmp(rules,expected_rules,sizeof rules)==0);
  }
  assert(memcmp(&net,&net_before,sizeof net)==0);
 }
 for(uint_t index=0;index<4;index++)for(unsigned mode=0;mode<4;mode++) {
  uint_t count=mode==0?index+1:mode==1?0x7FFFFFFFU:mode==2?0x80000000U:UINT32_MAX;
  memset(&context,index+mode,sizeof context);memset(rules,0xEA,sizeof rules);context.numPortForwardingRules=count;context.netContext=&net;context.portForwardingRules=rules;
  memcpy(&expected,&context,sizeof context);memcpy(expected_rules,rules,sizeof rules);expected_rules[index].protocol=IPV4_PROTOCOL_NONE;
  assert(natClearPortForwardingRule(&context,index)==NO_ERROR);calls++;assert(memcmp(&context,&expected,sizeof context)==0);assert(memcmp(rules,expected_rules,sizeof rules)==0);
 }
 static const NatContext readonly_a={.numPortForwardingRules=3};
 static const NatContext readonly_b={.numPortForwardingRules=0};
 assert(natClearPortForwardingRule((NatContext *)&readonly_a,3)==ERROR_INVALID_PARAMETER);calls++;
 assert(natClearPortForwardingRule((NatContext *)&readonly_b,UINT32_MAX)==ERROR_INVALID_PARAMETER);calls++;
 assert(memcmp(&net,&net_before,sizeof net)==0);assert(calls==1179666UL);
 printf("actual_calls=%lu; exact results and complete context/table/net frames passed\n",calls);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['core/net.c',str(r.parent/'Common/os_port_none.c'),'-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m and int(m[1])==1179666;v.write_json(out/'result.json',{'actual_calls':int(m[1]),'inputs_unchanged':True,'scope':'Three uint32 index partitions, counts 0..4, NULL errors, 256 context/table patterns, unused rule/net pointer bytes on error, selected slots with huge declared counts but four-entry backing, two static const out-of-range contexts. Actual netLock/netUnlock and no-RTOS mutex bodies. Exact errors and complete context/table/net frames; ASan/UBSan.'});print(text)
