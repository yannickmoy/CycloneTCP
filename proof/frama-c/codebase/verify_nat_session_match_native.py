"""Exercise actual NAT session lookup against a bitmask/lowest-index oracle."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'nat__nat_misc.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "nat/nat_misc.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(sizeof(uint_t)==4 && (uint_t)-1>0 && sizeof(Ipv4Protocol)==4 && (Ipv4Protocol)-1>0 && sizeof(uint16_t)==2,"Reviewed scalar layouts");
_Static_assert(ICMP_TYPE_ECHO_REPLY==0 && ICMP_TYPE_TIMESTAMP_REPLY==14 && ICMP_TYPE_ADDR_MASK_REPLY==18 && ICMP_TYPE_ECHO_REQUEST==8 && ICMP_TYPE_TIMESTAMP_REQUEST==13 && ICMP_TYPE_ADDR_MASK_REQUEST==17,"Predicate ICMP values");
static unsigned long calls;
static void check(NatContext *context,NatIpPacket *packet,NatSession table[4],unsigned direction) {
 unsigned mask=0;uint32_t protocol=packet->protocol;
 for(unsigned j=0;j<context->numSessions;j++) {
  NatSession *s=&table[j];unsigned outer=s->protocol==protocol;
  outer &= direction ? s->privateInterface==packet->interface && s->privateIpAddr==packet->srcIpAddr && s->remoteIpAddr==packet->destIpAddr : s->remoteIpAddr==packet->srcIpAddr && s->publicIpAddr==packet->destIpAddr;
  unsigned transport=0;
  if(protocol==6 || protocol==17)transport=direction ? s->privatePort==packet->srcPort && s->remotePort==packet->destPort : s->remotePort==packet->srcPort && s->publicPort==packet->destPort;
  if(protocol==1) {
   unsigned id=direction?s->privateIcmpQueryId:s->publicIcmpQueryId;uint16_t type=packet->icmpType;
   unsigned typeMask=direction ? (1U<<8)|(1U<<13)|(1U<<17) : (1U<<0)|(1U<<14)|(1U<<18);
   transport=id==packet->icmpQueryId && type<32 && ((typeMask>>type)&1U);
  }
  mask|=(outer && transport)<<j;
 }
 NatSession *wanted=mask?&table[__builtin_ctz(mask)]:NULL;NatContext saved;NatIpPacket savedPacket;NatSession savedTable[4];
 memcpy(&saved,context,sizeof saved);memcpy(&savedPacket,packet,sizeof savedPacket);memcpy(savedTable,table,sizeof savedTable);
 assert(natMatchSession(context,packet)==wanted);calls++;
 assert(memcmp(&saved,context,sizeof saved)==0);assert(memcmp(&savedPacket,packet,sizeof savedPacket)==0);assert(memcmp(savedTable,table,sizeof savedTable)==0);
}
static void setup(NatContext *c,NatIpPacket *p,NatSession t[4],NetInterface **ptr,unsigned seed,unsigned direction,uint32_t protocol,uint32_t src) {
 memset(c,seed%256,sizeof *c);memset(p,seed%256,sizeof *p);memset(t,seed%256,4*sizeof *t);
 c->publicInterface=ptr[seed%4];c->sessions=t;c->numSessions=4;p->interface=ptr[(seed+direction)%4];p->protocol=protocol;p->srcIpAddr=src;p->destIpAddr=src^UINT32_C(0xA5A5A5A5);p->srcPort=(uint16_t)seed;p->destPort=(uint16_t)(seed^0xA5A5U);p->icmpQueryId=(uint16_t)seed;p->icmpType=direction?8:0;
 for(unsigned j=0;j<4;j++) {
  t[j].protocol=protocol;t[j].privateInterface=p->interface;t[j].privateIpAddr=p->srcIpAddr;t[j].publicIpAddr=p->destIpAddr;t[j].remoteIpAddr=direction?p->destIpAddr:p->srcIpAddr;
  t[j].privatePort=p->srcPort;t[j].publicPort=p->destPort;t[j].remotePort=direction?p->destPort:p->srcPort;t[j].privateIcmpQueryId=p->icmpQueryId;t[j].publicIcmpQueryId=p->icmpQueryId;
 }
}
int main(void) {
 NatContext context;NatIpPacket packet;NatSession table[4];NetInterface interfaces[2],savedInterfaces[2];NetInterface *ptr[]={NULL,&interfaces[0],&interfaces[1],interfaces+2};
 memset(interfaces,0x5C,sizeof interfaces);memcpy(savedInterfaces,interfaces,sizeof interfaces);
 for(unsigned part=0;part<3;part++)for(uint32_t seed=0;seed<65536;seed++)for(unsigned direction=0;direction<2;direction++)for(unsigned proto=0;proto<2;proto++)for(unsigned shape=0;shape<4;shape++)for(unsigned ci=0;ci<3;ci++) {
  uint32_t src=part==0?seed:part==1?(seed<<16)|seed:UINT32_MAX-seed;setup(&context,&packet,table,ptr,seed,direction,proto?17:6,src);context.numSessions=ci==2?4:ci;
  for(unsigned j=0;j<4;j++) {
   unsigned pattern=(shape+j)%4;
   if(pattern==1) {if(direction)table[j].privatePort^=1;else table[j].remotePort^=1;}
   if(pattern==2) {if(direction)table[j].remotePort^=1;else table[j].publicPort^=1;}
   if(pattern==3) {
    switch(seed%4) {case 0:table[j].protocol^=1;break;case 1:if(direction)table[j].privateIpAddr^=1;else table[j].remoteIpAddr^=1;break;case 2:if(direction)table[j].remoteIpAddr^=1;else table[j].publicIpAddr^=1;break;default:if(direction)table[j].privateInterface=ptr[(seed+2)%4];break;}
   }
  }
  check(&context,&packet,table,direction);
 }
 for(uint32_t type=0;type<65536;type++)for(unsigned direction=0;direction<2;direction++)for(unsigned qi=0;qi<3;qi++)for(unsigned pattern=0;pattern<3;pattern++) {
  setup(&context,&packet,table,ptr,type,direction,1,type*65537U);packet.icmpType=(uint16_t)type;packet.icmpQueryId=qi==0?0:qi==1?65535:(uint16_t)type;
  for(unsigned j=0;j<4;j++){uint16_t id=packet.icmpQueryId;if(pattern==1 || (pattern==2 && j!=3))id^=1;table[j].privateIcmpQueryId=id;table[j].publicIcmpQueryId=id;}
  check(&context,&packet,table,direction);
 }
 for(unsigned part=0;part<3;part++)for(uint32_t seed=0;seed<65536;seed++)for(unsigned direction=0;direction<2;direction++) {
  uint32_t protocol=part==0?seed:part==1?(seed<<16)|seed:UINT32_MAX-seed;if(protocol==1 || protocol==6 || protocol==17)protocol=UINT32_MAX;
  setup(&context,&packet,table,ptr,seed,direction,protocol,protocol^0xA5A5A5A5U);check(&context,&packet,table,direction);
 }
 for(unsigned direction=0;direction<2;direction++) {
  setup(&context,&packet,table,ptr,0,direction,6,0);context.numSessions=UINT32_MAX;assert(natMatchSession(&context,&packet)==table);calls++;
  for(unsigned mode=0;mode<2;mode++){context.numSessions=0;context.sessions=mode?table+4:NULL;assert(natMatchSession(&context,&packet)==NULL);calls++;}
 }
 static const NatContext empty={.publicInterface=NULL,.numSessions=0};static const NatIpPacket incoming={.interface=NULL,.protocol=6,.srcIpAddr=0,.destIpAddr=0,.srcPort=0,.destPort=0};
 assert(natMatchSession((NatContext *)&empty,&incoming)==NULL);calls++;
 static const NatSession readonly={.protocol=6,.remoteIpAddr=0,.publicIpAddr=0,.remotePort=0,.publicPort=0};static const NatContext readContext={.publicInterface=NULL,.sessions=(NatSession *)&readonly,.numSessions=1};
 assert(natMatchSession((NatContext *)&readContext,&incoming)==&readonly);calls++;
 assert(memcmp(interfaces,savedInterfaces,sizeof interfaces)==0);assert(calls==11010056UL);printf("actual_calls=%lu; first-match bitmask oracle, ICMP type masks, unknown protocols and object frames passed\n",calls);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve(),b/'nat-session-match-contexts.json'};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m and int(m[1])==11010056;v.write_json(out/'result.json',{'actual_calls':int(m[1]),'inputs_unchanged':True,'scope':'TCP/UDP: three uint32 IP partitions, all uint16 query ports, both directions, counts 0/1/4 and four mismatch/duplicate patterns; ICMP: all uint16 types, both directions, three query-ID partitions and three match patterns; unknown protocols across three uint32 partitions including NONE. Bitmask lowest-index oracle, complete context/packet/table frames per sweep call. Huge-count prefix match, static-const context/session, empty NULL/one-past table controls and interface frames. ASan/UBSan.'});print(text)
