"""Check actual multipart IP checksum against a flattened arithmetic oracle."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'core__ip.c';src=profile/'native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include "core/ip.h"
#include <assert.h>
#include <stddef.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(sizeof(uint_t)==4 && sizeof(size_t)==8,"Reviewed integer widths");
typedef union { NetBuffer buffer;struct { uint_t chunkCount,maxChunkCount;ChunkDesc chunk[4]; } fields; } Buffer;
static Buffer object,before;static uint8_t payload[64],payload_before[64],large[65535],large_before[65535];static unsigned long regular,zero_request,zero_chunks,readonly_calls,aliases,long_chunks,partial,skipped,flat_alignment;
static uint32_t crc(const uint8_t *p,size_t n){uint64_t sum=0;size_t i=0;for(;i+1<n;i+=2)sum+=(uint64_t)p[i]+256ULL*p[i+1];if(i<n)sum+=p[i];while(sum>65535)sum=sum%65536+sum/65536;return (uint32_t)(65535-sum);}
static void setup(const unsigned lengths[4]){memset(&object,0xa5,sizeof object);object.fields.chunkCount=4;size_t pos=0;for(unsigned i=0;i<4;i++){object.fields.chunk[i].length=lengths[i];object.fields.chunk[i].address=payload+pos;pos+=lengths[i];}assert(pos<=sizeof payload);}
static void check(size_t offset,size_t length){
 size_t total=0;for(unsigned i=0;i<object.fields.chunkCount;i++)total+=object.fields.chunk[i].length;
 size_t n=offset>=total?0:total-offset;if(length<n)n=length;uint32_t expected=crc(payload+(offset<total?offset:0),n);memcpy(&before,&object,sizeof object);memcpy(payload_before,payload,sizeof payload);
 assert(ipCalcChecksumEx(&object.buffer,offset,length)==expected);assert(!memcmp(&object,&before,sizeof object));assert(!memcmp(payload,payload_before,sizeof payload));regular++;
}
static const uint8_t known[9]={'1','2','3','4','5','6','7','8','9'};
static const NetBuffer1 readonly_buffer={.chunkCount=1,.chunk={{.address=(void*)known,.length=9}}};
int main(void){
 assert(crc(known,9)==10998);
 const unsigned two[4][4]={{2,0,0,0},{1,0,1,0},{0,0,2,0},{0,1,0,1}};const uint_t counts[]={0,1,4,UINT32_MAX};
 for(uint32_t sample=0;sample<65536;sample++){
  memset(payload,sample&255,sizeof payload);payload[0]=sample/256;payload[1]=sample%256;
  for(unsigned layout=0;layout<4;layout++){setup(two[layout]);check(0,2);}
  check(1,SIZE_MAX);check(2,1);check(SIZE_MAX,SIZE_MAX);
  for(unsigned k=0;k<4;k++){NetBuffer empty;empty.chunkCount=counts[k];assert(ipCalcChecksumEx(&empty,SIZE_MAX,0)==65535);zero_request++;}
  Buffer unread;unread.fields.chunkCount=4;unread.fields.chunk[0].length=(uint16_t)sample;unread.fields.chunk[1].length=0;unread.fields.chunk[2].length=(uint16_t)(65535-sample);unread.fields.chunk[3].length=1;assert(ipCalcChecksumEx(&unread.buffer,65536,SIZE_MAX)==65535);assert(ipCalcChecksumEx(&unread.buffer,SIZE_MAX,SIZE_MAX)==65535);assert(unread.fields.chunk[0].length==sample && unread.fields.chunk[2].length==65535-sample);skipped+=2;
  NetBuffer no_chunks;no_chunks.chunkCount=0;assert(ipCalcChecksumEx(&no_chunks,(size_t)sample,SIZE_MAX)==65535);zero_chunks++;
  size_t offset=sample%11;size_t n=offset<9?9-offset:0;assert(ipCalcChecksumEx((const NetBuffer*)&readonly_buffer,offset,SIZE_MAX)==crc(known+(offset<9?offset:0),n));readonly_calls++;
  memset(&object,0,sizeof object);object.fields.chunkCount=1;object.fields.chunk[0].length=2;object.fields.chunk[0].size=(uint16_t)sample;object.fields.chunk[0].address=&object.fields.chunk[0].size;memcpy(&before,&object,sizeof object);uint32_t expected=crc((const uint8_t*)&object.fields.chunk[0].size,2);assert(ipCalcChecksumEx(&object.buffer,0,SIZE_MAX)==expected);assert(!memcmp(&object,&before,sizeof object));aliases++;
 }
 for(unsigned sample=0;sample<65536;sample++){for(unsigned i=0;i<64;i++)payload[i]=(uint8_t)(sample+i*29);for(unsigned alignment=0;alignment<4;alignment++){size_t n=sample%61;assert(ipCalcChecksum(payload+alignment,n)==crc(payload+alignment,n));flat_alignment++;}}
 const size_t offsets[]={0,1,7,31,32,SIZE_MAX};const size_t lengths[]={0,1,2,7,31,32,SIZE_MAX};
 for(unsigned seed=0;seed<256;seed++){
  for(unsigned i=0;i<sizeof payload;i++)payload[i]=(uint8_t)(seed+i*17);
  for(unsigned layout=0;layout<16;layout++){unsigned shape[4]={layout,0,16-layout,16};setup(shape);for(unsigned i=0;i<6;i++)for(unsigned j=0;j<7;j++)check(offsets[i],lengths[j]);}
 }
 const size_t big_offsets[]={0,1,65534,65535,65536,SIZE_MAX};const size_t big_lengths[]={65534,65535,SIZE_MAX};
 for(unsigned seed=0;seed<16;seed++){
  for(size_t i=0;i<sizeof large;i++)large[i]=(uint8_t)(seed+i*31);memcpy(large_before,large,sizeof large);memset(&object,0,sizeof object);object.fields.chunkCount=1;object.fields.chunk[0].length=65535;object.fields.chunk[0].address=large;memcpy(&before,&object,sizeof object);
  for(unsigned i=0;i<6;i++)for(unsigned j=0;j<3;j++){size_t offset=big_offsets[i],n=offset<65535?65535-offset:0;if(big_lengths[j]<n)n=big_lengths[j];assert(ipCalcChecksumEx(&object.buffer,offset,big_lengths[j])==crc(large+(offset<65535?offset:0),n));assert(!memcmp(&object,&before,sizeof object));long_chunks++;}
  assert(!memcmp(large,large_before,sizeof large));
 }
 Buffer partial_buffer;uint8_t byte=123;partial_buffer.fields.chunkCount=1;partial_buffer.fields.chunk[0].length=1;partial_buffer.fields.chunk[0].address=&byte;assert(ipCalcChecksumEx(&partial_buffer.buffer,0,SIZE_MAX)==crc(&byte,1));partial++;
 Buffer zero_parts;zero_parts.fields.chunkCount=4;for(unsigned i=0;i<4;i++)zero_parts.fields.chunk[i].length=0;assert(ipCalcChecksumEx(&zero_parts.buffer,0,SIZE_MAX)==65535);partial++;
 printf("regular=%lu; zero_request=%lu; zero_chunks=%lu; readonly=%lu; aliases=%lu; long_chunks=%lu; partial=%lu; skipped=%lu; flat_alignment=%lu; actual multipart and flat checksum bodies, flattened arithmetic oracle, all two-byte patterns, multipart and zero chunks, full size_t endpoints, uint16 chunk maximum, partial metadata and whole-object frames passed\n",regular,zero_request,zero_chunks,readonly_calls,aliases,long_chunks,partial,skipped,flat_alignment);
}
''');extra={src,control,pathlib.Path(__file__),run/'run-inputs.json',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['core/ip.c','-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');s=(w/'run.log').read_text();counts={key:int(value) for key,value in re.findall(r'(regular|zero_request|zero_chunks|readonly|aliases|long_chunks|partial|skipped|flat_alignment)=(\d+);',s)};assert len(counts)==9;counts.update(actual_source_bodies=True,omitted_definitions=[]);v.write_json(w/'result.json',counts);print(counts,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
