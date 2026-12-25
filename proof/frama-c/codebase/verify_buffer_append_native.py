"""Exercise actual append semantics, length truncation and complete object frames."""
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
_Static_assert(sizeof(size_t)==8 && sizeof(uint_t)==4 && sizeof(((ChunkDesc *)0)->length)==2,"Reviewed descriptor widths");
static unsigned long calls;
static void check(NetBuffer *b, NetBuffer *expected,size_t bytes,uint_t count,uint_t capacity,const void *source,size_t length,unsigned pattern) {
 memset(b,pattern,bytes);b->chunkCount=count;b->maxChunkCount=capacity;
 memcpy(expected,b,bytes);
 error_t want=ERROR_FAILURE;
 if(count<capacity) {
  assert(count<8);want=NO_ERROR;
  expected->chunk[count].address=(void *)source;
  expected->chunk[count].length=(uint16_t)length;
  expected->chunk[count].size=0;expected->chunkCount=count+1;
 }
 assert(netBufferAppend(b,source,length)==want);calls++;
 assert(memcmp(b,expected,bytes)==0);
}
int main(void) {
 size_t bytes=sizeof(NetBuffer)+8*sizeof(ChunkDesc);
 NetBuffer *b=malloc(bytes),*expected=malloc(bytes);assert(b&&expected);
 char opaque;const void *sources[]={NULL,&opaque+1,b,&b->chunk[0]};
 const size_t high[]={0,65536,UINT64_C(0x100000000),SIZE_MAX-65535};
 for(unsigned lo=0;lo<=65535;lo++)
  for(unsigned hi=0;hi<4;hi++)
   check(b,expected,bytes,lo%8,8,sources[lo%4],high[hi]+lo,lo%256);
 const size_t lengths[]={0,1,65535,65536,65537,UINT32_MAX,(size_t)UINT32_MAX+1,SIZE_MAX};
 const uint_t counts[]={0,1,8,UINT32_MAX-1,UINT32_MAX};
 const uint_t capacities[]={0,1,8,UINT32_MAX};
 for(unsigned c=0;c<5;c++)for(unsigned m=0;m<4;m++) {
  if(counts[c]<capacities[m]&&counts[c]>=8)continue;
  for(unsigned n=0;n<8;n++)for(unsigned s=0;s<4;s++)for(unsigned pattern=0;pattern<16;pattern++)
   check(b,expected,bytes,counts[c],capacities[m],sources[s],lengths[n],pattern*17);
 }
 NetBuffer empty,empty_expected;
 for(unsigned c=0;c<5;c++) {
  check(&empty,&empty_expected,sizeof empty,counts[c],0,NULL,SIZE_MAX,c*51);
 }
 assert(calls==271365);
 printf("calls=%lu; full uint16 low bits at four size_t high parts; capacity errors, opaque sources and full metadata frames passed\n",calls);
 free(expected);free(b);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:
 v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after
v.write_json(out/'result.json',{'inputs_unchanged':True,'actual_calls':271365,'scope':'Actual body, genuine flexible-array allocations, full low 16-bit domain at four high-bit patterns, NULL/one-past/self metadata source, all object bytes compared; finite native validation.'});print((out/'run.log').read_text())
