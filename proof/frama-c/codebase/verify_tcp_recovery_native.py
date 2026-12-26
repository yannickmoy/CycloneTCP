"""ASan/UBSan original recovery bodies and actual empty-queue retransmission helper."""
import argparse,pathlib,json,sys,shlex,subprocess,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'core__net.c';src=profile/'native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include "core/tcp_misc.h"
#include "core/ip.h"
#include <assert.h>
#include <stdint.h>
#include <stddef.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
_Static_assert(sizeof(uint_t)==4 && sizeof(((Socket *)0)->smss)==2 && TCP_TRACE_LEVEL==0,"Reviewed profile");
_Noreturn static void trap(const char *name){fprintf(stderr,"excluded callee: %s\n",name);abort();}
NetBuffer *ipAllocBuffer(size_t length,size_t *offset){trap("ipAllocBuffer");}
void *netBufferAt(const NetBuffer *buffer,size_t offset,size_t length){trap("netBufferAt");}
error_t netBufferSetLength(NetBuffer *buffer,size_t length){trap("netBufferSetLength");}
void netBufferFree(NetBuffer *buffer){trap("netBufferFree");}
error_t tcpReadTxBuffer(Socket *socket,uint32_t seq,NetBuffer *buffer,size_t length){trap("tcpReadTxBuffer");}
uint16_t ipCalcUpperLayerChecksumEx(const void *p,size_t pl,const NetBuffer *b,size_t o,size_t l){trap("ipCalcUpperLayerChecksumEx");}
error_t ipSendDatagram(NetInterface *i,const IpPseudoHeader *p,NetBuffer *b,size_t o,NetTxAncillary *a){trap("ipSendDatagram");}
static Socket socket_state,socket_expected;static unsigned long calls;
static int full(uint32_t ack,uint32_t recover){uint32_t d=ack-recover;return d!=0 && !(d&0x80000000U);}
static void fast_expected(Socket *s){uint32_t f=(s->sndNxt-s->sndUna)/2,twice=(uint32_t)s->smss*2;s->ssthresh=f>twice?f:twice;s->recover=s->sndNxt-1U;s->cwnd=s->ssthresh+(uint32_t)s->smss*3U;s->congestState=TCP_CONGEST_STATE_RECOVERY;}
static void recovery_expected(Socket *s,uint32_t ack,uint32_t n){if(full(ack,s->recover)){s->cwnd=s->ssthresh;s->congestState=TCP_CONGEST_STATE_IDLE;}else{uint32_t c=s->cwnd;if(c>n)c-=n;if(n>=s->smss)c+=s->smss;s->cwnd=c;s->congestState=TCP_CONGEST_STATE_RECOVERY;}}
static void loss_expected(Socket *s,uint32_t ack){s->congestState=full(ack,s->recover)?TCP_CONGEST_STATE_IDLE:TCP_CONGEST_STATE_LOSS_RECOVERY;}
static void check(uint32_t bits,unsigned kind){
 static const uint32_t differences[]={0,1,0x7fffffffU,0x80000000U,0x80000001U,UINT32_MAX};
 memset(&socket_state,0x39,sizeof socket_state);socket_state.retransmitQueue=NULL;socket_state.smss=(uint16_t)bits;socket_state.sndNxt=bits*65537U;socket_state.sndUna=~(bits*65537U);
 memcpy(&socket_expected,&socket_state,sizeof socket_state);fast_expected(&socket_expected);tcpFastRetransmit(&socket_state);assert(!memcmp(&socket_state,&socket_expected,sizeof socket_state));calls++;
 for(unsigned slot=0;slot<3;slot++){
  union {unsigned char bytes[sizeof(TcpHeader)+3];TcpHeader zero;struct __attribute__((packed)){unsigned char pad;TcpHeader h;} one;struct __attribute__((packed)){unsigned char pad[3];TcpHeader h;} three;} storage;
  memset(&storage,0xa5,sizeof storage);TcpHeader *segment=slot==0?&storage.zero:slot==1?&storage.one.h:&storage.three.h;
  socket_state.recover=bits*65537U;segment->ackNum=socket_state.recover+differences[kind];uint32_t n=kind%3==0?0:kind%3==1?UINT32_MAX:bits;
  socket_state.cwnd=kind%3==0?0:kind%3==1?UINT32_MAX:bits*65537U;socket_state.ssthresh=~(bits*65537U);
  unsigned char header_expected[sizeof storage];memcpy(header_expected,&storage,sizeof storage);memcpy(&socket_expected,&socket_state,sizeof socket_state);recovery_expected(&socket_expected,segment->ackNum,n);
  tcpFastRecovery(&socket_state,segment,n);assert(!memcmp(&socket_state,&socket_expected,sizeof socket_state) && !memcmp(&storage,header_expected,sizeof storage));calls++;
  memcpy(&socket_expected,&socket_state,sizeof socket_state);loss_expected(&socket_expected,segment->ackNum);tcpFastLossRecovery(&socket_state,segment);assert(!memcmp(&socket_state,&socket_expected,sizeof socket_state) && !memcmp(&storage,header_expected,sizeof storage));calls++;
 }
}
static void aliases(void){
 union CwndAlias {Socket socket;struct __attribute__((packed)){unsigned char pad[offsetof(Socket,cwnd)-offsetof(TcpHeader,ackNum)];TcpHeader header;} overlay;} c,ce;
 union StateAlias {Socket socket;struct __attribute__((packed)){unsigned char pad[offsetof(Socket,congestState)-offsetof(TcpHeader,ackNum)];TcpHeader header;} overlay;} s,se;
 _Static_assert(offsetof(union CwndAlias,overlay.header.ackNum)==offsetof(Socket,cwnd),"cwnd alias");
 _Static_assert(offsetof(union StateAlias,overlay.header.ackNum)==offsetof(Socket,congestState),"state alias");
 for(uint32_t bits=0;bits<256;bits++)for(unsigned ackkind=0;ackkind<2;ackkind++){
  memset(&c,0x39,sizeof c);c.socket.retransmitQueue=NULL;c.socket.cwnd=bits*0x01010101U;c.socket.recover=c.socket.cwnd-ackkind;c.socket.smss=(uint16_t)(bits*257U);c.socket.ssthresh=UINT32_MAX-bits;memcpy(&ce,&c,sizeof c);recovery_expected(&ce.socket,c.overlay.header.ackNum,bits);tcpFastRecovery(&c.socket,&c.overlay.header,bits);assert(!memcmp(&c,&ce,sizeof c));calls++;
  memset(&s,0x39,sizeof s);s.socket.retransmitQueue=NULL;s.socket.congestState=(TcpCongestState)(bits*0x01010101U);s.socket.recover=(uint32_t)s.socket.congestState-ackkind;memcpy(&se,&s,sizeof s);loss_expected(&se.socket,s.overlay.header.ackNum);tcpFastLossRecovery(&s.socket,&s.overlay.header);assert(!memcmp(&s,&se,sizeof s));calls++;
 }
}
int main(int argc,char **argv){
 _Static_assert(TCP_CONGEST_CONTROL_SUPPORT==ENABLED && TCP_FAST_RETRANSMIT_THRES==3,"Reviewed congestion profile");
 if(argc==2){TcpQueueItem q;memset(&socket_state,0,sizeof socket_state);q.length=1;socket_state.retransmitQueue=&q;socket_state.smss=1;tcpFastRetransmit(&socket_state);return 77;}(void)argv;
 for(uint32_t bits=0;bits<65536;bits++)for(unsigned k=0;k<6;k++)check(bits,k);
 aliases();
 Socket partial;partial.retransmitQueue=NULL;partial.smss=UINT16_MAX;partial.sndNxt=0;partial.sndUna=UINT32_MAX;tcpFastRetransmit(&partial);assert(partial.recover==UINT32_MAX && partial.congestState==TCP_CONGEST_STATE_RECOVERY);calls++;
 Socket full_socket;TcpHeader full_header;full_socket.recover=0;full_socket.ssthresh=UINT32_MAX;full_header.ackNum=1;tcpFastRecovery(&full_socket,&full_header,UINT32_MAX);assert(full_socket.cwnd==UINT32_MAX && full_socket.congestState==TCP_CONGEST_STATE_IDLE);calls++;
 tcpFastLossRecovery(&full_socket,&full_header);assert(full_socket.congestState==TCP_CONGEST_STATE_IDLE);calls++;
 static const TcpHeader readonly_partial={.ackNum=0};partial.recover=0;partial.cwnd=0;partial.smss=1;tcpFastRecovery(&partial,&readonly_partial,0);assert(partial.cwnd==0 && partial.congestState==TCP_CONGEST_STATE_RECOVERY);calls++;
 Socket loss;loss.recover=0;loss.retransmitQueue=NULL;tcpFastLossRecovery(&loss,&readonly_partial);assert(loss.congestState==TCP_CONGEST_STATE_LOSS_RECOVERY);calls++;
 printf("actual_calls=%lu; fullwidth arithmetic,all16bit MSS,packed offsets0/1/3,1024 union-overlay aliases,partial/readonly inputs and complete frames passed\n",calls);
}
''');native_unit=w/'tcp_misc.c';original=(r/'core/tcp_misc.c').read_text();f=next(x for x in inventory.definitions(original) if x['name']=='tcpReadTxBuffer');native_unit.write_text(original[:f['start']]+f['signature']+';'+original[f['end']:])
a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];a[-1]='core/tcp_misc.c';old=subprocess.check_output(a,cwd=r).decode();a[-1]=str(native_unit);new=subprocess.check_output(a,cwd=r).decode()
for fn in ['tcpFastRetransmit','tcpFastRecovery','tcpFastLossRecovery','tcpRetransmitSegment']:
 f=next(x for x in inventory.definitions(old) if x['name']==fn);g=next(x for x in inventory.definitions(new) if x['name']==fn);assert v.verify.tokens(old[f['start']:f['end']])==v.verify.tokens(new[g['start']:g['end']])
v.write_json(w/'native-view.json',{'selected_function_preprocessed_tokens_identical':['tcpFastRetransmit','tcpFastRecovery','tcpFastLossRecovery','tcpRetransmitSegment'],'omitted_definition':'tcpReadTxBuffer','typed_traps':['ipAllocBuffer','netBufferAt','netBufferSetLength','netBufferFree','tcpReadTxBuffer','ipCalcUpperLayerChecksumEx','ipSendDatagram'],'reason':'All trapped callees follow the independently excluded allocation branch. No proof of the active transmit chain.'})
extra={src,control,native_unit,pathlib.Path(__file__),run/'run-inputs.json',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=[str(native_unit),'core/net_misc.c','../Common/cpu_endian.c','-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');text=(w/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m
 a=[str(w/'control'),'allocation-control'];v.write_json(w/'allocation-control.json',a);(w/'allocation-control.txt').write_text(shlex.join(a)+'\n');test=subprocess.run(a,cwd=r,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,timeout=30);(w/'allocation-control.log').write_text(test.stdout);assert test.returncode==-6 and 'excluded callee: ipAllocBuffer' in test.stdout
 v.write_json(w/'result.json',{'actual_calls':int(m[1]),'allocation_trap_control':test.returncode,'scope':'Original three recovery bodies and actual empty-queue retransmission helper. Scalar arithmetic/bit-sign oracles, full object frames, 1024 GCC union-overlay aliases. Active transmission callees trapped; tcpReadTxBuffer definition omitted only in native view.'});print(text,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
