"""Exercise actual Ethernet/IPv4 IGMP classifiers and their conditional field reads."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'core__ethernet_misc.c';src=profile/'native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include "core/ethernet_misc.h"
#include "ipv4/ipv4_misc.h"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(ETH_SUPPORT==ENABLED && IPV4_SUPPORT==ENABLED && sizeof(EthHeader)==14 && sizeof(Ipv4Header)==20 && sizeof(size_t)==8,"Active IPv4 Ethernet and reviewed header layout");
_Static_assert(__BYTE_ORDER__==__ORDER_LITTLE_ENDIAN__,"Little-endian profile");
typedef union { EthHeader ethernet;Ipv4Header ip;uint8_t bytes[64]; } Alias;
static EthHeader eth,eth_before;static Ipv4Header packet,packet_before;static Alias overlap,overlap_before;
static unsigned long regular,helpers,unicast,wrong_type,shorts,readonly_calls,aliases,partial_wrapper,partial_helper;
static uint16_t host16(uint16_t raw){return (raw%256)*256+raw/256;}
static int oracle_ip(const Ipv4Header *ip){unsigned fragment=host16(ip->fragmentOffset);if(fragment%16384!=0)return 0;unsigned first=ip->destAddr%256;if(first<224 || first>239)return 0;return ip->protocol==2;}
static int oracle_eth(const EthHeader *header,const Ipv4Header *ip,size_t length){if(header->destAddr.b[0]%2==0)return 0;if(host16(header->type)!=2048)return 0;if(length<20)return 0;return oracle_ip(ip);}
static void check(unsigned sample,unsigned k){
 memset(&eth,sample&255,sizeof eth);memset(&packet,(sample/256)&255,sizeof packet);eth.destAddr.b[0]=1;eth.type=0x0008;packet.fragmentOffset=k==0?(uint16_t)sample:k==3?host16(0xc000):k==4?host16(0x2000):k==5?host16(1):0;packet.destAddr=k==2?(sample<<16)|sample:((uint32_t)sample<<8)|(224+(sample%16));packet.protocol=k==1?sample%256:2;memcpy(&eth_before,&eth,sizeof eth);memcpy(&packet_before,&packet,sizeof packet);size_t length=k%2?SIZE_MAX:20;
 assert(ipv4TrapIgmpPacket(&packet)==oracle_ip(&packet));helpers++;
 assert(ethTrapIgmpPacket(&eth,(uint8_t*)&packet,length)==oracle_eth(&eth,&packet,length));regular++;assert(!memcmp(&eth,&eth_before,sizeof eth));assert(!memcmp(&packet,&packet_before,sizeof packet));
}
static const EthHeader readonly_eth={.destAddr={{1}},.type=0x0008};
static const Ipv4Header readonly_ip={.fragmentOffset=0,.destAddr=0x010000e0,.protocol=2};
int main(void){
 for(unsigned sample=0;sample<65536;sample++){
  for(unsigned k=0;k<6;k++)check(sample,k);
  EthHeader unicast_header;unicast_header.destAddr.b[0]=(uint8_t)(sample*2);assert(ethTrapIgmpPacket(&unicast_header,NULL,SIZE_MAX)==FALSE);unicast++;
  EthHeader wrong;wrong.destAddr.b[0]=1;wrong.type=sample==0x0008?0:(uint16_t)sample;assert(ethTrapIgmpPacket(&wrong,NULL,SIZE_MAX)==FALSE);wrong_type++;
  EthHeader short_header;short_header.destAddr.b[0]=1;short_header.type=0x0008;assert(ethTrapIgmpPacket(&short_header,NULL,sample%20)==FALSE);shorts++;
  assert(ethTrapIgmpPacket((EthHeader*)&readonly_eth,(uint8_t*)&readonly_ip,SIZE_MAX)==TRUE);readonly_calls++;
  memset(&overlap,sample&255,sizeof overlap);overlap.ethernet.destAddr.b[0]=1;overlap.ethernet.type=0x0008;overlap.ip.fragmentOffset=0;overlap.ip.destAddr=0x010000e0;overlap.ip.protocol=sample%256;memcpy(&overlap_before,&overlap,sizeof overlap);assert(ethTrapIgmpPacket(&overlap.ethernet,overlap.bytes,20)==oracle_eth(&overlap.ethernet,&overlap.ip,20));assert(!memcmp(&overlap,&overlap_before,sizeof overlap));aliases++;
 }
 Ipv4Header fragment;fragment.fragmentOffset=0x0020;assert(ipv4TrapIgmpPacket(&fragment)==FALSE);partial_helper++;
 Ipv4Header not_multicast;not_multicast.fragmentOffset=0;not_multicast.destAddr=0x0100007f;assert(ipv4TrapIgmpPacket(&not_multicast)==FALSE);partial_helper++;
 Ipv4Header good;good.fragmentOffset=0x00c0;good.destAddr=0x010000e0;good.protocol=2;assert(ipv4TrapIgmpPacket(&good)==TRUE);partial_helper++;good.protocol=17;assert(ipv4TrapIgmpPacket(&good)==FALSE);partial_helper++;
 EthHeader first;first.destAddr.b[0]=0;assert(ethTrapIgmpPacket(&first,NULL,SIZE_MAX)==FALSE);partial_wrapper++;
 first.destAddr.b[0]=1;first.type=0x0008;assert(ethTrapIgmpPacket(&first,(uint8_t*)&fragment,20)==FALSE);partial_wrapper++;assert(ethTrapIgmpPacket(&first,(uint8_t*)&not_multicast,20)==FALSE);partial_wrapper++;good.protocol=2;assert(ethTrapIgmpPacket(&first,(uint8_t*)&good,20)==TRUE);partial_wrapper++;
 printf("regular=%lu; helpers=%lu; unicast=%lu; wrong_type=%lu; short=%lu; readonly=%lu; aliases=%lu; partial_wrapper=%lu; partial_helper=%lu; actual classifiers and endian helper, independent integer oracle, all 16-bit fragment fields and Ethernet types, protocol/address samples, partial fields, NULL payload guards, ignored DF/reserved flags and whole-object frames passed\n",regular,helpers,unicast,wrong_type,shorts,readonly_calls,aliases,partial_wrapper,partial_helper);
}
''');extra={src,control,pathlib.Path(__file__),run/'run-inputs.json',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['core/ethernet_misc.c','ipv4/ipv4_misc.c',str(r.parent/'Common/cpu_endian.c'),'-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');s=(w/'run.log').read_text();counts={key:int(value) for key,value in re.findall(r'(regular|helpers|unicast|wrong_type|short|readonly|aliases|partial_wrapper|partial_helper)=(\d+);',s)};assert len(counts)==9;counts.update(actual_source_bodies=True,omitted_definitions=[]);v.write_json(w/'result.json',counts);print(counts,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
