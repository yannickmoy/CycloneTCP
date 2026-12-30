"""Exercise actual NAT rule lookup against a bitmask/lowest-index oracle."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'nat__nat_misc.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "nat/nat_misc.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(sizeof(uint_t)==4 && (uint_t)-1>0 && sizeof(Ipv4Protocol)==4 && (Ipv4Protocol)-1>0 && sizeof(uint16_t)==2,"Reviewed scalar layouts");
static void range(unsigned shape,uint16_t port,uint16_t *lo,uint16_t *hi) {
 if(shape==0){*lo=0;*hi=UINT16_MAX;}else if(shape==1){*lo=port;*hi=port;}else if(shape==2){*lo=(uint16_t)(port+1U);*hi=port;}else{*lo=(uint16_t)(port^UINT16_MAX);*hi=port;}
}
int main(void) {
 NatContext context,saved;NatIpPacket packet,savedPacket;NatPortForwardingRule rules[4],savedRules[4];NetInterface interfaces[2],savedInterfaces[2];unsigned long calls=0;
 NetInterface *pointers[]={NULL,&interfaces[0],&interfaces[1],interfaces+2};memset(interfaces,0x5C,sizeof interfaces);memcpy(savedInterfaces,interfaces,sizeof interfaces);
 for(unsigned part=0;part<3;part++)for(uint32_t seed=0;seed<65536;seed++)for(unsigned direction=0;direction<2;direction++)for(unsigned count=0;count<=4;count++)for(unsigned shape=0;shape<4;shape++) {
  uint32_t protocol=part==0?seed:part==1?(seed<<16)|seed:UINT32_MAX-seed;uint32_t ip=protocol^UINT32_C(0xA5A5A5A5);uint16_t port=(uint16_t)seed;
  memset(&context,seed%256,sizeof context);memset(&packet,seed%256,sizeof packet);memset(rules,seed%256,sizeof rules);
  context.publicInterface=pointers[seed%4];context.numPortForwardingRules=count;context.portForwardingRules=rules;
  packet.interface=pointers[(seed+direction)%4];packet.protocol=(Ipv4Protocol)protocol;packet.srcIpAddr=ip;packet.srcPort=port;packet.destPort=port;
  unsigned mask=0;
  for(unsigned j=0;j<4;j++) {
   rules[j].protocol=(Ipv4Protocol)(((j+shape)%3==1)?protocol^1U:protocol);rules[j].privateIpAddr=((j+shape)%4==2)?ip^1U:ip;
   rules[j].privateInterface=((j+shape)%3==0)?pointers[(seed+2)%4]:packet.interface;
   range((j+shape)%4,port,&rules[j].publicPortMin,&rules[j].publicPortMax);range((j+shape+1)%4,port,&rules[j].privatePortMin,&rules[j].privatePortMax);
   uint32_t lo=direction?rules[j].privatePortMin:rules[j].publicPortMin,hi=direction?rules[j].privatePortMax:rules[j].publicPortMax;
   unsigned match=lo<=hi && ((uint32_t)port-lo)<=hi-lo && (uint32_t)rules[j].protocol==protocol;
   if(direction)match=match && rules[j].privateInterface==packet.interface && rules[j].privateIpAddr==ip;
   mask|=match<<j;
  }
  mask&=(1U<<count)-1U;NatPortForwardingRule *wanted=mask?&rules[__builtin_ctz(mask)]:NULL;
  memcpy(&saved,&context,sizeof context);memcpy(&savedPacket,&packet,sizeof packet);memcpy(savedRules,rules,sizeof rules);
  assert(natMatchPortForwardingRule(&context,&packet)==wanted);calls++;
  assert(memcmp(&context,&saved,sizeof context)==0);assert(memcmp(&packet,&savedPacket,sizeof packet)==0);assert(memcmp(rules,savedRules,sizeof rules)==0);
 }
 NatPortForwardingRule early;memset(&early,0xA5,sizeof early);memset(&context,0xA5,sizeof context);memset(&packet,0xA5,sizeof packet);
 context.publicInterface=NULL;context.portForwardingRules=&early;context.numPortForwardingRules=UINT32_MAX;packet.interface=NULL;packet.protocol=0;packet.destPort=0;early.protocol=0;early.publicPortMin=0;early.publicPortMax=0;
 assert(natMatchPortForwardingRule(&context,&packet)==&early);calls++;
 context.publicInterface=&interfaces[0];packet.srcIpAddr=0;packet.srcPort=0;early.privateInterface=NULL;early.privateIpAddr=0;early.privatePortMin=0;early.privatePortMax=0;
 assert(natMatchPortForwardingRule(&context,&packet)==&early);calls++;
 static const NatContext empty={.publicInterface=NULL,.numPortForwardingRules=0};static const NatIpPacket incoming={.interface=NULL,.protocol=0,.destPort=0};assert(natMatchPortForwardingRule((NatContext *)&empty,&incoming)==NULL);calls++;
 static const NatPortForwardingRule readonly={.protocol=0,.publicPortMin=0,.publicPortMax=0};static const NatContext readContext={.publicInterface=NULL,.portForwardingRules=(NatPortForwardingRule *)&readonly,.numPortForwardingRules=1};assert(natMatchPortForwardingRule((NatContext *)&readContext,&incoming)==&readonly);calls++;
 for(unsigned direction=0;direction<2;direction++)for(unsigned mode=0;mode<2;mode++) {
  context.publicInterface=NULL;context.numPortForwardingRules=0;context.portForwardingRules=mode?rules+4:NULL;packet.interface=direction?&interfaces[0]:NULL;memcpy(&saved,&context,sizeof context);memcpy(&savedPacket,&packet,sizeof packet);
  assert(natMatchPortForwardingRule(&context,&packet)==NULL);calls++;assert(memcmp(&context,&saved,sizeof context)==0);assert(memcmp(&packet,&savedPacket,sizeof packet)==0);
 }
 assert(memcmp(interfaces,savedInterfaces,sizeof interfaces)==0);assert(calls==7864328UL);printf("actual_calls=%lu; first-match bitmask oracle, short circuits and object frames passed\n",calls);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve(),b/'nat-rule-match-contexts.json'};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m and int(m[1])==7864328;v.write_json(out/'result.json',{'actual_calls':int(m[1]),'inputs_unchanged':True,'scope':'Three uint32 protocol/IP partitions, all uint16 query ports, inbound/outbound, counts 0..4, four distinct public/private range patterns including inverted/wrapped endpoints, NULL/live/one-past opaque interfaces, mismatching interface/protocol/IP combinations and duplicate matches. Lowest-bit match-mask oracle with complete context/packet/table frames in main sweep, huge-count first-match prefix controls, actual static const contexts/rule, empty NULL/one-past table pointers, final interface frame check. ASan/UBSan.'});print(text)
