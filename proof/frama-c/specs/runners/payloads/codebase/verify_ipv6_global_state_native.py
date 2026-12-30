"""Check actual IPv6 state lookup, including wrapped global-address indices."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'ipv6__ipv6.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "ipv6/ipv6.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include <limits.h>
_Static_assert(IPV6_SUPPORT==ENABLED && IPV6_ADDR_LIST_SIZE==3,"Reviewed enabled three-slot profile");
_Static_assert(sizeof(uint_t)==4 && (uint_t)-1>0 && sizeof(Ipv6AddrState)==4 && (Ipv6AddrState)-1>0,"Reviewed unsigned index/state domains");
int main(void) {
 NetInterface interface,before;unsigned calls=0,wrap_observations=0;const unsigned patterns[]={0,0x55,0xff};
 for(unsigned pattern=0;pattern<3;pattern++) {
  memset(&interface,patterns[pattern],sizeof interface);
  for(unsigned k=0;k<IPV6_ADDR_LIST_SIZE;k++)interface.ipv6Context.addrList[k].state=(Ipv6AddrState)(0x11111111u*(k+1)^patterns[pattern]);
  memcpy(&before,&interface,sizeof interface);
  for(unsigned part=0;part<3;part++)for(uint32_t low=0;low<65536;low++) {
   uint_t index=part==0?low:part==1?(low<<16):UINT32_MAX-low;
   uint64_t widened=(uint64_t)index+1;uint_t slot=(uint_t)(widened & UINT32_MAX);
   Ipv6AddrState expected=slot<IPV6_ADDR_LIST_SIZE?before.ipv6Context.addrList[slot].state:IPV6_ADDR_STATE_INVALID;
   Ipv6AddrState result=ipv6GetGlobalAddrState(&interface,index);calls++;assert(result==expected);
   if(index==UINT32_MAX){assert(result==before.ipv6Context.addrList[0].state && result!=IPV6_ADDR_STATE_INVALID);wrap_observations++;}
   result=ipv6GetGlobalAddrState(NULL,index);calls++;assert(result==IPV6_ADDR_STATE_INVALID);
   assert(memcmp(&interface,&before,sizeof interface)==0);
  }
  assert(ipv6GetGlobalAddrState(&interface+1,IPV6_ADDR_LIST_SIZE-1)==IPV6_ADDR_STATE_INVALID);calls++;
  assert(memcmp(&interface,&before,sizeof interface)==0);
 }
 assert(calls==1179651 && wrap_observations==3);printf("actual_calls=%u; wrap_observations=%u; widened index oracle and full interface frames passed\n",calls,wrap_observations);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();m=re.search(r'actual_calls=(\d+); wrap_observations=(\d+);',text);assert m
v.write_json(out/'result.json',{'inputs_unchanged':True,'actual_calls':int(m[1]),'wrap_observations':int(m[2]),'scope':'Actual enabled three-slot getter, three uint32 index partitions over three complete object patterns, NULL companions and one-past invalid-index interfaces. Widened arithmetic oracle preserves uint_t wrap. UINT_MAX returns the nonzero state in slot zero in all three controls.'});print(text)
