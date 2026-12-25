"""Check every byte pair at every IPv6 position with a numeric bit oracle."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'ipv6__ipv6_misc.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "ipv6/ipv6_misc.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(sizeof(Ipv6Addr)==16,"Reviewed IPv6 layout");
static unsigned reference(const Ipv6Addr *a,const Ipv6Addr *b) {
 unsigned result=0;
 for(unsigned k=0;k<16;k++)for(unsigned div=128;div;div/=2) {
  if((a->b[k]/div)%2!=(b->b[k]/div)%2)return result;
  result++;
 }
 return result;
}
int main(void) {
 Ipv6Addr a,b,old_a,old_b;unsigned long calls=0;
 for(unsigned pos=0;pos<16;pos++)for(unsigned pair=0;pair<65536;pair++) {
  for(unsigned k=0;k<16;k++) {a.b[k]=(pair+k*17)%256;b.b[k]=k<pos?a.b[k]:(uint8_t)(a.b[k]^85);}
  a.b[pos]=pair/256;b.b[pos]=pair%256;
  memcpy(&old_a,&a,sizeof a);memcpy(&old_b,&b,sizeof b);
  unsigned expected=reference(&a,&b);assert(ipv6GetCommonPrefixLength(&a,&b)==expected);calls++;
  assert(memcmp(&a,&old_a,sizeof a)==0 && memcmp(&b,&old_b,sizeof b)==0);
 }
 for(unsigned pattern=0;pattern<256;pattern++) {
  memset(&a,pattern,sizeof a);memcpy(&old_a,&a,sizeof a);
  assert(ipv6GetCommonPrefixLength(&a,&a)==128);calls++;assert(memcmp(&a,&old_a,sizeof a)==0);
 }
 assert(calls==1048832UL);printf("actual_calls=%lu; every byte pair/position, self-alias, numeric bit oracle and complete input frames passed\n",calls);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m and int(m[1])==1048832;v.write_json(out/'result.json',{'actual_calls':int(m[1]),'inputs_unchanged':True,'scope':'Every one of 65536 byte pairs at each of sixteen positions, initialized matching prefix and varied suffix, 256 full-object self-alias patterns. Numeric division bit oracle, complete input frames. ASan/UBSan.'});print(text)
