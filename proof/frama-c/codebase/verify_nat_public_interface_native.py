"""Check actual NAT public-interface updates and session resets with ASan/UBSan."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'nat__nat.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "nat/nat.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#if !defined(USE_NO_RTOS)
#error Requires pinned no-RTOS locks
#endif
_Static_assert(sizeof(uint_t)==4 && (uint_t)-1>0 && sizeof(Ipv4Protocol)==4 && (Ipv4Protocol)-1>0,"Reviewed uint32 counts and protocols");
int main(void) {
 static NetContext net;static NetInterface iface;NetContext net_before;NetInterface iface_before;NatContext context,expected;NatSession sessions[1024],expected_sessions[1024];
 const uint_t counts[]={0,1,2,4,7,32,255,256,1024};unsigned long calls=0;
 memset(&net,0xA5,sizeof net);memcpy(&net_before,&net,sizeof net);memset(&iface,0x59,sizeof iface);memcpy(&iface_before,&iface,sizeof iface);
 for(unsigned pattern=0;pattern<256;pattern++) {
  NetInterface *value=pattern&1?&iface:&iface+1;
  memset(&context,pattern,sizeof context);memcpy(&expected,&context,sizeof context);
  assert(natSetPublicInterface(NULL,value)==ERROR_INVALID_PARAMETER);calls++;
  assert(natSetPublicInterface(&context+1,NULL)==ERROR_INVALID_PARAMETER);calls++;
  assert(natSetPublicInterface(&context,NULL)==ERROR_INVALID_PARAMETER);calls++;assert(memcmp(&context,&expected,sizeof context)==0);
  for(unsigned mode=0;mode<2;mode++)for(unsigned k=0;k<sizeof counts/sizeof counts[0];k++) {
   uint_t count=counts[k];value=mode?&iface:&iface+1;
   memset(&context,pattern,sizeof context);memset(sessions,(pattern+97)%256,sizeof sessions);context.netContext=&net;context.numSessions=count;context.sessions=sessions;
   memcpy(&expected,&context,sizeof context);memcpy(expected_sessions,sessions,sizeof sessions);expected.publicInterface=value;
   for(uint_t j=0;j<count;j++)expected_sessions[j].protocol=IPV4_PROTOCOL_NONE;
   assert(natSetPublicInterface(&context,value)==NO_ERROR);calls++;
   assert(memcmp(&context,&expected,sizeof context)==0);assert(memcmp(sessions,expected_sessions,sizeof sessions)==0);
  }
  assert(memcmp(&net,&net_before,sizeof net)==0);assert(memcmp(&iface,&iface_before,sizeof iface)==0);
 }
 for(unsigned pointer_mode=0;pointer_mode<2;pointer_mode++)for(unsigned value_mode=0;value_mode<2;value_mode++) {
  NetInterface *value=value_mode?&iface:&iface+1;memset(&context,0x71,sizeof context);context.netContext=&net;context.numSessions=0;context.sessions=pointer_mode?sessions+1024:NULL;
  memcpy(&expected,&context,sizeof context);expected.publicInterface=value;assert(natSetPublicInterface(&context,value)==NO_ERROR);calls++;assert(memcmp(&context,&expected,sizeof context)==0);
 }
 static const NatContext readonly={0};
 assert(natSetPublicInterface((NatContext *)&readonly,NULL)==ERROR_INVALID_PARAMETER);calls++;
 assert(natSetPublicInterface((NatContext *)(&readonly+1),NULL)==ERROR_INVALID_PARAMETER);calls++;
 assert(memcmp(&net,&net_before,sizeof net)==0);assert(memcmp(&iface,&iface_before,sizeof iface)==0);assert(calls==5382UL);
 printf("actual_calls=%lu; exact interface, protocol resets, error guards and complete frames passed\n",calls);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['core/net.c',str(r.parent/'Common/os_port_none.c'),'-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m and int(m[1])==5382;v.write_json(out/'result.json',{'actual_calls':int(m[1]),'inputs_unchanged':True,'scope':'Nine counts 0,1,2,4,7,32,255,256,1024; 256 context/session patterns; live/one-past stored public-interface values; NULL guards with unused live/one-past/const contexts; zero-count NULL/one-past session pointers. Exact pointer/protocol values, complete context/session frames per call, net/interface frames after each pattern group. Actual no-RTOS locks; ASan/UBSan.'});print(text)
