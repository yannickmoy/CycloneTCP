"""Exercise actual broadcast output, including input-field aliases and full frames."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'ipv4__ipv4_misc.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "ipv4/ipv4_misc.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(IPV4_ADDR_LIST_SIZE==1 && sizeof(Ipv4AddrState)==4 && (Ipv4AddrState)-1>0,"Reviewed one-slot unsigned-state profile");
int main(void) {
 NetInterface interface,want;struct {unsigned before;Ipv4Addr value;unsigned after;} output,expected;
 const Ipv4AddrState states[]={IPV4_ADDR_STATE_INVALID,IPV4_ADDR_STATE_TENTATIVE,IPV4_ADDR_STATE_VALID,UINT32_MAX};unsigned calls=0,mask_alias_calls=0;
 for(unsigned part=0;part<3;part++)for(uint32_t low=0;low<65536;low++)for(unsigned state=0;state<4;state++)for(unsigned mode=0;mode<3;mode++) {
  Ipv4Addr address=part==0?low:part==1?(low<<16):UINT32_MAX-low,mask=(low*0x01010101U)^UINT32_MAX;
  memset(&interface,low%256,sizeof interface);interface.ipv4Context.addrList[0].state=states[state];interface.ipv4Context.addrList[0].addr=address;interface.ipv4Context.addrList[0].subnetMask=mask;memcpy(&want,&interface,sizeof interface);
  memset(&output,0x55,sizeof output);output.before=0x12345678;output.value=low;output.after=0x87654321;memcpy(&expected,&output,sizeof output);
  Ipv4Addr *dest=mode==0?&output.value:mode==1?&interface.ipv4Context.addrList[0].addr:&interface.ipv4Context.addrList[0].subnetMask;
  uint32_t broadcast=0;for(unsigned bit=0;bit<32;bit++)if(((address>>bit)&1U) || !((mask>>bit)&1U))broadcast|=1U<<bit;
  if(state!=0){if(mode==0)expected.value=broadcast;else if(mode==1)want.ipv4Context.addrList[0].addr=broadcast;else{want.ipv4Context.addrList[0].subnetMask=UINT32_MAX;mask_alias_calls++;}}
  error_t result=ipv4GetBroadcastAddr(&interface,dest);calls++;assert(result==(state==0?ERROR_NO_ADDRESS:NO_ERROR));assert(memcmp(&interface,&want,sizeof interface)==0);assert(memcmp(&output,&expected,sizeof output)==0);
 }
 assert(ipv4GetBroadcastAddr(NULL,&output.value+1)==ERROR_INVALID_PARAMETER);calls++;
 assert(ipv4GetBroadcastAddr(&interface+1,NULL)==ERROR_INVALID_PARAMETER);calls++;
 assert(ipv4GetBroadcastAddr(NULL,NULL)==ERROR_INVALID_PARAMETER);calls++;
 interface.ipv4Context.addrList[0].state=IPV4_ADDR_STATE_INVALID;memcpy(&want,&interface,sizeof interface);
 assert(ipv4GetBroadcastAddr(&interface,&output.value+1)==ERROR_NO_ADDRESS);calls++;assert(memcmp(&interface,&want,sizeof interface)==0);
 assert(calls==2359300 && mask_alias_calls==589824);printf("actual_calls=%u; mask_alias_calls=%u; bitwise oracle, input aliases and complete interface/output frames passed\n",calls,mask_alias_calls);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();m=re.search(r'actual_calls=(\d+); mask_alias_calls=(\d+);',text);assert m
v.write_json(out/'result.json',{'inputs_unchanged':True,'actual_calls':int(m[1]),'mask_alias_calls':int(m[2]),'scope':'Actual default one-slot getter. Three uint32 address partitions, four states, patterned masks, separate/address-alias/mask-alias outputs, NULL and one-past error pointers. Bit-by-bit oracle and complete interface/guarded-output frames. Native cases bounded; full scalar domains and initially unwritten aliased mask are checked by formal callers.'});print(text)
