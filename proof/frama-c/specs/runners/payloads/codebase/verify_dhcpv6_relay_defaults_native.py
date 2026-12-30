"""Check actual DHCPv6 relay defaults and complete permitted write frames with ASan/UBSan."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'dhcpv6__dhcpv6_relay.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''
#include "dhcpv6/dhcpv6_relay.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(IPV6_SUPPORT==ENABLED && DHCPV6_RELAY_SUPPORT==ENABLED && DHCPV6_RELAY_MAX_CLIENT_INTERFACES==8 && sizeof(size_t)==8,"Reviewed active relay profile");
static unsigned calls;
static void values(const Dhcpv6RelaySettings *s) {
 const uint8_t expected[16]={0xff,5,0,0,0,0,0,0,0,0,0,0,0,1,0,3};
 assert(s->task.stackSize==DHCPV6_RELAY_STACK_SIZE && s->task.priority==DHCPV6_RELAY_PRIORITY);
 assert(s->serverInterface==NULL && s->numClientInterfaces==0);
 for(unsigned k=0;k<8;k++)assert(s->clientInterfaces[k]==NULL);
 assert(memcmp(&s->serverIpAddr,expected,16)==0);
}
static void check(unsigned pattern,unsigned choice,unsigned scalar) {
 struct Box {uint64_t left;Dhcpv6RelaySettings settings;uint64_t right;} box,old;
 NetInterface interface,saved_interface;memset(&interface,pattern%256,sizeof interface);memcpy(&saved_interface,&interface,sizeof interface);
 memset(&box,pattern%256,sizeof box);Dhcpv6RelaySettings *s=&box.settings;
 NetInterface *options[3]={NULL,&interface,&interface+1};s->serverInterface=options[choice%3];choice/=3;
 for(unsigned k=0;k<8;k++){s->clientInterfaces[k]=options[choice%3];choice/=3;}
 const size_t sizes[4]={0,SIZE_MAX,UINT64_C(1)<<63,pattern};const uint_t ints[4]={0,UINT32_MAX,UINT32_C(1)<<31,pattern};
 s->task.stackSize=sizes[scalar];s->task.priority=ints[scalar];s->numClientInterfaces=ints[scalar];memcpy(&old,&box,sizeof box);
 unsigned char mask[sizeof box];memset(mask,0,sizeof mask);
 #define ALLOW(field) memset(mask+((unsigned char *)&s->field-(unsigned char *)&box),1,sizeof s->field)
 ALLOW(task);ALLOW(serverInterface);ALLOW(numClientInterfaces);ALLOW(clientInterfaces);ALLOW(serverIpAddr);
 #undef ALLOW
 for(unsigned pass=0;pass<2;pass++){
  dhcpv6RelayGetDefaultSettings(s);calls++;values(s);
  for(size_t k=0;k<sizeof box;k++)if(!mask[k])assert(((unsigned char *)&box)[k]==((unsigned char *)&old)[k]);
  assert(memcmp(&interface,&saved_interface,sizeof interface)==0);
 }
}
int main(void) {
 for(unsigned choice=0;choice<19683;choice++)for(unsigned scalar=0;scalar<4;scalar++)check(choice,choice,scalar);
 for(unsigned pattern=0;pattern<256;pattern++)check(pattern,pattern,pattern%4);
 Dhcpv6RelaySettings unwritten;dhcpv6RelayGetDefaultSettings(&unwritten);calls++;values(&unwritten);
 assert(calls==157977);printf("actual_calls=%u; all 3^9 interface-pointer choices, full-width scalar seams, repeated resets, unwritten settings and complete allowed frames passed\n",calls);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['../Common/os_port_none.c','dhcpv6/dhcpv6_common.c','-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m;v.write_json(out/'result.json',{'inputs_unchanged':True,'actual_calls':int(m[1]),'scope':'All 3^9 NULL/live/one-past server/client-interface combinations times four full-width scalar seams, two consecutive resets; additional 256 object patterns and initially unwritten settings. Explicit network-order ff05::1:3 byte oracle and exact defaults. Every byte outside assigned fields, including surrounding markers and interface pointee, preserved; padding inside aggregate task/address writes excluded from value oracle as permitted by the frame. Actual constant units linked; ASan/UBSan.'});print(text)
