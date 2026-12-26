"""Native DHCPv6 identifier comparison with actual byte swapping, packed headers, full frames and allocated overlap."""
import argparse,pathlib,json,sys,shlex
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--proof-run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();proof=args.proof_run.resolve();w=args.out.resolve();w.mkdir();profile=run/'core__net.c';src=profile/'native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include "dhcpv6/dhcpv6_client_misc.h"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stddef.h>
_Static_assert(sizeof(Dhcpv6Option)==4 && _Alignof(Dhcpv6Option)==1 && sizeof(size_t)==8 && DHCPV6_MAX_DUID_SIZE==130,"Reviewed packed profile");
static unsigned long calls;
static Dhcpv6ClientContext ctx,expected_context;
static uint16_t wire(unsigned n){return (uint16_t)((n%256)*256+n/256);}
int main(void){
 const unsigned slots[]={0,1,3};
 for(uint32_t raw=0;raw<=UINT16_MAX;raw++)for(unsigned k=0;k<3;k++){
  size_t size=slots[k]+sizeof(Dhcpv6Option);unsigned char *allocation=malloc(size),*expected=malloc(size);assert(allocation && expected);memset(allocation,raw,size);Dhcpv6Option *option=(void *)(allocation+slots[k]);option->length=(uint16_t)raw;ctx.serverIdLen=SIZE_MAX;memcpy(expected,allocation,size);memcpy(&expected_context,&ctx,sizeof ctx);
  assert(dhcpv6ClientCheckServerId(&ctx,option)==FALSE);calls++;assert(!memcmp(allocation,expected,size) && !memcmp(&ctx,&expected_context,sizeof ctx));free(expected);free(allocation);
 }
 for(unsigned n=0;n<=DHCPV6_MAX_DUID_SIZE;n++)for(unsigned seed=0;seed<256;seed++)for(unsigned changed=0;changed<2;changed++)for(unsigned k=0;k<3;k++){
  size_t size=slots[k]+sizeof(Dhcpv6Option)+n+3;unsigned char *allocation=malloc(size),*expected=malloc(size);assert(allocation && expected);memset(allocation,seed,size);memset(&ctx,seed+1,sizeof ctx);Dhcpv6Option *option=(void *)(allocation+slots[k]);option->length=wire(n);ctx.serverIdLen=n;
  for(unsigned j=0;j<n;j++){option->value[j]=(uint8_t)(seed+17*j);ctx.serverId[j]=option->value[j];}
  if(changed && n)ctx.serverId[seed%n]^=1;
  bool_t equal=TRUE;for(unsigned j=0;j<n;j++)if(ctx.serverId[j]!=option->value[j])equal=FALSE;
  memcpy(expected,allocation,size);memcpy(&expected_context,&ctx,sizeof ctx);bool_t actual=dhcpv6ClientCheckServerId(&ctx,option);calls++;
  assert(actual==equal && !memcmp(allocation,expected,size) && !memcmp(&ctx,&expected_context,sizeof ctx));free(expected);free(allocation);
 }
 /* The option prefix occupies otherwise unread allocated context storage; its value bytes coincide with serverId. */
 _Static_assert(offsetof(Dhcpv6ClientContext,serverId)>=sizeof(Dhcpv6Option),"Prefix room");
 for(unsigned n=0;n<=DHCPV6_MAX_DUID_SIZE;n++){
  void *allocation=malloc(sizeof(Dhcpv6ClientContext));unsigned char *expected=malloc(sizeof(Dhcpv6ClientContext));assert(allocation && expected);memset(allocation,n,sizeof(Dhcpv6ClientContext));Dhcpv6ClientContext *c=allocation;Dhcpv6Option *o=(void *)((unsigned char *)allocation+offsetof(Dhcpv6ClientContext,serverId)-sizeof(Dhcpv6Option));c->serverIdLen=n;o->length=wire(n);assert(o->value==c->serverId);memcpy(expected,allocation,sizeof *c);assert(dhcpv6ClientCheckServerId(c,o)==TRUE);calls++;assert(!memcmp(allocation,expected,sizeof *c));free(expected);free(allocation);
 }
 static const Dhcpv6ClientContext readonly_zero={.serverIdLen=0};static const Dhcpv6Option zero_option={.length=0};
 assert(dhcpv6ClientCheckServerId((Dhcpv6ClientContext *)&readonly_zero,(Dhcpv6Option *)&zero_option)==TRUE);calls++;
 /* GCC's static flexible-array initializer supplies three real trailing bytes. */
 static const Dhcpv6ClientContext readonly_three={.serverId={7,8,9},.serverIdLen=3};static const Dhcpv6Option three_option={.length=HTONS(3),.value={7,8,9}};
 assert(dhcpv6ClientCheckServerId((Dhcpv6ClientContext *)&readonly_three,(Dhcpv6Option *)&three_option)==TRUE);calls++;
 assert(calls==397957UL);printf("actual_calls=%lu; every16bitlength mismatch, lengths0..130, all initial byte values, offsets0/1/3, equality/difference, readonly inputs, allocated identifier overlap and full frames passed\n",calls);
}
''');extra={src,control,pathlib.Path(__file__),run/'run-inputs.json',profile/'config/net_config.h',proof/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=[x.replace(str(profile/'config'),str(proof/'config')) for x in shlex.split(src.read_text())];a.remove('-fsyntax-only');a[-1]=str(control);a+=['dhcpv6/dhcpv6_client_misc.c','../Common/cpu_endian.c','-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');assert 'actual_calls=397957;' in (w/'run.log').read_text();v.write_json(w/'result.json',{'actual_calls':397957,'scope':'Original comparator, actual swapInt16 and libc memcmp; every16-bit network field on a mismatch with SIZE_MAX, lengths0..130, byte patterns, offsets0/1/3, equal/different data, readonly zero/three-byte cases,131 allocated exact identifier aliases and whole-input frames. GCC static flexible-array initializer used only for the readonly three-byte native fixture.'});print((w/'run.log').read_text(),flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
