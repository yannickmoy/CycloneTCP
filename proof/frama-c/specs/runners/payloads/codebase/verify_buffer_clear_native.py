"""Original multipart length-zero clearing with borrowed storage and full metadata frames."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'core__net.c';src=profile/'native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
_Static_assert(NET_MEM_POOL_SUPPORT==DISABLED && MEM_TRACE_LEVEL==0,"Reviewed heap/no-trace profile");
static unsigned long calls;static unsigned char payload[256],payload_before[256];
static void check(NetBuffer *buf,NetBuffer *expected,size_t bytes,uint32_t seed,unsigned count){
 memset(buf,(seed+11)&255,bytes);memset(payload,seed&255,sizeof payload);memcpy(payload_before,payload,sizeof payload);buf->chunkCount=count;buf->maxChunkCount=seed*65537U;
 for(unsigned i=0;i<8;i++){buf->chunk[i].size=0;buf->chunk[i].length=(uint16_t)(seed+i*997U);buf->chunk[i].address=seed%3==0?NULL:(seed%3==1?(void*)payload:(void*)buf);}
 memcpy(expected,buf,bytes);expected->chunkCount=0;
 for(unsigned i=0;i<count;i++){expected->chunk[i].address=NULL;expected->chunk[i].length=0;expected->chunk[i].size=0;}
 assert(netBufferSetLength(buf,0)==NO_ERROR);calls++;assert(!memcmp(expected,buf,bytes));assert(!memcmp(payload,payload_before,sizeof payload));
 assert(netBufferSetLength(buf,0)==NO_ERROR);calls++;assert(!memcmp(expected,buf,bytes));
}
int main(void){
 size_t bytes=sizeof(NetBuffer)+8*sizeof(ChunkDesc);NetBuffer *buf=malloc(bytes),*expected=malloc(bytes);assert(buf&&expected);
 for(uint32_t seed=0;seed<65536;seed++)for(unsigned count=0;count<=8;count++)check(buf,expected,bytes,seed,count);
 free(buf);free(expected);
 NetBuffer partial;partial.chunkCount=0;assert(netBufferSetLength(&partial,0)==NO_ERROR);calls++;assert(partial.chunkCount==0);
 const unsigned large=65536;buf=malloc(sizeof(NetBuffer)+large*sizeof(ChunkDesc));assert(buf);buf->chunkCount=large;
 for(unsigned i=0;i<large;i++)buf->chunk[i].size=0;
 assert(netBufferSetLength(buf,0)==NO_ERROR);calls++;assert(buf->chunkCount==0);
 for(unsigned i=0;i<large;i++)assert(buf->chunk[i].address==NULL&&buf->chunk[i].length==0&&buf->chunk[i].size==0);
 free(buf);printf("scoped_calls=%lu; original bodies, full metadata/payload frames, borrowed NULL/self payloads, uninitialized unused fields, 65536 descriptors and idempotence passed\n",calls);
}
''');extra={src,control,pathlib.Path(__file__),run/'run-inputs.json',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['core/net_mem.c','../Common/os_port_none.c','-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');text=(w/'run.log').read_text();counts={key:int(value) for key,value in re.findall(r'(scoped_calls)=(\d+);',text)};assert len(counts)==1;v.write_json(w/'result.json',{**counts,'original_sources':True,'omitted_definitions':[],'traps':[],'actual_allocation_helpers_linked':True});print(text,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
