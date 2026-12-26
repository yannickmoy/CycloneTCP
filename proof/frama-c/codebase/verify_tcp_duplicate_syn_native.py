"""Original SYN duplicate checks: scoped IPv4/empty cases, port aliases, and separate IPv6 diagnostics."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'core__net.c';src=profile/'native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include "core/tcp_misc.h"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(sizeof(size_t)==8 && sizeof(TcpHeader)==20 && IPV4_SUPPORT==ENABLED && IPV6_SUPPORT==ENABLED,"Reviewed profile");
static Socket socket_state,socket_expected;static TcpSynQueueItem item,item_expected;static IpPseudoHeader pseudo,pseudo_expected;
struct __attribute__((packed)) Plus1 {uint8_t lead[1];TcpHeader header;};struct __attribute__((packed)) Plus3 {uint8_t lead[3];TcpHeader header;};
static struct {TcpHeader zero;struct Plus1 one;struct Plus3 three;uint8_t guard[4];} packets,expected_packets;
static unsigned long scoped_calls,ipv6_calls,alias_calls;
static void check(uint32_t bits,unsigned mode,unsigned align){
 memset(&socket_state,0x39,sizeof socket_state);memset(&item,0x75,sizeof item);memset(&pseudo,0x57,sizeof pseudo);memset(&packets,0x6a,sizeof packets);TcpHeader *h=align==0?&packets.zero:align==1?&packets.one.header:&packets.three.header;uint32_t x=bits*65537U;
 socket_state.synQueue=mode==0?NULL:&item;item.next=NULL;item.srcAddr.length=sizeof(Ipv4Addr);item.destAddr.length=sizeof(Ipv4Addr);pseudo.length=sizeof(Ipv4PseudoHeader);item.srcAddr.ipv4Addr=x;item.destAddr.ipv4Addr=~x;pseudo.ipv4Data.srcAddr=x;pseudo.ipv4Data.destAddr=~x;item.srcPort=(uint16_t)bits;h->srcPort=(uint16_t)bits;
 if(mode==1)item.srcAddr.length=((uint64_t)x<<32)|3U;if(mode==2)item.destAddr.length=((uint64_t)x<<32)|3U;if(mode==3)pseudo.length=SIZE_MAX;if(mode==4)pseudo.ipv4Data.srcAddr^=1U;if(mode==5)pseudo.ipv4Data.destAddr^=1U;if(mode==6)h->srcPort^=1U;
 if(mode>=8){item.srcAddr.length=16;item.destAddr.length=16;pseudo.length=sizeof(Ipv6PseudoHeader);for(unsigned k=0;k<16;k++){item.srcAddr.ipv6Addr.b[k]=(uint8_t)(bits+k*17U);item.destAddr.ipv6Addr.b[k]=(uint8_t)(bits*31U+k);pseudo.ipv6Data.srcAddr.b[k]=item.srcAddr.ipv6Addr.b[k];pseudo.ipv6Data.destAddr.b[k]=item.destAddr.ipv6Addr.b[k];}if(mode==9)pseudo.ipv6Data.srcAddr.b[bits%16]^=1;if(mode==10)pseudo.ipv6Data.destAddr.b[bits%16]^=1;if(mode==11)h->srcPort^=1;}
 memcpy(&socket_expected,&socket_state,sizeof socket_state);memcpy(&item_expected,&item,sizeof item);memcpy(&pseudo_expected,&pseudo,sizeof pseudo);memcpy(&expected_packets,&packets,sizeof packets);
 const IpPseudoHeader *p=mode<=2?NULL:&pseudo;const TcpHeader *header=mode<=5?NULL:h;bool_t result=tcpIsDuplicateSyn(&socket_state,p,header);assert(result==((mode==7 || mode==8)?TRUE:FALSE));assert(!memcmp(&socket_state,&socket_expected,sizeof socket_state) && !memcmp(&item,&item_expected,sizeof item) && !memcmp(&pseudo,&pseudo_expected,sizeof pseudo) && !memcmp(&packets,&expected_packets,sizeof packets));if(mode>=8)ipv6_calls++;else scoped_calls++;
}
typedef union {TcpSynQueueItem node;struct {uint8_t prefix[offsetof(TcpSynQueueItem,srcPort)];TcpHeader header;} overlay;} PortAlias;
_Static_assert(offsetof(PortAlias,overlay.header)==offsetof(TcpSynQueueItem,srcPort),"Same uint16 source-port object");
int main(void){
 for(uint32_t bits=0;bits<65536;bits++)for(unsigned mode=0;mode<8;mode++)for(unsigned align=0;align<3;align++)check(bits,mode,align);
 for(uint32_t bits=0;bits<65536;bits++)for(unsigned mode=8;mode<12;mode++)check(bits,mode,0);
 for(uint32_t port=0;port<65536;port++){PortAlias alias,copy;memset(&alias,0x37,sizeof alias);alias.node.next=NULL;alias.node.srcAddr.length=4;alias.node.destAddr.length=4;alias.node.srcAddr.ipv4Addr=port*65537U;alias.node.destAddr.ipv4Addr=~(port*65537U);alias.node.srcPort=(uint16_t)port;socket_state.synQueue=&alias.node;pseudo.length=sizeof(Ipv4PseudoHeader);pseudo.ipv4Data.srcAddr=alias.node.srcAddr.ipv4Addr;pseudo.ipv4Data.destAddr=alias.node.destAddr.ipv4Addr;memcpy(&copy,&alias,sizeof alias);assert(tcpIsDuplicateSyn(&socket_state,&pseudo,&alias.overlay.header)==TRUE);assert(!memcmp(&alias,&copy,sizeof alias));scoped_calls++;alias_calls++;}
 static const Socket empty={.synQueue=NULL};assert(tcpIsDuplicateSyn((Socket *)&empty,NULL,NULL)==FALSE);scoped_calls++;
 Socket partial;TcpSynQueueItem bad;partial.synQueue=&bad;bad.next=NULL;bad.srcAddr.length=0;assert(tcpIsDuplicateSyn(&partial,NULL,NULL)==FALSE);scoped_calls++;
 bad.srcAddr.length=16;bad.destAddr.length=16;IpPseudoHeader short_header;short_header.length=0;assert(tcpIsDuplicateSyn(&partial,&short_header,NULL)==FALSE);scoped_calls++;
 printf("scoped_calls=%lu; ipv6_diagnostic_calls=%lu; port_alias_calls=%lu; fullwidth IPv4/length patterns,all16bit ports,packed offsets0/1/3,partial/readonly/NULL inputs,complete frames passed\n",scoped_calls,ipv6_calls,alias_calls);
}
''');extra={src,control,pathlib.Path(__file__),run/'run-inputs.json',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['core/tcp_misc.c','-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');text=(w/'run.log').read_text();counts={key:int(value) for key,value in re.findall(r'(scoped_calls|ipv6_diagnostic_calls|port_alias_calls)=(\d+);',text)};assert len(counts)==3;v.write_json(w/'result.json',{**counts,'scope':'Original function and actual libc memcmp, no omitted/trapped functions. Empty/single-node IPv4 scope includes same-uint16 port aliases. IPv6 tests recorded separately and do not close its model proof.'});print(text,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
