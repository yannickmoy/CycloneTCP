"""ASan/UBSan original reset sender in its independently checked no-send scope."""
import argparse,pathlib,json,sys,shlex,subprocess,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'core__net.c';src=profile/'native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include "core/tcp_misc.h"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
_Static_assert(sizeof(TcpState)==4 && TCP_TRACE_LEVEL==0,"Reviewed profile");
static Socket socket_state,socket_expected;
static unsigned long calls,excluded;
error_t __wrap_tcpSendSegment(Socket *socket,uint8_t flags,uint32_t seq,uint32_t ack,size_t length,bool_t add){(void)socket;(void)flags;(void)seq;(void)ack;(void)length;(void)add;fputs("forbidden send reached\n",stderr);abort();}
static int active(uint32_t s){switch(s){case TCP_STATE_SYN_SENT:case TCP_STATE_SYN_RECEIVED:case TCP_STATE_ESTABLISHED:case TCP_STATE_FIN_WAIT_1:case TCP_STATE_FIN_WAIT_2:case TCP_STATE_CLOSE_WAIT:return 1;default:return 0;}}
int main(int argc,char **argv){
 if(argc==2){socket_state.state=TCP_STATE_ESTABLISHED;tcpSendResetSegment(&socket_state,UINT32_MAX);return 77;}(void)argv;
 memset(&socket_state,0x39,sizeof socket_state);
 for(uint32_t bits=0;bits<65536;bits++)for(unsigned full=0;full<2;full++){
  uint32_t state=full?bits*65537U:bits;if(active(state)){excluded++;continue;}
  socket_state.state=(TcpState)state;memcpy(&socket_expected,&socket_state,sizeof socket_state);
  assert(tcpSendResetSegment(&socket_state,bits*65537U)==NO_ERROR && !memcmp(&socket_state,&socket_expected,sizeof socket_state));calls++;
 }
 static const Socket readonly_socket={.state=TCP_STATE_LAST_ACK};assert(tcpSendResetSegment((Socket *)&readonly_socket,UINT32_MAX)==NO_ERROR);calls++;
 Socket partial;partial.state=TCP_STATE_CLOSED;assert(tcpSendResetSegment(&partial,0)==NO_ERROR);calls++;
 assert(calls==131068UL && excluded==6);printf("actual_calls=%lu; excluded_active_states=%lu; fullwidth state/sequence patterns, readonly and partial inputs, complete frames passed\n",calls,excluded);
}
''');native_unit=w/'tcp_misc.c';original=(r/'core/tcp_misc.c').read_text();f=next(x for x in inventory.definitions(original) if x['name']=='tcpSendSegment');native_unit.write_text(original[:f['start']]+f['signature']+';'+original[f['end']:])
a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];a[-1]='core/tcp_misc.c';old=subprocess.check_output(a,cwd=r).decode();a[-1]=str(native_unit);new=subprocess.check_output(a,cwd=r).decode()
for fn in ['tcpSendResetSegment']:
 f=next(x for x in inventory.definitions(old) if x['name']==fn);g=next(x for x in inventory.definitions(new) if x['name']==fn);assert v.verify.tokens(old[f['start']:f['end']])==v.verify.tokens(new[g['start']:g['end']])
v.write_json(w/'native-view.json',{'selected_function_preprocessed_tokens_identical':['tcpSendResetSegment'],'omitted_definition':'tcpSendSegment','reason':'The independently excluded callee is intercepted by an aborting native test trap; all other source definitions are retained.'})
extra={src,control,native_unit,pathlib.Path(__file__),run/'run-inputs.json',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=[str(native_unit),'-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-Wl,--wrap=tcpSendSegment','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');text=(w/'run.log').read_text();m=re.search(r'actual_calls=(\d+); excluded_active_states=(\d+);',text);assert m;controls={}
 for mode in ['send-control']:
  a=[str(w/'control'),mode];v.write_json(w/(mode+'.json'),a);(w/(mode+'.txt')).write_text(shlex.join(a)+'\n');test=subprocess.run(a,cwd=r,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,timeout=30);(w/(mode+'.log')).write_text(test.stdout);assert test.returncode==-6 and 'forbidden send reached' in test.stdout;controls[mode]=test.returncode
 v.write_json(w/'result.json',{'actual_calls':int(m[1]),'excluded_active_states':int(m[2]),'send_trap_negative_controls':controls,'scope':'Original standalone TCP reset sender, no-send domain only. Send implementation omitted and its declaration wrapped by an aborting trap; a send-triggering control reaches it. No proof of the actual send chain.'});print(text,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
