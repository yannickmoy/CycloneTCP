"""Exercise actual NAT range forwarding with full-width port boundary patterns."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'nat__nat.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "nat/nat.c"
#include <assert.h>
#include <stdint.h>
#include <limits.h>
#include <stdio.h>
#include <string.h>
#if !defined(USE_NO_RTOS)
#error Requires pinned no-RTOS locks
#endif
_Static_assert(sizeof(uint_t)==4 && (uint_t)-1>0 && sizeof(uint16_t)==2 && sizeof(int)==4,"Reviewed integer layout");
static unsigned long calls;
static void check(NatContext *context,uint_t index,Ipv4Protocol protocol,uint16_t lo,uint16_t hi,NetInterface *iface,Ipv4Addr ip,uint16_t dest,NatPortForwardingRule *rules) {
 NatContext expected;NatPortForwardingRule expected_rules[4];memcpy(&expected,context,sizeof expected);memcpy(expected_rules,rules,sizeof expected_rules);
 error_t want=index>=context->numPortForwardingRules?ERROR_INVALID_PARAMETER:(protocol!=IPV4_PROTOCOL_TCP && protocol!=IPV4_PROTOCOL_UDP)?ERROR_INVALID_PROTOCOL:NO_ERROR;
 if(want==NO_ERROR) {
  assert(index<4 && context->portForwardingRules==rules);NatPortForwardingRule *e=&expected_rules[index];
  e->protocol=protocol;e->publicPortMin=lo;e->publicPortMax=hi;e->privateInterface=iface;e->privateIpAddr=ip;e->privatePortMin=dest;
  e->privatePortMax=(uint16_t)(((uint64_t)dest+hi+65536U-lo)%65536U);
 }
 error_t error=natSetPortRangeForwardingRule(context,index,protocol,lo,hi,iface,ip,dest);calls++;
 assert(error==want);assert(memcmp(context,&expected,sizeof expected)==0);assert(memcmp(rules,expected_rules,sizeof expected_rules)==0);
}
int main(void) {
 static NetContext net;static NetInterface iface;NetContext net_before;NetInterface iface_before;NatContext context;NatPortForwardingRule rules[4];
 memset(&net,0xA5,sizeof net);memcpy(&net_before,&net,sizeof net);memset(&iface,0x59,sizeof iface);memcpy(&iface_before,&iface,sizeof iface);
 for(unsigned part=0;part<3;part++)for(uint32_t seed=0;seed<65536;seed++) {
  Ipv4Addr ip=part==0?seed:part==1?(seed<<16)|seed:UINT32_MAX-seed;NetInterface *privateInterface=seed&1?&iface:&iface+1;
  for(unsigned mode=0;mode<4;mode++)for(uint_t index=0;index<4;index++)for(unsigned transport=0;transport<2;transport++) {
   uint16_t lo=mode==0?seed:mode==1?seed:mode==2?0:UINT16_MAX;
   uint16_t hi=mode==0?seed:mode==1?0:seed;
   uint16_t dest=mode==0?seed:mode==1?UINT16_MAX-seed:mode==2?seed:UINT16_MAX;
   memset(&context,seed%256,sizeof context);memset(rules,(seed+97)%256,sizeof rules);context.netContext=&net;context.portForwardingRules=rules;context.numPortForwardingRules=4;
   check(&context,index,transport?IPV4_PROTOCOL_TCP:IPV4_PROTOCOL_UDP,lo,hi,privateInterface,ip,dest,rules);
  }
  uint_t value=part==0?seed:part==1?(seed<<16)|seed:UINT32_MAX-seed;
  memset(&context,seed%256,sizeof context);memset(rules,(seed+97)%256,sizeof rules);context.numPortForwardingRules=1;
  if(value==IPV4_PROTOCOL_TCP || value==IPV4_PROTOCOL_UDP){context.netContext=&net;context.portForwardingRules=rules;}
  check(&context,0,(Ipv4Protocol)value,1000,999,privateInterface,ip,65000,rules);
  assert(natSetPortRangeForwardingRule(NULL,value,IPV4_PROTOCOL_TCP,0,UINT16_MAX,privateInterface,ip,0)==ERROR_INVALID_PARAMETER);calls++;
  assert(natSetPortRangeForwardingRule(&context+1,value,IPV4_PROTOCOL_TCP,0,UINT16_MAX,NULL,ip,0)==ERROR_INVALID_PARAMETER);calls++;
  NatContext unchanged;memcpy(&unchanged,&context,sizeof context);
  assert(natSetPortRangeForwardingRule(&context,value,IPV4_PROTOCOL_TCP,0,UINT16_MAX,NULL,ip,0)==ERROR_INVALID_PARAMETER);calls++;assert(memcmp(&context,&unchanged,sizeof context)==0);
  for(uint_t count=0;count<=4;count++) {
   memset(&context,seed%256,sizeof context);memset(rules,(seed+97)%256,sizeof rules);context.numPortForwardingRules=count;
   if(value<count){context.netContext=&net;context.portForwardingRules=rules;}
   check(&context,value,IPV4_PROTOCOL_TCP,UINT16_MAX,0,privateInterface,ip,0,rules);
  }
  assert(memcmp(&net,&net_before,sizeof net)==0);assert(memcmp(&iface,&iface_before,sizeof iface)==0);
 }
 for(uint_t index=0;index<4;index++)for(unsigned mode=0;mode<4;mode++)for(unsigned transport=0;transport<2;transport++) {
  memset(&context,index+mode,sizeof context);memset(rules,0xEA,sizeof rules);context.netContext=&net;context.portForwardingRules=rules;
  context.numPortForwardingRules=mode==0?index+1:mode==1?0x7FFFFFFFU:mode==2?0x80000000U:UINT32_MAX;
  check(&context,index,transport?IPV4_PROTOCOL_TCP:IPV4_PROTOCOL_UDP,UINT16_MAX,0,&iface+1,UINT32_MAX,0,rules);
 }
 static const NatContext readonly_empty={.numPortForwardingRules=0},readonly_unsupported={.numPortForwardingRules=1};
 assert(natSetPortRangeForwardingRule((NatContext *)&readonly_empty,UINT32_MAX,IPV4_PROTOCOL_TCP,0,0,&iface,0,0)==ERROR_INVALID_PARAMETER);calls++;
 assert(natSetPortRangeForwardingRule((NatContext *)&readonly_unsupported,0,IPV4_PROTOCOL_NONE,0,0,&iface,0,0)==ERROR_INVALID_PROTOCOL);calls++;
 assert(natSetPortRangeForwardingRule((NatContext *)(&readonly_empty+1),0,IPV4_PROTOCOL_TCP,0,0,NULL,0,0)==ERROR_INVALID_PARAMETER);calls++;
 assert(memcmp(&net,&net_before,sizeof net)==0);assert(memcmp(&iface,&iface_before,sizeof iface)==0);assert(calls==8060963UL);
 printf("actual_calls=%lu; exact errors, fields, wrapped port arithmetic and frames passed\n",calls);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['core/net.c',str(r.parent/'Common/os_port_none.c'),'-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m and int(m[1])==8060963;v.write_json(out/'result.json',{'actual_calls':int(m[1]),'inputs_unchanged':True,'scope':'Three uint32 IP/protocol/index partitions, four full-uint16 port patterns including inverted ranges and wrap, four selected slots, both accepted protocols, 256 context/table patterns, live/one-past private-interface values, all early error guards, huge declared counts with selected-only storage and static const unused/error contexts. Wide uint64 modulo oracle; exact result/field/context/table checks and net/interface frames after each seed group. Actual no-RTOS locks; ASan/UBSan.'});print(text)
