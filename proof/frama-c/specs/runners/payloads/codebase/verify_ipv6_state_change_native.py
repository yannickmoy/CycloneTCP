"""Full-width state samples, exact frames and actual read-only no-write controls."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'ipv6__ipv6_misc.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "ipv6/ipv6_misc.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#ifdef IPV6_CHANGE_ADDR_STATE_HOOK
#error This review uses the default hook-free configuration
#endif
_Static_assert(sizeof(Ipv6AddrState)==4,"Reviewed uint32 enum representation");
static const Ipv6AddrEntry fixed[]={
 {.state=(Ipv6AddrState)0}, {.state=(Ipv6AddrState)1},
 {.state=(Ipv6AddrState)2}, {.state=(Ipv6AddrState)4},
 {.state=(Ipv6AddrState)0x80000000U}, {.state=(Ipv6AddrState)UINT32_MAX}
};
int main(void) {
 Ipv6AddrEntry entry,expected;unsigned long calls=0;
 for(unsigned part=0;part<3;part++)for(uint32_t seed=0;seed<65536;seed++)for(unsigned mode=0;mode<4;mode++) {
  uint32_t old=part==0?seed:part==1?(seed<<16)|seed:UINT32_MAX-seed;
  uint32_t next=mode==0?old:mode==1?0:mode==2?UINT32_MAX:old^0x80000000U;
  memset(&entry,seed%256,sizeof entry);entry.state=(Ipv6AddrState)old;
  memcpy(&expected,&entry,sizeof entry);expected.state=(Ipv6AddrState)next;
  ipv6ChangeAddrState(&entry,(Ipv6AddrState)next);calls++;assert(memcmp(&entry,&expected,sizeof entry)==0);
 }
 for(unsigned k=0;k<sizeof fixed/sizeof fixed[0];k++) {
  memcpy(&expected,&fixed[k],sizeof expected);
  ipv6ChangeAddrState((Ipv6AddrEntry *)&fixed[k],fixed[k].state);calls++;
  assert(memcmp(&fixed[k],&expected,sizeof expected)==0);
 }
 assert(calls==786438UL);printf("actual_calls=%lu; full-width states, complete frames and static const no-write cases passed\n",calls);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m and int(m[1])==786438;v.write_json(out/'result.json',{'actual_calls':int(m[1]),'inputs_unchanged':True,'scope':'Three uint32 old-state partitions, equal/zero/max/high-bit-flipped new states and 256 object byte patterns, plus six actual static const entries with unchanged state. Exact state and complete object frame, no hook defined. ASan/UBSan.'});print(text)
