"""Check actual IPv4 prefix comparison against a byte-by-byte bit oracle."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();fn='ipv4CompPrefix';profile=run/'ipv4__ipv4_misc.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "ipv4/ipv4_misc.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
static unsigned oracle(const unsigned char *a,const unsigned char *b,size_t length) {
 if(length>32)return 0;
 for(unsigned k=0;k<length;k++){unsigned bit=128U>>(k%8);if((a[k/8]/bit)%2!=(b[k/8]/bit)%2)return 0;}
 return 1;
}
static void check(uint32_t x,uint32_t y,size_t length) {
 unsigned char a[4]={(unsigned char)(x>>24),(unsigned char)(x>>16),(unsigned char)(x>>8),(unsigned char)x};
 unsigned char b[4]={(unsigned char)(y>>24),(unsigned char)(y>>16),(unsigned char)(y>>8),(unsigned char)y};
 Ipv4Addr first,second;memcpy(&first,a,4);memcpy(&second,b,4);unsigned expected=oracle(a,b,length);assert(ipv4CompPrefix(first,second,length)==(expected?TRUE:FALSE));
}
int main(void) {
 unsigned calls=0;const size_t lengths[]={0,1,7,8,16,24,31,32,33,UINT32_MAX,SIZE_MAX-1,SIZE_MAX};const uint32_t differences[]={0,1,0x80000000U,0x00010000U};
 for(uint32_t low=0;low<65536;low++)for(unsigned mode=0;mode<4;mode++)for(unsigned k=0;k<12;k++) {
  uint32_t word=(low<<16)|low;check(word,word^differences[mode],lengths[k]);calls++;
 }
 for(unsigned length=0;length<=32;length++)for(unsigned bit=0;bit<32;bit++){check(0xA55A00FFU,0xA55A00FFU^(1U<<bit),length);calls++;}
 assert(calls==3146784);printf("actual_calls=%u; numeric bit-prefix oracle including huge lengths passed\n",calls);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve(),b/'ipv4-prefix-compare-contexts.json'};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['../Common/cpu_endian.c','-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m;v.write_json(out/'result.json',{'function':fn,'actual_calls':int(m[1]),'inputs_unchanged':True,'scope':'65536 word patterns, four XOR differences and twelve lengths including UINT32_MAX and SIZE_MAX; all 33 prefix lengths crossed with each of 32 differing bits. Actual swapInt32 and target bodies; numeric byte/bit oracle. ASan/UBSan.'});print(text)
