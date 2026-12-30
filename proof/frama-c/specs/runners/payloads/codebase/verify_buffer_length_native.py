"""Check actual buffer-length sums and complete metadata frames."""
import argparse,pathlib,json,sys,shlex
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'core__net_mem.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''
#include "core/net_mem.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
_Static_assert(sizeof(size_t)==8 && sizeof(uint_t)==4 && (uint_t)-1>0,"Reviewed exact sum profile");
int main(void) {
 size_t object_size=sizeof(NetBuffer)+8*sizeof(ChunkDesc);
 NetBuffer *buffer=malloc(object_size);assert(buffer);uint8_t *old=malloc(object_size);assert(old);
 unsigned calls=0;const uint16_t values[]={0,1,65535};
 for(unsigned pattern=0;pattern<6561;pattern++) {
  memset(buffer,pattern%256,object_size);unsigned code=pattern;
  for(unsigned k=0;k<8;k++){buffer->chunk[k].length=values[code%3];code/=3;}
  uint64_t expected=0;
  for(unsigned n=0;n<=8;n++) {
   buffer->chunkCount=n;memcpy(old,buffer,object_size);
   assert(netBufferGetLength(buffer)==expected);calls++;assert(memcmp(old,buffer,object_size)==0);
   if(n<8)expected+=buffer->chunk[n].length;
  }
 }
 buffer->chunkCount=1;
 for(unsigned value=0;value<=65535;value++) {
  buffer->chunk[0].length=value;memcpy(old,buffer,object_size);
  assert(netBufferGetLength(buffer)==value);calls++;assert(memcmp(old,buffer,object_size)==0);
 }
 assert(calls==124585);printf("calls=%u; full one-chunk length domain, 6561 layouts at nine counts and complete metadata frames passed\n",calls);
 free(old);free(buffer);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')];v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run');after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'result.json',{'inputs_unchanged':before==after,'actual_calls':124585,'scope':'Finite actual-body checks with genuine flexible-array allocation; payload addresses/sizes and maxChunkCount are never used by the target.'});assert before==after;print((out/'run.log').read_text())
