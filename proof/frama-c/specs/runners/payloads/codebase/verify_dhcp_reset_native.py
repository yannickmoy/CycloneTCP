"""Check actual DHCP reset effects across address/DNS capacities and manual flags."""
import argparse,pathlib,json,sys,shlex
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'dhcp__dhcp_client_misc.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "dhcp/dhcp_client_misc.c"
#include <assert.h>
#include <stdint.h>
#include <limits.h>
#include <stdio.h>
#include <string.h>
_Static_assert(sizeof(bool_t)==4 && (bool_t)-1<0,"Reviewed signed 32-bit manual flag");
int main(void) {
 const bool_t flags[]={0,1,-1,INT_MIN,INT_MAX,2,-2,0x40000000};
 unsigned calls=0;
 struct {uint32_t left;NetInterface interface;uint32_t right;} actual,expected;
 DhcpClientContext context,oldContext;
 for(unsigned pattern=0;pattern<16;pattern++)for(unsigned k=0;k<8;k++)for(unsigned i=0;i<IPV4_ADDR_LIST_SIZE;i++) {
  memset(&actual,pattern*17,sizeof actual);memcpy(&expected,&actual,sizeof actual);
  memset(&context,255-pattern*17,sizeof context);
  context.interface=&actual.interface;context.ipAddrIndex=i;context.manualDnsConfig=flags[k];memcpy(&oldContext,&context,sizeof context);
  expected.interface.ipv4Context.addrList[i].addr=IPV4_UNSPECIFIED_ADDR;
  expected.interface.ipv4Context.addrList[i].state=IPV4_ADDR_STATE_INVALID;
  expected.interface.ipv4Context.addrList[i].subnetMask=IPV4_UNSPECIFIED_ADDR;
  expected.interface.ipv4Context.addrList[i].defaultGateway=IPV4_UNSPECIFIED_ADDR;
  if(flags[k]==0)for(unsigned j=0;j<IPV4_DNS_SERVER_LIST_SIZE;j++)expected.interface.ipv4Context.dnsServerList[j]=IPV4_UNSPECIFIED_ADDR;
  dhcpClientResetConfig(&context);calls++;
  assert(memcmp(&actual,&expected,sizeof actual)==0);assert(memcmp(&context,&oldContext,sizeof context)==0);
 }
 assert(calls==128*IPV4_ADDR_LIST_SIZE);
 printf("addresses=%u; dns=%u; calls=%u; exact reset and complete frames passed\n",(unsigned)IPV4_ADDR_LIST_SIZE,(unsigned)IPV4_DNS_SERVER_LIST_SIZE,calls);
}
''')
extra={pathlib.Path(__file__).resolve(),native,control,profile/'config/net_config.h',run/'run-inputs.json'};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before);results=[]
try:
 for addresses in [1,3,7]:
  for dns in [1,2,4]:
   d=out/f'addr{addresses}-dns{dns}';d.mkdir();a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a[1:1]=[f'-DIPV4_ADDR_LIST_SIZE={addresses}',f'-DIPV4_DNS_SERVER_LIST_SIZE={dns}'];a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(d/'control')];v.command_run(a,d,'compile');v.command_run([str(d/'control')],d,'run');results.append({'address_capacity':addresses,'dns_capacity':dns,'actual_calls':128*addresses})
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);assert before==after
v.write_json(out/'result.json',{'inputs_unchanged':True,'actual_calls':sum(x['actual_calls'] for x in results),'profiles':results,'scope':'Every address slot in nine capacity profiles, eight manual flags including signed extremes, sixteen initialized byte patterns; exact reset and complete interface/client-context frames under ASan/UBSan. Native capacity coverage is separate from formal profile coverage.'});print(sum(x['actual_calls'] for x in results),'actual DHCP resets passed in nine profiles.')
