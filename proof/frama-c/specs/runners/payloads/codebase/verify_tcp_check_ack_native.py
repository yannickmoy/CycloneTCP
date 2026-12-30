"""ASan/UBSan original missing/old-ACK returns, actual keepalive stores and excluded-path traps."""
import argparse,pathlib,json,sys,shlex,re,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'core__net.c';src=profile/'native-command.txt';control=w/'control.c';original=(r/'core/tcp_misc.c').read_text();names=['tcpSendSegment','tcpIsDuplicateAck','tcpUpdateSendWindow','tcpComputeRto','tcpUpdateRetransmitQueue','tcpFastRetransmit','tcpFastRecovery','tcpFastLossRecovery','tcpUpdateEvents'];defs=[x for x in inventory.definitions(original) if x['name'] in names];assert len(defs)==len(names);native_text=original
for f in sorted(defs,key=lambda x:x['start'],reverse=True):native_text=native_text[:f['start']]+f['signature']+';'+native_text[f['end']:]
native_unit=w/'tcp_misc.c';native_unit.write_text(native_text);traps='\n'.join(f['signature']+' { trap("'+f['name']+'"); }' for f in defs)
control.write_text(r'''#include "core/net.h"
#include "core/tcp_misc.h"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
_Static_assert(sizeof(size_t)==8 && sizeof(TcpHeader)==20 && TCP_KEEP_ALIVE_SUPPORT==ENABLED && TCP_TRACE_LEVEL==0,"Reviewed profile");
_Noreturn static void trap(const char *name){fprintf(stderr,"excluded callee: %s\n",name);abort();}
/*TRAPS*/
static Socket socket_state,socket_expected;
struct __attribute__((packed)) Plus1 {uint8_t lead[1];TcpHeader header;};
struct __attribute__((packed)) Plus3 {uint8_t lead[3];TcpHeader header;};
static struct {TcpHeader zero;struct Plus1 one;struct Plus3 three;uint8_t guard[4];} packets,expected_packets;
static unsigned long calls,missing,old_calls,reset_calls;
static void check(uint32_t bits,unsigned variant,unsigned align){
 memset(&socket_state,0x39,sizeof socket_state);memset(&packets,0x75,sizeof packets);TcpHeader *h=align==0?&packets.zero:align==1?&packets.one.header:&packets.three.header;uint32_t x=bits*65537U;
 h->flags=(bits&63U);if(variant<2)h->flags&=~TCP_FLAG_ACK;else h->flags|=TCP_FLAG_ACK;
 socket_state.keepAliveEnabled=(bits&3)==0?0:(bits&3)==1?1:(bits&3)==2?-1:(int32_t)x;socket_state.sndUna=x;socket_state.keepAliveProbeCount=~x;
 h->ackNum=x+(variant&1?UINT32_MAX:(UINT32_C(0x80000000)|((bits*32769U)&UINT32_C(0x7fffffff))));
 memcpy(&socket_expected,&socket_state,sizeof socket_state);memcpy(&expected_packets,&packets,sizeof packets);bool_t ack=(h->flags&TCP_FLAG_ACK)!=0;
 if(ack && socket_state.keepAliveEnabled){socket_expected.keepAliveProbeCount=0;reset_calls++;}
 Socket *input=variant==0?NULL:&socket_state;size_t length=variant&1?SIZE_MAX:((uint64_t)x<<32)|~x;error_t e=tcpCheckAck(input,h,length);assert(e==(ack?NO_ERROR:ERROR_FAILURE));assert(!memcmp(&socket_state,&socket_expected,sizeof socket_state) && !memcmp(&packets,&expected_packets,sizeof packets));calls++;if(ack)old_calls++;else missing++;
}
int main(int argc,char **argv){
 if(argc==2){memset(&socket_state,0,sizeof socket_state);memset(&packets,0,sizeof packets);socket_state.keepAliveEnabled=1;socket_state.keepAliveProbeCount=42;socket_state.sndWnd=1;packets.zero.flags=TCP_FLAG_ACK;packets.zero.ackNum=!strcmp(argv[1],"send")?1:0;tcpCheckAck(&socket_state,&packets.zero,0);return 77;}
 for(uint32_t bits=0;bits<65536;bits++)for(unsigned variant=0;variant<4;variant++)for(unsigned align=0;align<3;align++)check(bits,variant,align);
 TcpHeader partial;partial.flags=0;assert(tcpCheckAck(NULL,&partial,SIZE_MAX)==ERROR_FAILURE);calls++;missing++;
 Socket enabled;enabled.keepAliveEnabled=-1;enabled.sndUna=1;partial.flags=TCP_FLAG_ACK;partial.ackNum=0;assert(tcpCheckAck(&enabled,&partial,0)==NO_ERROR && enabled.keepAliveProbeCount==0);calls++;old_calls++;reset_calls++;
 static const Socket readonly={.keepAliveEnabled=0,.sndUna=UINT32_MAX};static const TcpHeader readonly_header={.flags=TCP_FLAG_ACK,.ackNum=UINT32_MAX-1};assert(tcpCheckAck((Socket *)&readonly,&readonly_header,SIZE_MAX)==NO_ERROR);calls++;old_calls++;
 printf("actual_calls=%lu; missing_ack_calls=%lu; old_ack_calls=%lu; keepalive_reset_calls=%lu; fullwidth seq/length/keepalive flags,all6bit header flags,packed offsets0/1/3,partial/readonly/NULL inputs and complete frames passed\n",calls,missing,old_calls,reset_calls);
}
'''.replace('/*TRAPS*/',traps))
a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];a[-1]='core/tcp_misc.c';old=subprocess.check_output(a,cwd=r).decode();a[-1]=str(native_unit);new=subprocess.check_output(a,cwd=r).decode();f=next(x for x in inventory.definitions(old) if x['name']=='tcpCheckAck');g=next(x for x in inventory.definitions(new) if x['name']=='tcpCheckAck');assert v.verify.tokens(old[f['start']:f['end']])==v.verify.tokens(new[g['start']:g['end']]);v.write_json(w/'native-view.json',{'selected_function_preprocessed_tokens_identical':['tcpCheckAck'],'omitted_definitions':names,'typed_traps':names,'reason':'All nine callees occur beyond the early-return scope; keepalive stores remain actual source.'})
extra={src,control,native_unit,pathlib.Path(__file__),run/'run-inputs.json',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=[str(native_unit),'-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');text=(w/'run.log').read_text();counts={key:int(value) for key,value in re.findall(r'(actual_calls|missing_ack_calls|old_ack_calls|keepalive_reset_calls)=(\d+);',text)};assert counts['actual_calls']==counts['missing_ack_calls']+counts['old_ack_calls'];controls={}
 for mode,fn in [('send','tcpSendSegment'),('update','tcpIsDuplicateAck')]:
  a=[str(w/'control'),mode];v.write_json(w/(mode+'-control.json'),a);(w/(mode+'-control.txt')).write_text(shlex.join(a)+'\n');test=subprocess.run(a,cwd=r,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,timeout=30);(w/(mode+'-control.log')).write_text(test.stdout);assert test.returncode==-6 and 'excluded callee: '+fn in test.stdout;controls[mode]=test.returncode
 v.write_json(w/'result.json',{**counts,'trap_controls':controls,'scope':'Original TCP ACK-check body, enabled keepalive. Missing ACK or signed-old ACK, narrow nonoverlap of counter write and input ACK. Nine excluded callees omitted/trapped; no active-chain claim.'});print(text,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
