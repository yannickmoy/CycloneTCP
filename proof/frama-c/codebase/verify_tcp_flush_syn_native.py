"""ASan/UBSan original SYN queue flush, actual no-RTOS free backend and observed free order."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'core__net.c';src=profile/'native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include "core/tcp_misc.h"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
_Static_assert(NET_MEM_POOL_SUPPORT==DISABLED && TCP_TRACE_LEVEL==0,"Actual heap backend");
void __real_free(void *p);
static void *expected_nodes[4];static unsigned expected_count,observed_count;static unsigned long releases,scoped_calls,multi_calls;
void __wrap_free(void *p){assert(observed_count<expected_count && p==expected_nodes[observed_count]);observed_count++;releases++;__real_free(p);}
static Socket socket_state,socket_expected;
static void check(unsigned pattern,unsigned count){
 memset(&socket_state,(pattern*19U+7U)&255U,sizeof socket_state);TcpSynQueueItem *head=NULL,*tail=NULL;
 for(unsigned k=0;k<count;k++){TcpSynQueueItem *node=malloc(sizeof *node);assert(node);node->next=NULL;if(tail)tail->next=node;else head=node;tail=node;expected_nodes[k]=node;}
 socket_state.synQueue=head;memcpy(&socket_expected,&socket_state,sizeof socket_state);socket_expected.synQueue=NULL;expected_count=count;observed_count=0;tcpFlushSynQueue(&socket_state);assert(observed_count==count && !memcmp(&socket_state,&socket_expected,sizeof socket_state));if(count<=1)scoped_calls++;else multi_calls++;
}
int main(void){
 for(unsigned pattern=0;pattern<65536;pattern++)for(unsigned count=0;count<=4;count++)check(pattern,count);
 Socket partial;partial.synQueue=NULL;expected_count=0;observed_count=0;tcpFlushSynQueue(&partial);assert(partial.synQueue==NULL && observed_count==0);scoped_calls++;
 partial.synQueue=malloc(sizeof(TcpSynQueueItem));assert(partial.synQueue);partial.synQueue->next=NULL;expected_nodes[0]=partial.synQueue;expected_count=1;observed_count=0;tcpFlushSynQueue(&partial);assert(partial.synQueue==NULL && observed_count==1);scoped_calls++;
 printf("scoped_calls=%lu; multi_node_diagnostic_calls=%lu; actual_frees=%lu; original flush/memPoolFree/osFreeMem/libc free,partial nodes,exact free order,complete Socket frames passed\n",scoped_calls,multi_calls,releases);
}
''');extra={src,control,pathlib.Path(__file__),run/'run-inputs.json',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['core/tcp_misc.c','core/net_mem.c','../Common/os_port_none.c','-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-Wl,--wrap=free','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');text=(w/'run.log').read_text();counts={key:int(value) for key,value in re.findall(r'(scoped_calls|multi_node_diagnostic_calls|actual_frees)=(\d+);',text)};assert len(counts)==3;v.write_json(w/'result.json',{**counts,'scope':'Original TCP flush, memPoolFree and osFreeMem with real libc free. Link wrapper observes expected free order then calls __real_free; no callee omitted or stubbed. Multi-node cases are native diagnostics beyond the proposed single-node contract.'});print(text,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
