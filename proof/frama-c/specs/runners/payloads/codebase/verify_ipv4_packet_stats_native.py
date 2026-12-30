"""Exercise actual IPv4 packet counters and broadcast classification with an independent bitwise oracle."""
import argparse,pathlib,json,sys,shlex,re,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'ipv4__ipv4_misc.c';src=profile/'native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include "ipv4/ipv4_misc.h"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <stddef.h>
#include <string.h>
_Static_assert(IPV4_STATS_SUPPORT==ENABLED && IPV4_ADDR_LIST_SIZE==1 && sizeof(size_t)==8,"Reviewed counters, address-list size and length width");
static NetInterface object,expected;static NetContext context,wanted;static unsigned long inputs,outputs,classifier;
static int bc_oracle(uint32_t address,uint32_t key,uint32_t mask,unsigned state){if(address==UINT32_MAX)return 1;if(!state||mask==UINT32_MAX)return 0;int subnet=1,hosts=1;for(unsigned bit=0;bit<32;bit++){unsigned a=(address>>bit)%2,k=(key>>bit)%2,m=(mask>>bit)%2;if(m && a!=k)subnet=0;if(!m && !a)hosts=0;}return subnet&&hosts;}
static int mc_oracle(uint32_t address){unsigned first=((const uint8_t*)&address)[0];return first>=224 && first<=239;}
static void check(unsigned sample,unsigned maskpart,unsigned statepick,unsigned keypick){
 uint32_t mask=maskpart==0?sample:maskpart==1?sample<<16:sample*65537U;uint32_t key=(sample*2654435761U)^0xa5a5a5a5U;const unsigned states[]={0,IPV4_ADDR_STATE_TENTATIVE,IPV4_ADDR_STATE_VALID,UINT32_MAX};unsigned state=states[statepick];uint32_t address=keypick==0?UINT32_MAX:keypick==1?(key|~mask):keypick==2?key:IPV4_ADDR(224+(sample%16),(sample/256)%256,sample%256,1);
 uint64_t lengths[]={0,1,UINT64_MAX,((uint64_t)sample<<48)|((uint64_t)sample<<16)|sample};size_t length=lengths[(sample+statepick+keypick)%4];uint64_t values[]={0,1,UINT64_MAX,((uint64_t)sample<<48)|((uint64_t)sample<<32)|((uint64_t)sample<<16)|sample};uint64_t a=values[(sample+keypick)%4],z=values[(sample+keypick+1)%4];int bc=bc_oracle(address,key,mask,state),mc=!bc&&mc_oracle(address);
 for(unsigned side=0;side<2;side++){
  memset(&object,sample&255,sizeof object);memset(&context,(sample>>8)&255,sizeof context);object.netContext=&context;object.ipv4Context.addrList[0].state=(Ipv4AddrState)state;object.ipv4Context.addrList[0].addr=key;object.ipv4Context.addrList[0].subnetMask=mask;
#define SET(name) object.ipv4IfStats.name=a;context.ipv4SystemStats.name=z
  SET(inBcastPkts);SET(inMcastPkts);SET(inMcastOctets);SET(outBcastPkts);SET(outMcastPkts);SET(outMcastOctets);SET(outTransmits);SET(outOctets);
#undef SET
  memcpy(&expected,&object,sizeof object);memcpy(&wanted,&context,sizeof context);
#define ADD(name,amount) expected.ipv4IfStats.name+=(uint64_t)(amount);wanted.ipv4SystemStats.name+=(uint64_t)(amount)
  if(side==0){if(bc){ADD(inBcastPkts,1);}else if(mc){ADD(inMcastPkts,1);ADD(inMcastOctets,length);}ipv4UpdateInStats(&object,address,length);inputs++;}
  else{if(bc){ADD(outBcastPkts,1);}else if(mc){ADD(outMcastPkts,1);ADD(outMcastOctets,length);}ADD(outTransmits,1);ADD(outOctets,length);ipv4UpdateOutStats(&object,address,length);outputs++;}
#undef ADD
  assert(!memcmp(&object,&expected,sizeof object));assert(!memcmp(&context,&wanted,sizeof context));
 }
 assert(ipv4IsBroadcastAddr(&object,address)==bc);assert(!memcmp(&object,&expected,sizeof object));assert(!memcmp(&context,&wanted,sizeof context));classifier++;
}
int main(void){for(unsigned sample=0;sample<65536;sample++)for(unsigned maskpart=0;maskpart<3;maskpart++)for(unsigned state=0;state<4;state++)for(unsigned key=0;key<4;key++)check(sample,maskpart,state,key);printf("inputs=%lu; outputs=%lu; classifier=%lu; actual enabled packet counters and broadcast helper, independent per-bit classification, noncontiguous masks, full-width values, modulo wrap and whole object frames passed\n",inputs,outputs,classifier);}
''');extra={src,control,pathlib.Path(__file__),run/'run-inputs.json',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['ipv4/ipv4_misc.c','-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');s=(w/'run.log').read_text();counts={key:int(value) for key,value in re.findall(r'(inputs|outputs|classifier)=(\d+);',s)};assert len(counts)==3;counts.update(actual_source_bodies=True,omitted_definitions=[]);v.write_json(w/'result.json',counts);print(counts,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
