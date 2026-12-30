"""Original multipart read/write tests for no-copy and separate active-copy diagnostics."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'core__net.c';src=profile/'native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static unsigned long scoped,active;static unsigned char payload[8][32],expected[8][32],data[256],rawexpected[256];
static void nocopy(NetBuffer *buf,unsigned char *saved,size_t bytes,uint32_t seed,unsigned count){
 memset(buf,(seed+11)&255,bytes);buf->chunkCount=count;size_t total=0;
 for(unsigned i=0;i<count;i++){buf->chunk[i].length=(uint16_t)(seed*65537U+i*997U);total+=buf->chunk[i].length;}
 memcpy(saved,buf,bytes);
 const size_t offsets[3]={total,SIZE_MAX,total+1};const size_t lengths[3]={0,SIZE_MAX,seed*65537U};
 for(unsigned k=0;k<3;k++)for(unsigned n=0;n<3;n++){
 assert(netBufferWrite(buf,offsets[k],NULL,lengths[n])==0);assert(netBufferRead(NULL,buf,offsets[k],lengths[n])==0);scoped+=2;assert(!memcmp(saved,buf,bytes));
 }
}
static void copying(NetBuffer *buf,unsigned char *saved,size_t bytes,uint32_t seed,unsigned count){
 memset(buf,0,bytes);buf->chunkCount=count;size_t total=0;
 for(unsigned i=0;i<count;i++){buf->chunk[i].address=payload[i];buf->chunk[i].length=(uint16_t)((seed+i*7)%33);total+=buf->chunk[i].length;}
 memcpy(saved,buf,bytes);size_t offset=seed%270;size_t request=(seed&1)?SIZE_MAX:(seed*17U)%270;size_t n=offset<total?(request<total-offset?request:total-offset):0;
 memset(payload,0x55,sizeof payload);memset(data,0x77,sizeof data);memcpy(expected,payload,sizeof payload);size_t pos=0,used=0;
 for(unsigned i=0;i<count;i++)for(unsigned j=0;j<buf->chunk[i].length;j++,pos++)if(pos>=offset&&used<n)expected[i][j]=data[used++];
 assert(netBufferWrite(buf,offset,data,request)==n);active++;assert(!memcmp(expected,payload,sizeof payload));assert(!memcmp(saved,buf,bytes));
 for(unsigned i=0;i<8;i++)for(unsigned j=0;j<32;j++)payload[i][j]=(unsigned char)(seed+i*31+j);
 memset(data,0xAA,sizeof data);memcpy(rawexpected,data,sizeof data);pos=0;used=0;
 for(unsigned i=0;i<count;i++)for(unsigned j=0;j<buf->chunk[i].length;j++,pos++)if(pos>=offset&&used<n)rawexpected[used++]=payload[i][j];
 assert(netBufferRead(data,buf,offset,request)==n);active++;assert(!memcmp(rawexpected,data,sizeof data));assert(!memcmp(saved,buf,bytes));
}
int main(void){
 size_t bytes=sizeof(NetBuffer)+8*sizeof(ChunkDesc);NetBuffer *buf=malloc(bytes);unsigned char *saved=malloc(bytes);assert(buf&&saved);
 for(uint32_t seed=0;seed<65536;seed++){nocopy(buf,saved,bytes,seed,seed%9);copying(buf,saved,bytes,seed,seed%9);}
 NetBuffer partial;partial.chunkCount=UINT32_MAX;assert(netBufferWrite(&partial,SIZE_MAX,NULL,0)==0);assert(netBufferRead(NULL,&partial,SIZE_MAX,0)==0);scoped+=2;
 partial.chunkCount=0;assert(netBufferWrite(&partial,SIZE_MAX,NULL,SIZE_MAX)==0);assert(netBufferRead(NULL,&partial,SIZE_MAX,SIZE_MAX)==0);scoped+=2;
 free(buf);free(saved);printf("scoped_calls=%lu; active_diagnostic_calls=%lu; original bodies, full metadata frames, exact boundaries, zero chunks, full uint16 lengths and SIZE_MAX requests passed\n",scoped,active);
}
''');extra={src,control,pathlib.Path(__file__),run/'run-inputs.json',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['core/net_mem.c','-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');text=(w/'run.log').read_text();counts={key:int(value) for key,value in re.findall(r'(scoped_calls|active_diagnostic_calls)=(\d+);',text)};assert len(counts)==2;v.write_json(w/'result.json',{**counts,'original_sources':True,'omitted_definitions':[],'traps':[],'active_copy_not_proof_closure':True});print(text,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
