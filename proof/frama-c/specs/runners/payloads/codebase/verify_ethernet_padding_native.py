"""Exercise actual Ethernet padding and descriptor append with an independent frame oracle."""
import argparse,pathlib,json,sys,shlex,re,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'core__ethernet_misc.c';src=profile/'native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include "core/ethernet_misc.h"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <stddef.h>
#include <string.h>
_Static_assert(ETH_MIN_FRAME_SIZE-ETH_CRC_SIZE==60 && sizeof(size_t)==8 && sizeof(uint_t)==4,"Reviewed threshold and scalar layout");
typedef union { NetBuffer buffer;struct { uint_t chunkCount,maxChunkCount;ChunkDesc chunk[5]; } fields;size_t words[(8+5*sizeof(ChunkDesc))/8]; } Buffer;
_Static_assert(offsetof(Buffer,fields.chunk[0].address)==8,"Reviewed prior descriptor alias layout");
static Buffer object,expected;static uint8_t bytes[64],wanted[64];static unsigned long regular,full,sufficient,readonly_calls,aliases,partial;
static const size_t readonly_lengths[]={0,1,59,60,61,SIZE_MAX};
static const Buffer readonly_full={.fields={UINT32_MAX,UINT32_MAX,{{0}}}};
static void check(unsigned sample,unsigned k){
 memset(&object,0xa5,sizeof object);memset(bytes,sample&255,sizeof bytes);object.fields.chunkCount=k;object.fields.maxChunkCount=k%2?UINT32_MAX:k+1;for(unsigned i=0;i<k;i++){object.fields.chunk[i].address=bytes;object.fields.chunk[i].length=(sample+i)%65536;object.fields.chunk[i].size=65535;}
 size_t n=sample%60,old=n;memcpy(&expected,&object,sizeof object);memcpy(wanted,bytes,sizeof bytes);
 assert(ethPadFrame(&object.buffer,&n)==NO_ERROR);assert(n==60);const uint8_t *padding=object.fields.chunk[k].address;assert(padding);for(size_t i=0;i<60-old;i++)assert(padding[i]==0);
 expected.fields.chunkCount=k+1;expected.fields.chunk[k].address=object.fields.chunk[k].address;expected.fields.chunk[k].length=60-old;expected.fields.chunk[k].size=0;assert(!memcmp(&object,&expected,sizeof object));assert(!memcmp(bytes,wanted,sizeof bytes));regular++;
 // A second call must leave the entire object unchanged.
 memcpy(&expected,&object,sizeof object);assert(ethPadFrame(&object.buffer,&n)==NO_ERROR);assert(n==60 && !memcmp(&object,&expected,sizeof object));sufficient++;
}
int main(void){
 for(unsigned sample=0;sample<65536;sample++){
  for(unsigned k=0;k<4;k++)check(sample,k);
  for(unsigned k=0;k<2;k++){
   memset(&object,0xa5,sizeof object);object.fields.chunkCount=k?UINT32_MAX:0;object.fields.maxChunkCount=k?sample:0;size_t n=sample%60,old=n;memcpy(&expected,&object,sizeof object);assert(ethPadFrame(&object.buffer,&n)==ERROR_FAILURE);assert(n==old && !memcmp(&object,&expected,sizeof object));full++;
  }
  const size_t lengths[]={60,61,65535,SIZE_MAX};for(unsigned k=0;k<4;k++){size_t n=lengths[k];assert(ethPadFrame(NULL,&n)==NO_ERROR && n==lengths[k]);sufficient++;}
  for(unsigned k=0;k<6;k++){assert(ethPadFrame(k<3?(NetBuffer*)&readonly_full.buffer:NULL,(size_t*)&readonly_lengths[k])==(k<3?ERROR_FAILURE:NO_ERROR));readonly_calls++;}
  memset(&object,0xa5,sizeof object);object.fields.chunkCount=1;object.fields.maxChunkCount=2;object.words[1]=sample%60;size_t old=object.words[1];memcpy(&expected,&object,sizeof object);assert(ethPadFrame(&object.buffer,&object.words[1])==NO_ERROR);assert(object.words[1]==60);const uint8_t *padding=object.fields.chunk[1].address;for(size_t i=0;i<60-old;i++)assert(padding[i]==0);expected.words[1]=60;expected.fields.chunkCount=2;expected.fields.chunk[1].address=object.fields.chunk[1].address;expected.fields.chunk[1].length=60-old;expected.fields.chunk[1].size=0;assert(!memcmp(&object,&expected,sizeof object));aliases++;
 }
 Buffer fresh;fresh.fields.chunkCount=1;fresh.fields.maxChunkCount=2;size_t n=0;assert(ethPadFrame(&fresh.buffer,&n)==NO_ERROR);assert(n==60 && fresh.fields.chunkCount==2 && fresh.fields.chunk[1].length==60 && fresh.fields.chunk[1].size==0);for(unsigned i=0;i<60;i++)assert(((uint8_t*)fresh.fields.chunk[1].address)[i]==0);partial++;
 NetBuffer unused;n=60;assert(ethPadFrame(&unused,&n)==NO_ERROR && n==60);partial++;
 NetBuffer onlyCounts;onlyCounts.chunkCount=UINT32_MAX;onlyCounts.maxChunkCount=0;n=59;assert(ethPadFrame(&onlyCounts,&n)==ERROR_FAILURE && n==59);partial++;
 printf("regular=%lu; full=%lu; sufficient=%lu; readonly=%lu; aliases=%lu; partial=%lu; actual padding and append bodies, independent zero-byte and descriptor oracle, guarded readonly inputs, previous descriptor alias and whole initialized frames passed\n",regular,full,sufficient,readonly_calls,aliases,partial);
}
''');extra={src,control,pathlib.Path(__file__),run/'run-inputs.json',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['core/ethernet_misc.c','core/net_mem.c','-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');s=(w/'run.log').read_text();counts={key:int(value) for key,value in re.findall(r'(regular|full|sufficient|readonly|aliases|partial)=(\d+);',s)};assert len(counts)==6;counts.update(actual_source_bodies=True,omitted_definitions=[]);v.write_json(w/'result.json',counts);print(counts,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
