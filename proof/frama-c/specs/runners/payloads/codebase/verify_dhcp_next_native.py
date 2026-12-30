"""Compare actual DHCP allocation search with a host-order candidate sequence oracle."""
import argparse,pathlib,json,sys,shlex
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'dhcp__dhcp_server_misc.c';src=profile/'native-command.txt';h=out/'control.c';h.write_text(r'''
#include "dhcp/dhcp_server_misc.c"
#include <assert.h>
#include <stdint.h>
#include <string.h>
#include <stdio.h>
_Static_assert(DHCP_SERVER_MAX_CLIENTS==16 && IPV4_ADDR_LIST_SIZE==1 && sizeof(Ipv4Addr)==4,"Reviewed table and scalar layout");
static Ipv4Addr network(uint32_t host) {
 unsigned char bytes[4]={(unsigned char)(host>>24),(unsigned char)(host>>16),(unsigned char)(host>>8),(unsigned char)host};Ipv4Addr result;memcpy(&result,bytes,4);return result;
}
static uint32_t candidate(uint32_t lo,uint32_t hi,uint32_t start,unsigned index) {
 if(!index)return start;
 if(start>hi) {if(lo>hi)return lo;return lo+(uint32_t)(((uint64_t)index-1)%((uint64_t)hi-lo+1));}
 uint64_t before_wrap=(uint64_t)hi-start+1;
 if(index<before_wrap)return start+index;
 if(lo>hi)return lo;
 return lo+(uint32_t)(((uint64_t)index-before_wrap)%((uint64_t)hi-lo+1));
}
int main(void) {
 const uint32_t ranges[][2]={{0,0},{1,3},{0,UINT32_MAX},{UINT32_MAX-2,UINT32_MAX},{3,1}};
 const uint32_t starts[]={0,1,2,3,4,0x01000000U,0xfffffffeU,UINT32_MAX};
 const Ipv4AddrState states[]={0,1,2,3,UINT32_MAX,0x80000000U};
 unsigned calls=0,accepted=0,exhausted=0;
 for(unsigned range=0;range<5;range++)for(unsigned st=0;st<8;st++)for(unsigned mode=0;mode<6;mode++)for(unsigned hs=0;hs<6;hs++)for(unsigned which=0;which<2;which++) {
  uint32_t lo=ranges[range][0],hi=ranges[range][1],start=starts[st],hosts[16]={0};
  DhcpServerContext context={0};NetInterface iface={0};context.interface=&iface;context.ipAddrRangeMin=network(lo);context.ipAddrRangeMax=network(hi);context.nextIpAddr=network(start);
  for(unsigned k=0;k<16;k++) {
   unsigned occupied=(mode==1 && k==0)||(mode==2 && k==0)||mode==3||(mode==4 && k<3)||(mode==5 && k%2==0);
   hosts[k]=mode==1 ? start : mode==2 ? lo : mode==3 ? lo+k : mode==4 ? k+1 : k;
   context.clientBinding[k].state=occupied ? mode==1 ? DHCP_SERVER_BINDING_STATE_RESERVED : mode==4 ? DHCP_SERVER_BINDING_STATE_DECLINED : mode==5 ? UINT32_MAX : DHCP_SERVER_BINDING_STATE_COMMITTED : DHCP_SERVER_BINDING_STATE_NONE;
   context.clientBinding[k].ipAddr=network(hosts[k]);
  }
  uint32_t host=which ? hi : lo;iface.ipv4Context.addrList[0].state=states[hs];iface.ipv4Context.addrList[0].addr=network(host);
  Ipv4Addr output=0xdeadbeefU,expected_output=output;error_t expected_error=ERROR_NO_ADDRESS;unsigned selected=17;
  for(unsigned j=0;j<17;j++) {
   uint32_t c=candidate(lo,hi,start,j);unsigned available=lo<=c && c<=hi && !(states[hs]!=IPV4_ADDR_STATE_INVALID && host==c);
   for(unsigned k=0;k<16;k++)if(context.clientBinding[k].state!=DHCP_SERVER_BINDING_STATE_NONE && hosts[k]==c)available=0;
   if(available){selected=j;expected_output=network(c);expected_error=NO_ERROR;break;}
  }
  DhcpServerContext expected_context;NetInterface expected_iface;memcpy(&expected_context,&context,sizeof(context));memcpy(&expected_iface,&iface,sizeof(iface));expected_context.nextIpAddr=network(candidate(lo,hi,start,selected));
  error_t actual=dhcpServerGetNextIpAddr(&context,&output);assert(actual==expected_error);assert(output==expected_output);assert(memcmp(&expected_context,&context,sizeof(context))==0);assert(memcmp(&expected_iface,&iface,sizeof(iface))==0);calls++;if(actual==NO_ERROR)accepted++;else exhausted++;
 }
 for(unsigned alias=0;alias<4;alias++) {
  DhcpServerContext context={0};NetInterface iface={0};context.interface=&iface;context.ipAddrRangeMin=network(1);context.ipAddrRangeMax=network(3);context.nextIpAddr=network(2);context.clientBinding[0].state=DHCP_SERVER_BINDING_STATE_COMMITTED;context.clientBinding[0].ipAddr=network(1);iface.ipv4Context.addrList[0].state=IPV4_ADDR_STATE_VALID;iface.ipv4Context.addrList[0].addr=network(3);
  Ipv4Addr *output=alias==0 ? &context.nextIpAddr : alias==1 ? &context.ipAddrRangeMin : alias==2 ? &context.clientBinding[0].ipAddr : &iface.ipv4Context.addrList[0].addr;
  DhcpServerContext expected_context;NetInterface expected_iface;memcpy(&expected_context,&context,sizeof(context));memcpy(&expected_iface,&iface,sizeof(iface));
  if(alias==1)expected_context.ipAddrRangeMin=network(2);if(alias==2)expected_context.clientBinding[0].ipAddr=network(2);if(alias==3)expected_iface.ipv4Context.addrList[0].addr=network(2);
  assert(dhcpServerGetNextIpAddr(&context,output)==NO_ERROR);assert(*output==network(2));assert(memcmp(&expected_context,&context,sizeof(context))==0);assert(memcmp(&expected_iface,&iface,sizeof(iface))==0);calls++;accepted++;
 }
 assert(calls==2884);printf("calls=%u accepted=%u exhausted=%u; bounded candidate sequence, eligibility, output aliases and exact effects passed\n",calls,accepted,exhausted);
}
''');a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(h);helper=r.parent/'Common/cpu_endian.c';a+=[str(helper),'-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')];extra={src,h,helper,profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before);v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run');after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'result.json',{'inputs_unchanged':before==after,'cases':2884,'scope':'Five ranges including inverted/full-width/singleton, eight initial candidates, six occupancy patterns, six host states, two host addresses, plus four output aliases. Direct host-order formula enumerates the bounded candidate sequence; byte-array conversion avoids using the actual swap helper in the oracle. Native finite corroboration only.'});assert before==after;print((out/'run.log').read_text())
