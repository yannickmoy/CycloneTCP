"""Check actual DHCP pool membership against a host-order interval oracle."""
import argparse,pathlib,json,sys,shlex
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'dhcp__dhcp_server_misc.c';src=profile/'native-command.txt';h=out/'control.c';h.write_text(r'''
#include "dhcp/dhcp_server_misc.c"
#include <assert.h>
#include <stdint.h>
#include <string.h>
#include <stdio.h>
_Static_assert(IPV4_ADDR_LIST_SIZE==1 && sizeof(Ipv4Addr)==4,"Reviewed table and scalar layout");
static Ipv4Addr network(uint32_t host) {
 unsigned char bytes[4]={(unsigned char)(host>>24),(unsigned char)(host>>16),(unsigned char)(host>>8),(unsigned char)host};Ipv4Addr result;memcpy(&result,bytes,4);return result;
}
int main(void) {
 const uint32_t bounds[]={0,1,0x01000000U,0x10203040U,0xfffffffeU,UINT32_MAX};
 const uint32_t queries[]={0,1,255,256,0x01020304U,0x80000000U,0xfffffffeU,UINT32_MAX};
 const Ipv4AddrState states[]={0,1,2,3,UINT32_MAX,0x80000000U};
 unsigned calls=0,accepted=0,rejected=0;
 for(unsigned lo=0;lo<6;lo++)for(unsigned hi=0;hi<6;hi++)for(unsigned q=0;q<8;q++)for(unsigned st=0;st<6;st++)for(unsigned mismatch=0;mismatch<2;mismatch++) {
  DhcpServerContext context={0};NetInterface iface={0};context.interface=&iface;context.ipAddrRangeMin=network(bounds[lo]);context.ipAddrRangeMax=network(bounds[hi]);
  Ipv4Addr query=network(queries[q]);iface.ipv4Context.addrList[0].state=states[st];iface.ipv4Context.addrList[0].addr=query^mismatch;
  unsigned char before_context[sizeof(context)],before_iface[sizeof(iface)];memcpy(before_context,&context,sizeof(context));memcpy(before_iface,&iface,sizeof(iface));
  bool_t expected=bounds[lo]<=queries[q] && queries[q]<=bounds[hi] && (states[st]==IPV4_ADDR_STATE_INVALID || mismatch) ? TRUE : FALSE;
  bool_t actual=dhcpServerIsIpAddrInPool(&context,query);assert(actual==expected);assert(memcmp(before_context,&context,sizeof(context))==0);assert(memcmp(before_iface,&iface,sizeof(iface))==0);calls++;if(actual)accepted++;else rejected++;
 }
 DhcpServerContext below;NetInterface unwritten;below.interface=&unwritten+1;below.ipAddrRangeMin=network(0x10203040U);
 assert(dhcpServerIsIpAddrInPool(&below,network(0x01000000U))==FALSE);calls++;rejected++;
 below.interface=NULL;below.ipAddrRangeMax=network(0xa0b0c0d0U);
 assert(dhcpServerIsIpAddrInPool(&below,network(0xf0000000U))==FALSE);calls++;rejected++;
 assert(calls==3458);printf("calls=%u accepted=%u rejected=%u; range, byte order, host exclusion and preservation passed\n",calls,accepted,rejected);
}
''');a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(h);helper=r.parent/'Common/cpu_endian.c';a+=[str(helper),'-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')];extra={src,h,helper,profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before);v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run');after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'result.json',{'inputs_unchanged':before==after,'cases':3458,'scope':'Six lower/upper host-order bounds including inverted ranges, eight queries, six state patterns, matching/differing host addresses, plus short-circuit unreadable interface and unwritten maximum. Byte-array construction supplies network-order inputs independently of the actual swap helper. Native finite corroboration only.'});assert before==after;print((out/'run.log').read_text())
