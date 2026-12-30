"""Exhaustively compare all uint16 options with a reverse-built first-entry map."""
import argparse,pathlib,json,sys,shlex
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'coap__coap_option.c';src=profile/'native-command.txt';h=out/'control.c';h.write_text(r'''
#include "coap/coap_option.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
static const CoapOptionParameters *expected[UINT16_MAX+1U];
int main(void) {
 for(size_t k=arraysize(coapOptionList);k>0;k--) expected[coapOptionList[k-1].number]=&coapOptionList[k-1];
 unsigned hits=0,misses=0;
 for(uint32_t number=0;number<=UINT16_MAX;number++) {
  const CoapOptionParameters *actual=coapGetOptionParameters((uint16_t)number);
  assert(actual==expected[number]);
  if(actual){assert(actual->number==number);hits++;}else misses++;
 }
 assert(hits==19 && misses==65517);
 printf("all=65536 hits=%u misses=%u\n",hits,misses);
}
''');a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(h);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')];extra={src,h,profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before);v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run');after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'result.json',{'inputs_unchanged':before==after,'cases':65536,'hits':19,'misses':65517,'scope':'Exhaustive uint16 input comparison against a map built backward from the actual immutable table, preserving first-match semantics. Actual function body included unchanged; no generated replacement implementation.'});assert before==after;print((out/'run.log').read_text())
