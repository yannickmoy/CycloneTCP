"""Exercise actual local-host classifier with loopback and table oracles."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();fn='ipv4IsLocalHostAddr';profile=run/'ipv4__ipv4_misc.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "ipv4/ipv4_misc.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(IPV4_ADDR_LIST_SIZE==1 && sizeof(uint_t)==4,"Reviewed default one-slot uint32 profile");
int main(void) {
 NetContext context,before;NetInterface interfaces[3],saved[3];unsigned calls=0;
 for(unsigned pattern=0;pattern<256;pattern++)for(unsigned count=0;count<=3;count++)for(unsigned mask=0;mask<8;mask++)for(unsigned q=0;q<7;q++)for(unsigned state=0;state<3;state++) {
  memset(&context,pattern,sizeof context);memset(interfaces,pattern,sizeof interfaces);context.interfaces=interfaces;context.numInterfaces=count;
  uint32_t base=IPV4_ADDR(pattern,pattern,0,0);const Ipv4AddrState inactive[]={IPV4_ADDR_STATE_INVALID,IPV4_ADDR_STATE_TENTATIVE,UINT32_MAX};
  for(unsigned k=0;k<3;k++){interfaces[k].ipv4Context.addrList[0].state=(mask&(1U<<k))?IPV4_ADDR_STATE_VALID:inactive[state];interfaces[k].ipv4Context.addrList[0].addr=base|IPV4_ADDR(0,0,0,k%2);}
  uint32_t key=q<3?(base|IPV4_ADDR(0,0,0,q)):q==3?IPV4_ADDR(127,0,0,0):q==4?IPV4_ADDR(127,255,255,255):q==5?UINT32_MAX:0;
  unsigned char octets[4];memcpy(octets,&key,4);unsigned expected=octets[0]==127;
  for(unsigned k=count;k>0;k--)expected|=interfaces[k-1].ipv4Context.addrList[0].state==IPV4_ADDR_STATE_VALID && interfaces[k-1].ipv4Context.addrList[0].addr==key;
  memcpy(&before,&context,sizeof context);memcpy(saved,interfaces,sizeof interfaces);bool_t result=ipv4IsLocalHostAddr(&context,key);calls++;assert(result==(expected?TRUE:FALSE));assert(memcmp(&context,&before,sizeof context)==0);assert(memcmp(interfaces,saved,sizeof interfaces)==0);
 }
 for(unsigned low=0;low<65536;low++) {
  uint32_t key=IPV4_ADDR(127,low/256,low%256,low%256);assert(ipv4IsLocalHostAddr(NULL,key)==TRUE);calls++;assert(ipv4IsLocalHostAddr(&context+1,key)==TRUE);calls++;
 }
 memset(&context,0,sizeof context);context.interfaces=NULL;assert(ipv4IsLocalHostAddr(&context,0)==FALSE);calls++;
 context.interfaces=interfaces+3;assert(ipv4IsLocalHostAddr(&context,0)==FALSE);calls++;
 assert(calls==303106);printf("actual_calls=%u; numeric loopback and reverse membership oracles, full context/table frames passed\n",calls);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve(),b/'ipv4-local-host-contexts.json'};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m;v.write_json(out/'result.json',{'function':fn,'actual_calls':int(m[1]),'inputs_unchanged':True,'scope':'Default one-slot C body. Three-interface table counts 0..3, all occupancy masks, three inactive states, seven keys, 256 object patterns. Loopback with NULL/one-past context for 65536 keys. Empty NULL/one-past tables. Full frames; ASan/UBSan. Bounded native checks; formal target retains full uint32 count and keys.'});print(text)
