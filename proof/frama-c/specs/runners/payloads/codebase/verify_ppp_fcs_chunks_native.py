"""Compare actual chunked PPP checksum with a flattened bitwise oracle."""
import argparse,pathlib,json,sys,shlex
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'ppp__ppp.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''
#include "ppp/ppp.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static unsigned calls;
static uint16_t bitwise(const uint8_t *data,size_t length) {
 uint32_t fcs=65535;
 for(size_t i=0;i<length;i++)for(unsigned bit=0;bit<8;bit++) {
  unsigned low=(fcs ^ (data[i] >> bit)) & 1U;
  fcs=(fcs>>1) ^ (low ? 0x8408U : 0U);
 }
 return (uint16_t)(fcs ^ 65535U);
}
int main(void) {
 size_t object_size=sizeof(NetBuffer)+3*sizeof(ChunkDesc);
 NetBuffer *buffer=malloc(object_size);assert(buffer);
 uint8_t *old=malloc(object_size);assert(old);
 uint8_t bytes[9],copy[9],flat[9];
 const size_t limits[]={0,1,2,3,4,5,6,7,8,9,10,11,12,SIZE_MAX};
 for(unsigned pattern=0;pattern<256;pattern++) {
  for(unsigned k=0;k<9;k++)bytes[k]=(uint8_t)(pattern+31*k);
  memcpy(copy,bytes,9);
  for(unsigned l0=0;l0<=3;l0++)for(unsigned l1=0;l1<=3;l1++)for(unsigned l2=0;l2<=3;l2++) {
   memset(buffer,pattern,object_size);buffer->chunkCount=3;
   const unsigned lens[]={l0,l1,l2};unsigned total=0;
   for(unsigned k=0;k<3;k++) {
    buffer->chunk[k].address=lens[k] ? bytes+3*k : NULL;buffer->chunk[k].length=lens[k];
    for(unsigned j=0;j<lens[k];j++)flat[total++]=bytes[3*k+j];
   }
   memcpy(old,buffer,object_size);
   for(unsigned a=0;a<14;a++)for(unsigned b=0;b<14;b++) {
    size_t off=limits[a],length=limits[b],n=off<total ? total-off : 0;
    if(n>length)n=length;
    uint16_t expected=bitwise(n ? flat+off : NULL,n);
    assert(pppCalcFcsEx(buffer,off,length)==expected);calls++;
    assert(memcmp(old,buffer,object_size)==0 && memcmp(copy,bytes,9)==0);
   }
  }
 }
 buffer->chunkCount=UINT32_MAX;assert(pppCalcFcsEx(buffer,SIZE_MAX,0)==0);calls++;
 buffer->chunkCount=0;assert(pppCalcFcsEx(buffer,SIZE_MAX,SIZE_MAX)==0);calls++;
 uint8_t vector[]={49,50,51,52,53,54,55,56,57};buffer->chunkCount=3;
 for(unsigned k=0;k<3;k++){buffer->chunk[k].address=vector+3*k;buffer->chunk[k].length=3;}
 assert(pppCalcFcsEx(buffer,0,9)==0x906e);calls++;
 assert(calls==3211267);printf("calls=%u; chunk layouts, empty segments, offset/length boundaries, complete frames and flattened oracle passed\n",calls);
 free(old);free(buffer);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')];v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run');after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'result.json',{'inputs_unchanged':before==after,'actual_calls':3211267,'scope':'Finite actual-body tests against flattened bitwise oracle; genuine flexible-array allocation and complete metadata/payload frame checks. Universal checksum-value equivalence is not a claimed formal postcondition.'});assert before==after;print((out/'run.log').read_text())
