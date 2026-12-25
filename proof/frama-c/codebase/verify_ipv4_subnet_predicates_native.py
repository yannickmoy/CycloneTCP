"""Exercise actual subnet predicates with per-bit membership/broadcast oracles."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();results=[]
for item in json.load((b/'ipv4-subnet-predicates-contexts.json').open()):
 fn=item['fn'];bc=item['kind']=='broadcast';work=out/fn;work.mkdir();profile=run/'ipv4__ipv4_misc.c';native=profile/'native-command.txt';control=work/'control.c'
 source=r'''#include "ipv4/ipv4_misc.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(IPV4_ADDR_LIST_SIZE==1 && sizeof(Ipv4AddrState)==4 && (Ipv4AddrState)-1>0,"Reviewed one-slot uint32 profile");
static unsigned expected(uint32_t state,uint32_t address,uint32_t mask,uint32_t key) {
 if(@BROADCAST@ && key==UINT32_MAX)return 1;
 if(state==IPV4_ADDR_STATE_INVALID)return 0;
 unsigned hosts=0;
 for(uint64_t bit=1;bit<=UINT32_MAX;bit*=2) {
  unsigned mb=(mask/bit)%2,kb=(key/bit)%2,ab=(address/bit)%2;
  if(mb){if(kb!=ab)return 0;}
  else {hosts++;if(@BROADCAST@ && !kb)return 0;}
 }
 return !@BROADCAST@ || hosts>0;
}
int main(void) {
 NetInterface interface,before;unsigned calls=0;const Ipv4AddrState states[]={IPV4_ADDR_STATE_INVALID,IPV4_ADDR_STATE_TENTATIVE,IPV4_ADDR_STATE_VALID,UINT32_MAX};
 for(unsigned part=0;part<3;part++)for(uint32_t low=0;low<65536;low++)for(unsigned state=0;state<4;state++)for(unsigned q=0;q<4;q++) {
  memset(&interface,low%256,sizeof interface);uint32_t mask=part==0?low:part==1?low<<16:UINT32_MAX-low,address=(low*0x00010001U)^0xA55A5AA5U;
  uint32_t key=q==0?address:q==1?address^mask:q==2?address|~mask:UINT32_MAX;
  interface.ipv4Context.addrList[0].state=states[state];interface.ipv4Context.addrList[0].addr=address;interface.ipv4Context.addrList[0].subnetMask=mask;memcpy(&before,&interface,sizeof interface);
  unsigned want=expected(states[state],address,mask,key);assert(@FN@(&interface,key)==(want?TRUE:FALSE));calls++;assert(memcmp(&interface,&before,sizeof interface)==0);
 }
 @GLOBAL@
 assert(calls==@CALLS@);printf("actual_calls=%u; numeric bit oracle and complete interface frames passed\n",calls);
}
'''.replace('@BROADCAST@','1' if bc else '0').replace('@FN@',fn).replace('@CALLS@',str(3145730 if bc else 3145728)).replace('@GLOBAL@','assert('+fn+'(NULL,UINT32_MAX)==TRUE);calls++;assert('+fn+'(&interface+1,UINT32_MAX)==TRUE);calls++;' if bc else '')
 control.write_text(source);extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve(),b/'ipv4-subnet-predicates-contexts.json'};before=v.inputs(extra);v.write_json(work/'inputs-before.json',before)
 a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(work/'control')]
 try:v.command_run(a,work,'compile');v.command_run([str(work/'control')],work,'run')
 finally:
  after=v.inputs(extra);v.write_json(work/'inputs-after.json',after);v.write_json(work/'status.json',{'inputs_unchanged':before==after})
 assert before==after;text=(work/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m;result={'function':fn,'actual_calls':int(m[1]),'inputs_unchanged':True};results.append(result);v.write_json(work/'result.json',result);print(fn,text,flush=True)
v.write_json(out/'result.json',{'targets':results,'actual_calls':sum(x['actual_calls'] for x in results),'scope':'Default one-slot C bodies, three uint32 mask partitions, four states including TENTATIVE and UINT32_MAX, four key constructions, 256 full-object byte patterns; per-bit numeric membership/broadcast oracle and full interface frames. Global broadcast also NULL/one-past interface. ASan/UBSan; no contiguous-mask restriction.'})
