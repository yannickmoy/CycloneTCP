"""Inject malloc failure at each allocation point, keeping production bodies intact."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();src=run/'core__net_mem.c/native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include "core/ethernet.h"
#include "core/ip.h"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
_Static_assert(NET_MEM_POOL_SUPPORT==DISABLED && NET_MEM_POOL_BUFFER_SIZE==1536 && IPV4_SUPPORT==ENABLED && IPV6_SUPPORT==ENABLED && ETH_SUPPORT==ENABLED && ETH_VLAN_SUPPORT==ENABLED && ETH_VMAN_SUPPORT==ENABLED && ETH_PORT_TAGGING_SUPPORT==ENABLED && ETH_PORT_TAG_SIZE==4 && IPV4_IPSEC_SUPPORT==DISABLED && sizeof(size_t)==8 && sizeof(NetBuffer)==8 && sizeof(ChunkDesc)==16 && IPV4_MAX_FRAG_DATAGRAM_SIZE==8192 && IPV6_MAX_FRAG_DATAGRAM_SIZE==8192,"Reviewed profile");
void *__real_malloc(size_t size);
void __real_free(void *p);
static void *live[9];
static unsigned fail_at,attempts,live_count,failed;
static unsigned long cases,returned_null,returned_buffer,injected_failures,all_frees,wrapped_cases;
void *__wrap_malloc(size_t size){
 assert(size==1536);attempts++;
 if(attempts==fail_at){failed++;return NULL;}
 void *p=__real_malloc(size);assert(p);assert(live_count<9);live[live_count++]=p;return p;
}
void __wrap_free(void *p){
 if(!p)return;
 unsigned i;for(i=0;i<live_count;i++)if(live[i]==p)break;
 assert(i<live_count);live[i]=live[--live_count];all_frees++;__real_free(p);
}
static void check(unsigned kind,size_t length,unsigned fail){
 assert(!live_count);attempts=failed=0;fail_at=fail;
 size_t overhead=kind==1?26:kind==2?74:0,requested=length+overhead;
 size_t required=requested<=1384?1:1+(requested-1384+1535)/1536;
 /* No overflowing ceiling calculation: large requests use a sentinel > capacity. */
 if(requested>13672)required=10;
 struct { size_t left,offset,right; } frame={0x1234,0x5678,0x9abc},expected=frame;
 NetBuffer *buffer=kind==0?netBufferAlloc(length):kind==1?ethAllocBuffer(length,&frame.offset):ipAllocBuffer(length,&frame.offset);
 int success=requested<=13672 && fail>required;
 assert((buffer!=NULL)==success);
 if(success){returned_buffer++;assert(live_count==required);assert(buffer->maxChunkCount==9);assert(netBufferGetLength(buffer)==requested);if(kind)expected.offset=overhead;netBufferFree(buffer);}
 else returned_null++;
 assert(!live_count && attempts<=9 && failed<=1);
 assert(failed==(fail<=required && fail<=9));injected_failures+=failed;
 assert(!memcmp(&frame,&expected,sizeof frame));if(length>SIZE_MAX-overhead)wrapped_cases++;
 cases++;
}
int main(void){
 for(size_t n=0;n<=13674;n+=137)for(unsigned k=0;k<3;k++)for(unsigned f=1;f<=10;f++)check(k,n,f);
 const size_t edges[]={0,1,1383,1384,1385,13671,13672,13673,SIZE_MAX,SIZE_MAX-25,SIZE_MAX-26,SIZE_MAX-73,SIZE_MAX-74};
 for(unsigned e=0;e<sizeof edges/sizeof edges[0];e++)for(unsigned k=0;k<3;k++)for(unsigned f=1;f<=10;f++)check(k,edges[e],f);
 printf("cases=%lu; null=%lu; success=%lu; injected_failures=%lu; frees=%lu; wrapped_cases=%lu; all allocated blocks released on every tested failure and success path\n",cases,returned_null,returned_buffer,injected_failures,all_frees,wrapped_cases);
}
''');extra={src,control,pathlib.Path(__file__),run/'run-inputs.json',run/'core__net_mem.c/config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['core/net_mem.c','core/ethernet.c','core/ip.c',str(r.parent/'Common/os_port_none.c'),'-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-Wl,--wrap=malloc','-Wl,--wrap=free','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');s=(w/'run.log').read_text();counts={key:int(value) for key,value in re.findall(r'(cases|null|success|injected_failures|frees|wrapped_cases)=(\d+);',s)};assert len(counts)==6;counts.update(actual_production_bodies=True,instrumented_libc_calls=['malloc','free']);v.write_json(w/'result.json',counts);print(counts,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
