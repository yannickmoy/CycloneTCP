"""ASan/UBSan original SYN check and reset helper in the independently checked no-send scope."""
import argparse,pathlib,json,sys,shlex,subprocess,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'core__net.c';src=profile/'native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include "core/tcp_misc.h"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
_Static_assert(sizeof(size_t)==8 && sizeof(TcpState)==4 && TCP_TRACE_LEVEL==0,"Reviewed profile");
static Socket socket_state,socket_expected;
static unsigned long calls,excluded;
error_t __wrap_tcpSendSegment(Socket *socket,uint8_t flags,uint32_t seq,uint32_t ack,size_t length,bool_t add){(void)socket;(void)flags;(void)seq;(void)ack;(void)length;(void)add;fputs("forbidden send reached\n",stderr);abort();}
static int active(uint32_t s){switch(s){case TCP_STATE_SYN_SENT:case TCP_STATE_SYN_RECEIVED:case TCP_STATE_ESTABLISHED:case TCP_STATE_FIN_WAIT_1:case TCP_STATE_FIN_WAIT_2:case TCP_STATE_CLOSE_WAIT:return 1;default:return 0;}}
int main(int argc,char **argv){
 TcpHeader segment,expected;
 if(argc==2){socket_state.state=TCP_STATE_ESTABLISHED;segment.flags=TCP_FLAG_SYN;segment.seqNum=UINT32_MAX;segment.ackNum=UINT32_MAX;if(!strcmp(argv[1],"reset-control"))segment.flags|=TCP_FLAG_ACK;tcpCheckSyn(&socket_state,&segment,SIZE_MAX);return 77;}
 const size_t sizes[]={0,1,UINT32_MAX,UINT64_C(4294967296),SIZE_MAX-1,SIZE_MAX};
 for(unsigned flags=0;flags<=UINT8_MAX;flags++)if(!(flags&TCP_FLAG_SYN))for(unsigned k=0;k<6;k++){
  memset(&segment,0xa5,sizeof segment);segment.flags=(uint8_t)flags;memcpy(&expected,&segment,sizeof segment);assert(tcpCheckSyn(NULL,&segment,sizes[k])==NO_ERROR && !memcmp(&segment,&expected,sizeof segment));calls++;
 }
 memset(&socket_state,0x39,sizeof socket_state);
 for(uint32_t bits=0;bits<65536;bits++)for(unsigned full=0;full<2;full++){
  uint32_t state=full?bits*65537U:bits;if(active(state)){excluded++;continue;}
  memset(&segment,0xa5,sizeof segment);segment.flags=(uint8_t)((bits&255)|TCP_FLAG_SYN|TCP_FLAG_ACK);segment.ackNum=bits*65537U;socket_state.state=(TcpState)state;memcpy(&expected,&segment,sizeof segment);memcpy(&socket_expected,&socket_state,sizeof socket_state);
  assert(tcpCheckSyn(&socket_state,&segment,sizes[bits%6])==ERROR_FAILURE && !memcmp(&segment,&expected,sizeof segment) && !memcmp(&socket_state,&socket_expected,sizeof socket_state));calls++;
 }
 static const TcpHeader readonly_no_syn={.flags=TCP_FLAG_ACK},readonly_syn={.flags=TCP_FLAG_SYN|TCP_FLAG_ACK,.ackNum=UINT32_MAX};static const Socket readonly_socket={.state=TCP_STATE_CLOSED};
 assert(tcpCheckSyn(NULL,&readonly_no_syn,SIZE_MAX)==NO_ERROR);calls++;
 assert(tcpCheckSyn((Socket *)&readonly_socket,&readonly_syn,SIZE_MAX)==ERROR_FAILURE);calls++;
 TcpHeader partial;partial.flags=0;assert(tcpCheckSyn(NULL,&partial,SIZE_MAX)==NO_ERROR);calls++;
 Socket partial_socket;partial_socket.state=TCP_STATE_CLOSED;partial.flags=TCP_FLAG_SYN|TCP_FLAG_ACK;partial.ackNum=UINT32_MAX;assert(tcpCheckSyn(&partial_socket,&partial,SIZE_MAX)==ERROR_FAILURE);calls++;
 assert(calls==131838UL && excluded==6);printf("actual_calls=%lu; excluded_active_states=%lu; all no-SYN flag combinations, fullwidth length/state/ACK patterns, readonly and partial inputs, NULL unused sockets and complete frames passed\n",calls,excluded);
}
''');native_unit=w/'tcp_misc.c';original=(r/'core/tcp_misc.c').read_text();f=next(x for x in inventory.definitions(original) if x['name']=='tcpSendSegment');native_unit.write_text(original[:f['start']]+f['signature']+';'+original[f['end']:])
a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];a[-1]='core/tcp_misc.c';old=subprocess.check_output(a,cwd=r).decode();a[-1]=str(native_unit);new=subprocess.check_output(a,cwd=r).decode()
for fn in ['tcpCheckSyn','tcpSendResetSegment']:
 f=next(x for x in inventory.definitions(old) if x['name']==fn);g=next(x for x in inventory.definitions(new) if x['name']==fn);assert v.verify.tokens(old[f['start']:f['end']])==v.verify.tokens(new[g['start']:g['end']])
v.write_json(w/'native-view.json',{'selected_function_preprocessed_tokens_identical':['tcpCheckSyn','tcpSendResetSegment'],'omitted_definition':'tcpSendSegment','reason':'The independently excluded callee is intercepted by an aborting native test trap; all other source definitions are retained.'})
extra={src,control,native_unit,pathlib.Path(__file__),run/'run-inputs.json',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=[str(native_unit),'-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-Wl,--wrap=tcpSendSegment','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');text=(w/'run.log').read_text();m=re.search(r'actual_calls=(\d+); excluded_active_states=(\d+);',text);assert m;controls={}
 for mode in ['send-control','reset-control']:
  a=[str(w/'control'),mode];v.write_json(w/(mode+'.json'),a);(w/(mode+'.txt')).write_text(shlex.join(a)+'\n');test=subprocess.run(a,cwd=r,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,timeout=30);(w/(mode+'.log')).write_text(test.stdout);assert test.returncode==-6 and 'forbidden send reached' in test.stdout;controls[mode]=test.returncode
 v.write_json(w/'result.json',{'actual_calls':int(m[1]),'excluded_active_states':int(m[2]),'send_trap_negative_controls':controls,'scope':'Original TCP SYN check and actual reset helper, no-send domain only. Send implementation omitted and its declaration wrapped by aborting trap; two send-triggering controls reach it. No proof of the actual send chain.'});print(text,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
