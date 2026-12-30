"""Check actual hex output, aliases and frame effects; exercise the signed-index boundary separately."""
import argparse,pathlib,json,sys,shlex,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'http__http_common.c';src=profile/'native-command.txt';h=out/'control.c';h.write_text(r'''
#include "http/http_common.c"
#include <assert.h>
#include <stdint.h>
#include <limits.h>
#include <string.h>
#include <stdio.h>
_Static_assert(sizeof(int_t)==4 && sizeof(size_t)==8 && INT32_MAX==INT_MAX,"Reviewed index and size profile");
int main(void) {
 unsigned calls=0,exact=0,overlap=0;
 const unsigned offsets[]={64,32,33,31};
 for(unsigned length=0;length<=16;length++)for(unsigned value=0;value<=255;value++)for(unsigned layout=0;layout<4;layout++) {
  uint8_t storage[128],before[128];char expected[33];memset(storage,0xcc,sizeof(storage));expected[0]=0;
  for(unsigned k=0;k<length;k++){storage[32+k]=(uint8_t)(value+37*k);assert(snprintf(expected+2*k,3,"%02x",(unsigned)storage[32+k])==2);}
  memcpy(before,storage,sizeof(storage));unsigned offset=offsets[layout];httpEncodeHexString(storage+32,length,(char_t *)storage+offset);
  assert(storage[offset+2*length]==0);
  for(unsigned k=0;k<2*length;k++){unsigned c=storage[offset+k];assert((c>='0' && c<='9')||(c>='a' && c<='f'));}
  if(layout<3){assert(memcmp(storage+offset,expected,2*length+1)==0);exact++;}else overlap++;
  for(unsigned k=0;k<sizeof(storage);k++)if(k<offset || k>offset+2*length)assert(storage[k]==before[k]);
  calls++;
 }
 char_t empty[1];uint8_t unused[1];httpEncodeHexString(NULL,0,empty);assert(empty[0]==0);calls++;
 httpEncodeHexString(unused+1,0,empty);assert(empty[0]==0);calls++;
 uint8_t shifted[9]={0};shifted[1]=0xab;shifted[2]=0xcd;shifted[3]=0xef;httpEncodeHexString(shifted+1,3,(char_t *)shifted);assert(strcmp((char *)shifted,"6bcdef")==0);assert(strcmp((char *)shifted,"abcdef")!=0);calls++;
 assert(calls==17411 && exact==13056 && overlap==4352);printf("calls=%u exact=%u general_overlap=%u; hex digits, termination and frame effects passed; left-overlap example=6bcdef\n",calls,exact,overlap);
}
''');scalar=out/'index-control.c';original=(r/'http/http_common.c').read_text();assert 'int_t i;' in original and 'for(i = inputLen - 1; i >= 0; i--)' in original and 'output[i * 2 + 1]' in original;scalar.write_text(r'''
#include "core/net.h"
#include <assert.h>
#include <limits.h>
#include <stdint.h>
#include <stdio.h>
_Static_assert(sizeof(int_t)==4 && sizeof(size_t)==8 && INT32_MAX==INT_MAX,"Same reviewed scalar types");
int main(int argc,char **argv) {
 volatile size_t zero=0;int_t empty_index=zero-1;assert(empty_index==-1);
 volatile size_t inputLen=(size_t)INT32_MAX/2+(argc>1 ? 2 : 1);
 int_t i=inputLen-1;
 volatile int_t lower_index=i*2+1;
 assert(lower_index==INT32_MAX);printf("empty_index=%d safe_length=%zu last_signed_index=%d\n",empty_index,(size_t)inputLen,(int)lower_index);return 0;
}
''');extra={src,h,scalar,profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
def compile_control(source,name):
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(source);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/name)];v.command_run(a,out,'compile-'+name)
compile_control(h,'control');v.command_run([str(out/'control')],out,'run');compile_control(scalar,'index-control');v.command_run([str(out/'index-control')],out,'safe-index');a=[str(out/'index-control'),'first-unsafe-length'];v.write_json(out/'unsafe-index-command.json',a);result=subprocess.run(a,cwd=r,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True);(out/'unsafe-index.log').write_text(result.stdout);assert result.returncode!=0 and 'signed integer overflow' in result.stdout and '1073741824 * 2' in result.stdout;after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'result.json',{'inputs_unchanged':before==after,'cases':17411,'exact_disjoint_inplace_right_shift_cases':13056,'general_left_overlap_cases':4352,'left_overlap_example':{'input':'abcdef','actual':'6bcdef'},'index_boundary':{'maximum_safe_length':1073741824,'first_unsafe_length':1073741825,'unsafe_projection_exit_code':result.returncode,'scope':'Same int_t/size_t initialization and signed i*2+1 expression, with no buffer access. The large-buffer encoder itself is not executed. This control identifies an out-of-contract signed-index limitation, not an accepted proof above the limit.'},'scope':'Lengths zero through sixteen, every starting byte value in a varying-byte pattern, four layouts, empty NULL/one-past inputs, and a concrete left-overlap result. snprintf supplies an independent exact-encoding oracle for disjoint/in-place/right-shift layouts. Partial left overlap is checked only for hex digits, termination and frame effects, plus one explicit observed value.'});assert before==after;print((out/'run.log').read_text());print((out/'safe-index.log').read_text());print('Expected signed-index overflow projection reproduced at length 1073741825.')
