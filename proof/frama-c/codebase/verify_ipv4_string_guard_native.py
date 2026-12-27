"""Exhaust nondigit first bytes using a one-byte source and unused outputs."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();src=run/'ipv4__ipv4.c/native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include "ipv4/ipv4.h"
#include <assert.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static const Ipv4Addr readonly=0x12345678;
int main(void){
 unsigned cases=0;
 for(unsigned c=0;c<256;c++)if(c<48 || c>57){
  char *source=malloc(1);assert(source);*source=(char)c;
  assert(ipv4StringToAddr(source,NULL)==ERROR_INVALID_SYNTAX);assert((unsigned char)*source==c);cases++;
  assert(ipv4StringToAddr(source,(Ipv4Addr*)&readonly)==ERROR_INVALID_SYNTAX);assert(readonly==0x12345678 && (unsigned char)*source==c);cases++;
  Ipv4Addr untouched;assert(ipv4StringToAddr(source,&untouched)==ERROR_INVALID_SYNTAX);assert((unsigned char)*source==c);cases++;
  free(source);
 }
 assert(cases==738);printf("cases=%u; first_bytes=246; exact one-byte heap sources, NULL, readonly and unwritten output fixtures passed\n",cases);
}
''');extra={src,control,pathlib.Path(__file__),run/'run-inputs.json',run/'ipv4__ipv4.c/config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['ipv4/ipv4.c','-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');assert 'cases=738; first_bytes=246;' in (w/'run.log').read_text();v.write_json(w/'result.json',{'calls':738,'distinct_first_bytes':246,'original_source':True,'one_byte_source':True,'null_readonly_unwritten_outputs':True});print('738 guarded native calls passed',flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
