"""Exercise first-slot getters, actual indexed bodies and actual no-RTOS locks."""
import argparse,pathlib,json,sys,shlex
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'ipv4__ipv4.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''
#include "ipv4/ipv4.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(sizeof(Ipv4Addr)==4 && sizeof(Ipv4AddrState)==4 && (Ipv4AddrState)-1>0,"Reviewed unsigned widths");
_Static_assert(IPV4_ADDR_LIST_SIZE>=1,"First slot exists");
static unsigned calls;
typedef error_t (*Getter)(NetInterface *,Ipv4Addr *);
static void check(Getter getter,unsigned kind,uint32_t value,uint32_t state) {
 NetInterface iface,expected;NetContext net,saved_net;Ipv4Addr output=0xE5E5E5E5;
 memset(&iface,0xA5,sizeof iface);memset(&net,0xCC,sizeof net);iface.netContext=&net;
 iface.ipv4Context.addrList[0].state=(Ipv4AddrState)state;
 Ipv4Addr *field=kind==0?&iface.ipv4Context.addrList[0].addr:kind==1?&iface.ipv4Context.addrList[0].subnetMask:&iface.ipv4Context.addrList[0].defaultGateway;
 *field=value;memcpy(&expected,&iface,sizeof iface);memcpy(&saved_net,&net,sizeof net);
 assert(getter(NULL,&output+1)==ERROR_INVALID_PARAMETER);calls++;
 assert(getter(&iface+1,NULL)==ERROR_INVALID_PARAMETER);calls++;
 assert(getter(NULL,NULL)==ERROR_INVALID_PARAMETER);calls++;
 assert(output==0xE5E5E5E5);assert(memcmp(&iface,&expected,sizeof iface)==0);
 uint32_t want=kind==0&&state!=IPV4_ADDR_STATE_VALID?0:value;
 assert(getter(&iface,&output)==NO_ERROR);calls++;assert(output==want);assert(memcmp(&iface,&expected,sizeof iface)==0);
 assert(getter(&iface,field)==NO_ERROR);calls++;
 Ipv4Addr *wanted_field=kind==0?&expected.ipv4Context.addrList[0].addr:kind==1?&expected.ipv4Context.addrList[0].subnetMask:&expected.ipv4Context.addrList[0].defaultGateway;
 *wanted_field=want;assert(memcmp(&iface,&expected,sizeof iface)==0);
 assert(getter(&iface,&iface.id)==NO_ERROR);calls++;expected.id=want;
 assert(memcmp(&iface,&expected,sizeof iface)==0);assert(memcmp(&net,&saved_net,sizeof net)==0);
}
int main(void) {
 const Getter getters[]={ipv4GetHostAddr,ipv4GetSubnetMask,ipv4GetDefaultGateway};
 const uint32_t states[]={0,1,2,3,UINT32_MAX,0x80000000,65535,0x40000000};
 for(unsigned k=0;k<3;k++)for(unsigned seed=0;seed<256;seed++)for(unsigned j=0;j<8;j++)check(getters[k],k,0x01010101U*seed,states[j]);
 assert(calls==36864);printf("calls=%u; actual wrappers/indexed getters/no-RTOS locks, NULL/one-past errors, uint32 values/states, self/cross-field aliases and complete interface/context frames passed\n",calls);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['core/net.c',str(r.parent/'Common/os_port_none.c'),'-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after
v.write_json(out/'result.json',{'inputs_unchanged':True,'actual_valid_calls':36864,'scope':'Three actual wrappers and indexed getters, actual core/no-RTOS mutex helpers; 256 uint32 byte patterns, eight uint32 states, six call cases; complete interface/context frame and exact results.'});print((out/'run.log').read_text())
