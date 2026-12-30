"""Check actual network prefix length using an independent byte-by-byte oracle."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();fn='ipv4GetPrefixLength';profile=run/'ipv4__ipv4_misc.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "ipv4/ipv4_misc.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
static unsigned oracle(const unsigned char *bytes) {
 unsigned n=0;
 for(unsigned k=0;k<4;k++)for(unsigned bit=128;bit;bit/=2){if((bytes[k]/bit)%2==0)return n;n++;}
 return n;
}
static void check(uint32_t word) {
 unsigned char bytes[4]={(unsigned char)(word>>24),(unsigned char)(word>>16),(unsigned char)(word>>8),(unsigned char)word};
 Ipv4Addr mask;memcpy(&mask,bytes,4);unsigned expected=oracle(bytes);assert(ipv4GetPrefixLength(mask)==expected);
}
int main(void) {
 unsigned calls=0;
 for(unsigned part=0;part<3;part++)for(uint32_t low=0;low<65536;low++){check(part==0?low:part==1?low<<16:UINT32_MAX-low);calls++;}
 for(unsigned k=0;k<=32;k++){check(k==0?0:UINT32_MAX<<(32-k));calls++;}
 for(unsigned k=0;k<32;k++)for(unsigned pattern=0;pattern<256;pattern++) {
  uint32_t prefix=k?UINT32_MAX<<(32-k):0,tail=k==31?0:(1U<<(31-k))-1;
  check(prefix|((pattern*0x01010101U)&tail));calls++;
 }
 assert(calls==204833);printf("actual_calls=%u; numeric byte oracle and noncontiguous-mask controls passed\n",calls);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve(),b/'ipv4-prefix-length-contexts.json'};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['../Common/cpu_endian.c','-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m;v.write_json(out/'result.json',{'function':fn,'actual_calls':int(m[1]),'inputs_unchanged':True,'scope':'Three uint32 word partitions, all 33 contiguous prefixes and 256 trailing patterns at every first-zero position. Uses actual swapInt32 and target bodies; byte-by-byte numeric oracle. ASan/UBSan.'});print(text)
