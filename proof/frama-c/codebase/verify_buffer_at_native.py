"""Check actual buffer range lookup against a wide cumulative-offset oracle under ASan/UBSan."""
import argparse,pathlib,json,sys,shlex,re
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
static unsigned calls;
static size_t object_size;
static uint8_t old_metadata[sizeof(NetBuffer)+3*sizeof(ChunkDesc)],old_payload[65536];
static void *oracle(const NetBuffer *buffer,size_t offset,size_t length) {
 unsigned __int128 prefix=0;
 for(unsigned k=0;k<buffer->chunkCount;k++) {
  unsigned __int128 end=prefix+buffer->chunk[k].length;
  if((unsigned __int128)offset>=prefix && (unsigned __int128)offset<end){
   if((unsigned __int128)offset+length>end)return NULL;
   return (uint8_t *)buffer->chunk[k].address+(size_t)((unsigned __int128)offset-prefix);
  }
  prefix=end;
 }
 return NULL;
}
static void check(NetBuffer *buffer,size_t offset,size_t length,const uint8_t *payload,size_t payload_size) {
 assert(offset<=SIZE_MAX-length);assert(payload_size<=sizeof old_payload);
 memcpy(old_metadata,buffer,object_size);memcpy(old_payload,payload,payload_size);
 assert(netBufferAt(buffer,offset,length)==oracle(buffer,offset,length));calls++;
 assert(memcmp(old_metadata,buffer,object_size)==0);assert(memcmp(old_payload,payload,payload_size)==0);
}
int main(void) {
 object_size=sizeof(NetBuffer)+3*sizeof(ChunkDesc);NetBuffer *buffer=malloc(object_size);assert(buffer);
 uint8_t small[96],*wide=malloc(65536);assert(wide);memset(small,0x93,sizeof small);memset(wide,0x5a,65536);
 const uint16_t lengths[4]={0,1,7,32};
 for(unsigned pattern=0;pattern<64;pattern++){
  memset(buffer,pattern,object_size);unsigned digits=pattern;
  for(unsigned k=0;k<3;k++){buffer->chunk[k].address=small+32*k;buffer->chunk[k].length=lengths[digits%4];buffer->chunk[k].size=(uint16_t)(65535-pattern);digits/=4;}
  for(unsigned count=0;count<=3;count++){buffer->chunkCount=count;for(size_t offset=0;offset<98;offset++)for(size_t length=0;length<34;length++)check(buffer,offset,length,small,sizeof small);}
 }
 buffer->chunkCount=1;buffer->chunk[0].address=wide;
 for(unsigned n=0;n<65536;n++){
  buffer->chunk[0].length=n;buffer->chunk[0].size=(uint16_t)(65535-n);
  size_t offsets[4]={0,n?n-1:0,n,n+1};
  for(unsigned j=0;j<4;j++)for(size_t length=0;length<2;length++)check(buffer,offsets[j],length,wide,65536);
  check(buffer,0,n,wide,65536);check(buffer,0,n+1,wide,65536);
 }
 buffer->chunkCount=3;
 for(unsigned k=0;k<3;k++){buffer->chunk[k].address=small+32*k;buffer->chunk[k].size=k;buffer->chunk[k].length=k==0?0:k==1?7:9;}
 const size_t high[3]={0,UINT64_C(1)<<32,SIZE_MAX-UINT16_MAX};
 for(unsigned p=0;p<3;p++)for(unsigned low=0;low<65536;low++){size_t n=high[p]+low;check(buffer,n,0,small,sizeof small);check(buffer,0,n,small,sizeof small);}
 static const uint8_t readonly_payload[16]={1,2,3};buffer->chunkCount=1;buffer->chunk[0].address=(void *)readonly_payload;buffer->chunk[0].length=16;
 check(buffer,7,9,readonly_payload,sizeof readonly_payload);
 buffer->chunk[0].address=&buffer->chunkCount;buffer->chunk[0].length=sizeof buffer->chunkCount;
 check(buffer,0,sizeof buffer->chunkCount,(const uint8_t *)buffer,object_size);
 buffer->chunkCount=3;for(unsigned k=0;k<3;k++){buffer->chunk[k].address=small+k;buffer->chunk[k].length=8;}
 check(buffer,8,8,small,sizeof small);
 uint8_t unwritten[16];buffer->chunkCount=1;buffer->chunk[0].address=unwritten;buffer->chunk[0].length=16;
 assert(netBufferAt(buffer,15,1)==unwritten+15);calls++;
 assert(calls==1901572);
 /* Separately classified outside-contract checks: wrapping request extents. No dereference of the returned oversized range. */
 buffer->chunk[0].address=small;buffer->chunk[0].length=8;
 assert(netBufferAt(buffer,1,SIZE_MAX)==small+1);
 assert(netBufferAt(buffer,2,SIZE_MAX-1)==small+2);
 printf("actual_calls=%u; cumulative-offset oracle, full uint16 chunk lengths, size_t seams, zero/crossing/end cases, aliases and frames passed; outside_precondition_wrap_controls=2\n",calls);
 free(wide);free(buffer);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m;v.write_json(out/'result.json',{'inputs_unchanged':True,'actual_calls':int(m[1]),'scope':'64 three-chunk layouts at four counts, 98 offsets and 34 lengths; all uint16 single-chunk lengths at ten boundary requests; three full-width size_t partitions at all uint16 low parts for offset/length axes; readonly, overlapping and metadata-alias payloads, and unwritten payload. Independent 128-bit cumulative-offset oracle, complete metadata/payload byte frames for initialized cases. ASan/UBSan.','outside_precondition_controls':{'calls':2,'result':'Wrapping offset+length returns a non-NULL pointer although the requested extent exceeds the chunk; excluded by the existing nonwrap precondition. No oversized range is dereferenced; no memory-corruption or caller-reachability claim.'}});print(text)
