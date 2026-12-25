"""Check actual NDP option validator against a byte-parser oracle."""
import argparse,pathlib,json,sys,shlex
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'ipv6__ndp_misc.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "ipv6/ndp_misc.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(sizeof(NdpOption)==2 && sizeof(size_t)==8,"Reviewed option header and size width");
static error_t oracle(const uint8_t *p,size_t n){uint64_t cursor=0;while(cursor+2<=n){uint64_t span=(uint64_t)p[cursor+1]*8;if(span==0)return ERROR_INVALID_OPTION;cursor+=span;}return NO_ERROR;}
int main(void){
 unsigned long calls=0;uint8_t storage[4144],saved[4144];
 for(uint32_t seed=0;seed<65536;seed++)for(unsigned alignment=0;alignment<3;alignment++)for(unsigned choice=0;choice<8;choice++){
  size_t offsets[]={0,1,7};uint8_t *p=storage+offsets[alignment];unsigned first=seed%256,second=seed/256;size_t lengths[]={0,1,2,7,first*8,first*8+1,first*8+2,(first+second)*8+2};size_t n=lengths[choice];
  memset(storage,(seed+17)%256,sizeof storage);p[1]=(uint8_t)first;if(first)p[first*8+1]=(uint8_t)second;memcpy(saved,storage,sizeof storage);
  error_t expected=oracle(p,n);assert(ndpCheckOptions(p,n)==expected);calls++;assert(memcmp(storage,saved,sizeof storage)==0);
 }
 assert(ndpCheckOptions(NULL,0)==NO_ERROR);calls++;assert(ndpCheckOptions(NULL,1)==NO_ERROR);calls++;
 assert(ndpCheckOptions(storage+4144,0)==NO_ERROR);calls++;assert(ndpCheckOptions(storage+4144,1)==NO_ERROR);calls++;
 static const uint8_t zero[2]={0,0},overshoot[2]={255,255};
 assert(ndpCheckOptions(zero,2)==ERROR_INVALID_OPTION);calls++;assert(ndpCheckOptions(overshoot,2)==NO_ERROR);calls++;
 uint8_t sparse[24];sparse[1]=1;sparse[9]=1;sparse[17]=1;assert(ndpCheckOptions(sparse,24)==NO_ERROR);calls++;
 sparse[17]=0;assert(ndpCheckOptions(sparse,24)==ERROR_INVALID_OPTION);calls++;
 assert(calls==1572872UL);printf("actual_calls=%lu; wide-offset byte parser oracle, all length-octet pairs, truncated options, byte frames and sparse initialization passed\n",calls);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:
 v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after
v.write_json(out/'result.json',{'inputs_unchanged':True,'actual_calls':1572872,'scope':'Actual ndpCheckOptions body; uint64 byte-parser oracle, all length-octet pairs with eight input length patterns and three alignments, complete input byte frame, NULL/one-past no-access cases, read-only and sparsely initialized input. Truncated nonzero options are accepted by the current implementation.'});print((out/'run.log').read_text())
