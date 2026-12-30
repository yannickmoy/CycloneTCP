"""Exercise actual NAT detach/reset with ASan/UBSan and complete object-frame checks."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'nat__nat.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "nat/nat.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include <limits.h>
#if !defined(USE_NO_RTOS)
#error Requires pinned no-RTOS locks
#endif
_Static_assert(sizeof(uint_t)==4 && (uint_t)-1>0 && sizeof(bool_t)==4 && (bool_t)-1<0,"Reviewed count/running scalar layout");
int main(void) {
 static NetContext net,net_expected;NatContext context,other;NatSession sessions[2],saved_sessions[2];NatPortForwardingRule rules[2],saved_rules[2];unsigned char zero[sizeof(NatContext)]={0};unsigned long calls=0;
 const uint_t counts[]={0,1,2,4,255,65535,65536,UINT32_C(0x80000000),UINT32_MAX};const bool_t flags[]={INT_MIN,-1,0,1,INT_MAX};
 for(unsigned pattern=0;pattern<256;pattern++) {
  memset(&net,pattern,sizeof net);memcpy(&net_expected,&net,sizeof net);natDeinit(NULL);calls++;assert(memcmp(&net,&net_expected,sizeof net)==0);
  memset(sessions,pattern^0x59,sizeof sessions);memcpy(saved_sessions,sessions,sizeof sessions);memset(rules,pattern^0xA7,sizeof rules);memcpy(saved_rules,rules,sizeof rules);
  for(unsigned k=0;k<9;k++)for(unsigned flag=0;flag<5;flag++)for(unsigned old=0;old<4;old++)for(unsigned pointer=0;pointer<3;pointer++) {
   memset(&context,pattern,sizeof context);context.netContext=&net;context.numSessions=counts[k];context.numPortForwardingRules=counts[8-k];context.running=flags[flag];
   context.sessions=pointer==0?NULL:pointer==1?sessions:sessions+2;context.portForwardingRules=pointer==0?NULL:pointer==1?rules:rules+2;
   net.natContext=old==0?NULL:old==1?&context:old==2?&other:&other+1;memcpy(&net_expected,&net,sizeof net);net_expected.natContext=NULL;
   natDeinit(&context);calls++;
   assert(memcmp(&context,zero,sizeof context)==0);assert(memcmp(&net,&net_expected,sizeof net)==0);assert(memcmp(sessions,saved_sessions,sizeof sessions)==0);assert(memcmp(rules,saved_rules,sizeof rules)==0);
  }
 }
 assert(calls==138496UL);printf("actual_calls=%lu; detach, all-byte reset and complete net/session/rule frames passed\n",calls);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['core/net.c',str(r.parent/'Common/os_port_none.c'),'-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m and int(m[1])==138496;v.write_json(out/'result.json',{'actual_calls':int(m[1]),'inputs_unchanged':True,'scope':'256 context/net/session/rule patterns, nine counts through UINT32_MAX including oversized unused tables, five signed running values, four old parent NAT pointer values NULL/live/other/one-past, three unused table pointer choices NULL/live/one-past and NULL context calls. Exact all-byte reset and complete net/session/rule frames per call; actual no-RTOS locks and native memset, ASan/UBSan.'});print(text)
