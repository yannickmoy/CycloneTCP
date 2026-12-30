"""Original empty retransmission-queue operations and real timer helper, with excluded-free controls."""
import argparse,pathlib,json,sys,shlex,re,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'core__net.c';src=profile/'native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include "core/tcp_misc.h"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
_Static_assert(NET_MEM_POOL_SUPPORT==DISABLED && TCP_TRACE_LEVEL==0 && sizeof(systime_t)==4,"Reviewed profile");
void __wrap_free(void *p){(void)p;fputs("excluded queue free reached\n",stderr);abort();}
static Socket socket_state,socket_expected;static unsigned long flush_calls,update_calls;
static void check(uint32_t bits,unsigned pattern,unsigned operation){
 memset(&socket_state,(bits*19U+7U)&255U,sizeof socket_state);uint32_t x=bits*65537U;socket_state.retransmitQueue=NULL;socket_state.retransmitTimer.running=(int32_t)(pattern?~x:x);socket_state.retransmitTimer.startTime=x;socket_state.retransmitTimer.interval=~x;socket_state.retransmitCount=pattern?UINT32_MAX:x;socket_state.sndUna=~x;socket_state.rto=x;memcpy(&socket_expected,&socket_state,sizeof socket_state);socket_expected.retransmitTimer.running=FALSE;
 if(operation){tcpUpdateRetransmitQueue(&socket_state);update_calls++;}else{tcpFlushRetransmitQueue(&socket_state);flush_calls++;}assert(!memcmp(&socket_state,&socket_expected,sizeof socket_state));
}
int main(int argc,char **argv){
 if(argc==2){memset(&socket_state,0,sizeof socket_state);TcpQueueItem *node=calloc(1,sizeof *node);assert(node);node->next=NULL;node->length=1;socket_state.retransmitQueue=node;socket_state.sndUna=1;socket_state.rto=1;if(!strcmp(argv[1],"flush"))tcpFlushRetransmitQueue(&socket_state);else tcpUpdateRetransmitQueue(&socket_state);return 77;}
 for(uint32_t bits=0;bits<65536;bits++)for(unsigned pattern=0;pattern<2;pattern++)for(unsigned operation=0;operation<2;operation++)check(bits,pattern,operation);
 Socket partial_flush;partial_flush.retransmitQueue=NULL;tcpFlushRetransmitQueue(&partial_flush);assert(partial_flush.retransmitQueue==NULL && partial_flush.retransmitTimer.running==FALSE);flush_calls++;
 Socket partial_update;partial_update.retransmitQueue=NULL;tcpUpdateRetransmitQueue(&partial_update);assert(partial_update.retransmitQueue==NULL && partial_update.retransmitTimer.running==FALSE);update_calls++;
 printf("flush_calls=%lu; update_calls=%lu; original queue and timer helpers,fullwidth timer/counter patterns,partial fields and complete Socket frames passed\n",flush_calls,update_calls);
}
''');extra={src,control,pathlib.Path(__file__),run/'run-inputs.json',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['core/tcp_misc.c','core/net_misc.c','core/net_mem.c','../Common/os_port_none.c','../Common/cpu_endian.c','-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-Wl,--wrap=free','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');text=(w/'run.log').read_text();counts={key:int(value) for key,value in re.findall(r'(flush_calls|update_calls)=(\d+);',text)};assert len(counts)==2;controls={}
 for mode in ['flush','update']:
  a=[str(w/'control'),mode];v.write_json(w/(mode+'-control.json'),a);(w/(mode+'-control.txt')).write_text(shlex.join(a)+'\n');test=subprocess.run(a,cwd=r,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,timeout=30);(w/(mode+'-control.log')).write_text(test.stdout);assert test.returncode==-6 and 'excluded queue free reached' in test.stdout;controls[mode]=test.returncode
 v.write_json(w/'result.json',{**counts,'trap_controls':controls,'scope':'Original two queue functions and actual timer/allocator/OS/endian bodies; no omitted definitions. Empty queue path only, libc free abort-trapped and separately reached by active queued controls.'});print(text,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
