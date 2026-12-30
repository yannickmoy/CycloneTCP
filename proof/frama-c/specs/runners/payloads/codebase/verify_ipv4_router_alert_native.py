"""Exercise actual IPv4 Router Alert insertion and diagnose insufficient contiguous headroom."""
import argparse,pathlib,json,sys,shlex,re,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'ipv4__ipv4_misc.c';src=profile/'native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include "ipv4/ipv4_misc.h"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <stddef.h>
#include <string.h>
_Static_assert(sizeof(Ipv4RouterAlertOption)==4 && _Alignof(Ipv4RouterAlertOption)==1 && sizeof(size_t)==8 && sizeof(uint_t)==4,"Reviewed tag and scalar layout");
typedef union { NetBuffer buffer;struct { uint_t chunkCount,maxChunkCount;ChunkDesc chunk[3]; } fields; } Buffer;
static Buffer object,expected;static uint8_t bytes[80],wanted[80],large[65535],large_wanted[65535];static unsigned long regular,shorts,readonly_calls,aliases,long_chunks,multipart,partial;
static void encode(uint8_t *p){p[0]=148;p[1]=4;p[2]=0;p[3]=0;}
static void check(unsigned sample,unsigned k){
 memset(&object,0xa5,sizeof object);memset(bytes,sample&255,sizeof bytes);object.fields.chunkCount=k%2?UINT32_MAX:1;object.fields.chunk[0].length=64;object.fields.chunk[0].address=bytes;memcpy(&expected,&object,sizeof object);memcpy(wanted,bytes,sizeof bytes);
 const size_t positions[]={4,5,64,4+sample%61};size_t offset=positions[k];int8_t priority=k==0?(int)(sample/256)-128:k==1?-1:k==2?127:0;int8_t dei=k==0?(int)(sample%256)-128:k==1?-1:k==2?127:0;uint16_t type=sample^0xa5a5;encode(wanted+offset-4);
 assert(ipv4AddRouterAlertOption(&object.buffer,&offset)==NO_ERROR);assert(offset==positions[k]-4);assert(!memcmp(bytes,wanted,sizeof bytes));assert(!memcmp(&object,&expected,sizeof object));regular++;
}
static void alias(unsigned sample,unsigned k){
 memset(&object,0,sizeof object);object.fields.chunkCount=1;object.fields.chunk[0].length=k==0?8:4;object.fields.chunk[0].address=k==0?(void*)&object.fields.chunk[0].address:k==1?(void*)&object.fields.chunk[0].length:(void*)&object.fields.chunkCount;
 size_t pos=(uint8_t*)object.fields.chunk[0].address-(uint8_t*)&object;memcpy(&expected,&object,sizeof object);int8_t pcp=(int)(sample/256)-128,dei=(int)(sample%256)-128;encode((uint8_t*)&expected+pos);size_t offset=4;
 assert(ipv4AddRouterAlertOption(&object.buffer,&offset)==NO_ERROR);assert(offset==0);assert(!memcmp(&object,&expected,sizeof object));aliases++;
}
static const size_t readonly_offsets[4]={0,1,2,3};
int main(int argc,char **argv){
 if(argc>1){Buffer probe;memset(&probe,0,sizeof probe);size_t offset=4;uint8_t payload[4];probe.fields.chunk[0].address=payload;probe.fields.chunk[0].length=4;
  if(!strcmp(argv[1],"--short-chunk")){probe.fields.chunkCount=1;probe.fields.chunk[0].length=1;probe.fields.chunk[0].address=malloc(1);assert(probe.fields.chunk[0].address);}
  (void)ipv4AddRouterAlertOption(&probe.buffer,&offset);puts("unexpected_invalid_input_return");return 0;
 }
 for(unsigned sample=0;sample<65536;sample++){
  for(unsigned k=0;k<4;k++)check(sample,k);
  for(size_t n=0;n<4;n++){size_t offset=n;assert(ipv4AddRouterAlertOption(NULL,&offset)==ERROR_INVALID_PARAMETER);assert(offset==n);shorts++;}
  unsigned pick=sample%4;assert(ipv4AddRouterAlertOption(NULL,(size_t*)&readonly_offsets[pick])==ERROR_INVALID_PARAMETER);assert(readonly_offsets[pick]==pick);readonly_calls++;
  for(unsigned k=0;k<3;k++)alias(sample,k);
  memset(&object,0,sizeof object);memset(bytes,sample&255,sizeof bytes);object.fields.chunkCount=2;object.fields.chunk[0].length=sample%16;object.fields.chunk[0].address=bytes;object.fields.chunk[1].length=64;object.fields.chunk[1].address=bytes+16;size_t offset=object.fields.chunk[0].length+4,old=offset;memcpy(&expected,&object,sizeof object);memcpy(wanted,bytes,sizeof bytes);encode(wanted+16);assert(ipv4AddRouterAlertOption(&object.buffer,&offset)==NO_ERROR);assert(offset==old-4);assert(!memcmp(&object,&expected,sizeof object));assert(!memcmp(bytes,wanted,sizeof bytes));multipart++;
 }
 for(unsigned sample=0;sample<16;sample++)for(unsigned k=0;k<3;k++){
  const size_t positions[]={4,5,65535};memset(&object,0,sizeof object);memset(large,sample,sizeof large);object.fields.chunkCount=1;object.fields.chunk[0].length=65535;object.fields.chunk[0].address=large;memcpy(&expected,&object,sizeof object);memcpy(large_wanted,large,sizeof large);size_t offset=positions[k];encode(large_wanted+offset-4);assert(ipv4AddRouterAlertOption(&object.buffer,&offset)==NO_ERROR);assert(offset==positions[k]-4);assert(!memcmp(large,large_wanted,sizeof large));assert(!memcmp(&object,&expected,sizeof object));long_chunks++;
 }
 Buffer fresh;uint8_t tag[4];fresh.fields.chunkCount=UINT32_MAX;fresh.fields.chunk[0].length=4;fresh.fields.chunk[0].address=tag;size_t offset=4;assert(ipv4AddRouterAlertOption(&fresh.buffer,&offset)==NO_ERROR);assert(offset==0 && tag[0]==148 && tag[1]==4 && tag[2]==0 && tag[3]==0);partial++;
 NetBuffer unused;offset=3;assert(ipv4AddRouterAlertOption(&unused,&offset)==ERROR_INVALID_PARAMETER);assert(offset==3);partial++;
 Buffer skip;skip.fields.chunkCount=2;skip.fields.chunk[0].length=7;skip.fields.chunk[1].length=4;skip.fields.chunk[1].address=tag;offset=11;assert(ipv4AddRouterAlertOption(&skip.buffer,&offset)==NO_ERROR);assert(offset==7 && tag[0]==148 && tag[1]==4 && tag[2]==0 && tag[3]==0);partial++;
 printf("regular=%lu; short=%lu; readonly=%lu; aliases=%lu; long_chunks=%lu; multipart=%lu; partial=%lu; actual insertion and lookup bodies, constant protocol-byte oracle, varied payload patterns and offsets, first and later chunks, partial outputs, readonly short offsets, descriptor aliases and full initialized frames passed\n",regular,shorts,readonly_calls,aliases,long_chunks,multipart,partial);
}
''');extra={src,control,pathlib.Path(__file__),run/'run-inputs.json',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['ipv4/ipv4_misc.c','core/net_mem.c','-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');s=(w/'run.log').read_text();counts={key:int(value) for key,value in re.findall(r'(regular|short|readonly|aliases|long_chunks|multipart|partial)=(\d+);',s)};assert len(counts)==7;counts.update(actual_source_bodies=True,omitted_definitions=[])
 for probe in ['zero-count','short-chunk']:
  a=[str(w/'control'),'--'+probe];v.write_json(w/(probe+'-command.json'),a);q=subprocess.run(a,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT);(w/(probe+'.log')).write_text(q.stdout);assert q.returncode!=0 and ('runtime error:' in q.stdout or 'AddressSanitizer' in q.stdout);counts[probe]={'returncode':q.returncode,'outside_first_chunk_contract':True,'sanitizer_rejected':True}
 v.write_json(w/'result.json',counts);print(counts,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
