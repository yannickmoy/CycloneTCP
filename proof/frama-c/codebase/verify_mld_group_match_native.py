"""Exercise the actual MLD group predicate and actual IPv6 constants under ASan/UBSan."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'mld__mld_node_misc.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "mld/mld_node_misc.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(sizeof(Ipv6Addr)==16 && sizeof(MldNodeGroupState)==4 && (MldNodeGroupState)-1>0,"Reviewed layout");
static int reference(const MldNodeGroup *group,const Ipv6Addr *query) {
 if(group->state==0)return 0;
 int zero=1,equal=1;
 for(unsigned k=0;k<16;k++){if(query->b[k]!=0)zero=0;if(query->b[k]!=group->addr.b[k])equal=0;}
 return zero||equal;
}
int main(void){
 MldNodeGroup group,before;Ipv6Addr query,qbefore;unsigned long calls=0;
 for(uint32_t pair=0;pair<65536;pair++)for(unsigned where=0;where<16;where++)for(unsigned active=0;active<2;active++){
  memset(&group,(pair+1)%256,sizeof group);memset(&group.addr,0,sizeof group.addr);memset(&query,0,sizeof query);
  group.state=active?UINT32_MAX:0;group.addr.b[where]=(uint8_t)pair;query.b[where]=(uint8_t)(pair>>8);
  memcpy(&before,&group,sizeof group);memcpy(&qbefore,&query,sizeof query);
  assert(mldNodeMatchGroup(&group,&query)==reference(&group,&query));calls++;
  assert(memcmp(&group,&before,sizeof group)==0 && memcmp(&query,&qbefore,sizeof query)==0);
 }
 const MldNodeGroupState states[]={0,1,3,UINT32_MAX};
 for(uint32_t pattern=0;pattern<65536;pattern++)for(unsigned s=0;s<4;s++){
  memset(&group,pattern%256,sizeof group);group.state=states[s];
  for(unsigned k=0;k<16;k++)group.addr.b[k]=(uint8_t)(pattern>>(k%2?8:0));
  memcpy(&before,&group,sizeof group);assert(mldNodeMatchGroup(&group,&group.addr)==(states[s]!=0));calls++;
  assert(memcmp(&group,&before,sizeof group)==0);
 }
 MldNodeGroup fresh;Ipv6Addr unwritten;fresh.state=0;
 assert(mldNodeMatchGroup(&fresh,NULL)==FALSE);calls++;
 assert(mldNodeMatchGroup(&fresh,&unwritten+1)==FALSE);calls++;
 assert(mldNodeMatchGroup(&fresh,&unwritten)==FALSE);calls++;
 fresh.state=1;static const Ipv6Addr zero={0};assert(mldNodeMatchGroup(&fresh,&zero)==TRUE);calls++;
 assert(calls==2359300UL);printf("actual_calls=%lu; every byte pair at every address position, inactive/active and four alias states, complete frames, ignored NULL/one-past, unread address wildcard passed\n",calls);
}
''')
extra={native,control,run/'run-inputs.json',profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
try:
 a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['ipv6/ipv6.c','-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')];v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m and int(m[1])==2359300;v.write_json(out/'result.json',{'actual_calls':int(m[1]),'inputs_unchanged':True,'scope':'Original MLD predicate and IPv6 constant definition under ASan/UBSan, host libc memcmp. Exhaustive byte-pair mutation at every position, inactive/active, four states for self aliases, complete frames, inactive NULL/one-past/unwritten query and active zero query with group address unwritten. Not exhaustive over every 128-bit address pair or every alias.'});print(text)
