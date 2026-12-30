"""Compare unchanged DHCP IP binding lookup with a reverse-order first-match oracle."""
import argparse,pathlib,json,sys,shlex
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'dhcp__dhcp_server_misc.c';src=profile/'native-command.txt';h=out/'control.c';h.write_text(r'''
#include "dhcp/dhcp_server_misc.c"
#include <assert.h>
#include <stdint.h>
#include <string.h>
#include <stdio.h>
_Static_assert(DHCP_SERVER_MAX_CLIENTS==16 && sizeof(Ipv4Addr)==4 && (Ipv4Addr)-1>0 && sizeof(DhcpServerBindingState)==4 && (DhcpServerBindingState)-1>0,"Reviewed table and scalar layout");
int main(void) {
 const Ipv4Addr addresses[]={0,1,UINT32_MAX,UINT32_C(0x80000000),UINT32_C(0x7f000001),UINT32_C(0xc0a80101)};
 const DhcpServerBindingState states[]={0,1,2,3,UINT32_MAX,UINT32_C(0x80000000)};
 unsigned calls=0,hits=0,misses=0;
 for(unsigned a=0;a<6;a++)for(unsigned s=0;s<6;s++)for(unsigned slot=0;slot<16;slot++)for(unsigned duplicate=0;duplicate<2;duplicate++) {
  DhcpServerContext context={0};
  for(unsigned k=0;k<16;k++){context.clientBinding[k].state=DHCP_SERVER_BINDING_STATE_NONE;context.clientBinding[k].ipAddr=addresses[a]^1U;}
  context.clientBinding[slot].state=states[s];context.clientBinding[slot].ipAddr=addresses[a];
  if(duplicate){context.clientBinding[15].state=DHCP_SERVER_BINDING_STATE_RESERVED;context.clientBinding[15].ipAddr=addresses[a];}
  unsigned char before[sizeof(context)];memcpy(before,&context,sizeof(context));
  for(unsigned mismatch=0;mismatch<2;mismatch++) {
   Ipv4Addr query=addresses[a]^(mismatch ? 1U : 0U);
   DhcpServerBinding *expected=NULL;
   for(unsigned k=16;k>0;k--)if(context.clientBinding[k-1].state!=DHCP_SERVER_BINDING_STATE_NONE && context.clientBinding[k-1].ipAddr==query)expected=&context.clientBinding[k-1];
   DhcpServerBinding *actual=dhcpServerFindBindingByIpAddr(&context,query);assert(actual==expected);assert(memcmp(before,&context,sizeof(context))==0);
   calls++;if(actual)hits++;else misses++;
  }
 }
 assert(calls==2304);printf("calls=%u hits=%u misses=%u; exact first match and whole-context preservation passed\n",calls,hits,misses);
}
''');a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(h);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')];extra={src,h,profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before);v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run');after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'result.json',{'inputs_unchanged':before==after,'cases':2304,'scope':'Six address patterns, six states including unnamed full-width values, every table slot, duplicate and mismatch branches. Native bounded corroboration, not exhaustive state/address coverage. Actual function body included unchanged.'});assert before==after;print((out/'run.log').read_text())
