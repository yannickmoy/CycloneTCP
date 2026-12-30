"""ASan/UBSan TCP sequence acceptability with a modular bit-sign oracle."""
import argparse,pathlib,json,sys,shlex,subprocess,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'core__net.c';src=profile/'native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include "core/tcp_misc.h"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
_Static_assert(sizeof(size_t)==8 && sizeof(uint32_t)==4 && sizeof(TcpHeader)==20 && _Alignof(TcpHeader)==1 && TCP_TRACE_LEVEL==0,"Reviewed profile");
static Socket socket_state,socket_expected;
static unsigned long calls;
error_t __wrap_tcpSendSegment(Socket *socket,uint8_t flags,uint32_t seq,uint32_t ack,size_t length,bool_t add){(void)socket;(void)flags;(void)seq;(void)ack;(void)length;(void)add;fputs("forbidden send reached\n",stderr);abort();}
static int inside(uint32_t point,uint32_t base,uint32_t window){uint32_t upper=base+window;return ((point-base)&UINT32_C(0x80000000))==0 && ((point-upper)&UINT32_C(0x80000000))!=0;}
static int acceptable(uint32_t seq,uint32_t base,uint32_t window,uint64_t length){if(window==0)return length==0 && seq==base;if(inside(seq,base,window))return 1;return length!=0 && inside(seq+(uint32_t)length-1U,base,window);}
static void check(uint32_t base,uint32_t window,uint32_t seq,size_t length,unsigned flags,unsigned slot){
 union {unsigned char bytes[sizeof(TcpHeader)+3];TcpHeader zero;struct __attribute__((packed)){unsigned char pad;TcpHeader h;} one;struct __attribute__((packed)){unsigned char pad[3];TcpHeader h;} three;} storage;
 TcpHeader *segment=slot==0?&storage.zero:slot==1?&storage.one.h:&storage.three.h;unsigned char expected[sizeof storage];int ok=acceptable(seq,base,window,length);memset(&storage,0xa5,sizeof storage);segment->seqNum=seq;segment->flags=(uint8_t)(ok?flags:(flags|TCP_FLAG_RST));memcpy(expected,&storage,sizeof storage);
 socket_state.rcvWnd=window;socket_state.rcvNxt=base;memcpy(&socket_expected,&socket_state,sizeof socket_state);
 assert(tcpCheckSeqNum(&socket_state,segment,length)==(ok?NO_ERROR:ERROR_FAILURE));calls++;assert(!memcmp(&storage,expected,sizeof storage) && !memcmp(&socket_state,&socket_expected,sizeof socket_state));
}
int main(int argc,char **argv){
 if(argc==2){TcpHeader segment;socket_state.rcvWnd=0;socket_state.rcvNxt=0;socket_state.sndNxt=0;segment.flags=0;tcpCheckSeqNum(&socket_state,&segment,1);return 77;}(void)argv;
 memset(&socket_state,0x39,sizeof socket_state);unsigned slots[]={0,1,3};
 for(uint32_t bits=0;bits<65536;bits++){
  uint32_t base=bits*65537U;uint32_t windows[]={0,1,base,~base,UINT32_C(2147483647),UINT32_C(2147483648),UINT32_MAX,2};
  for(unsigned k=0;k<8;k++){uint32_t window=windows[k];uint32_t seqs[]={base,base-1U,base+window,base+UINT32_C(2147483648)};uint64_t lengths[]={0,1,UINT32_MAX,UINT64_C(4294967296),SIZE_MAX,((uint64_t)base<<32)|base,~(((uint64_t)base<<32)|base),window};for(unsigned j=0;j<4;j++)check(base,window,seqs[j],lengths[(bits+k+j)%8],bits,slots[(bits+k+j)%3]);}
 }
 const uint32_t edges[]={0,1,2,65535,UINT32_C(2147483647),UINT32_C(2147483648),UINT32_MAX-1,UINT32_MAX};
 const size_t lengths[]={0,1,2,UINT32_MAX,UINT64_C(4294967296),UINT64_C(4294967297),UINT64_C(9223372036854775807),SIZE_MAX};
 for(unsigned a=0;a<8;a++)for(unsigned w=0;w<8;w++)for(unsigned s=0;s<8;s++)for(unsigned n=0;n<8;n++)check(edges[a],edges[w],edges[s],lengths[n],a+w+s+n,slots[(a+w+s+n)%3]);
 static const Socket readonly_equal={.rcvWnd=0,.rcvNxt=UINT32_MAX},readonly_zero={.rcvWnd=0};static const TcpHeader readonly_match={.seqNum=UINT32_MAX},readonly_reset={.flags=TCP_FLAG_RST};
 assert(tcpCheckSeqNum((Socket *)&readonly_equal,&readonly_match,0)==NO_ERROR);calls++;
 assert(tcpCheckSeqNum((Socket *)&readonly_zero,&readonly_reset,SIZE_MAX)==ERROR_FAILURE);calls++;
 Socket zero;TcpHeader reset;zero.rcvWnd=0;reset.flags=TCP_FLAG_RST;assert(tcpCheckSeqNum(&zero,&reset,SIZE_MAX)==ERROR_FAILURE);calls++;
 Socket equal;TcpHeader match;equal.rcvWnd=0;equal.rcvNxt=UINT32_MAX;match.seqNum=UINT32_MAX;assert(tcpCheckSeqNum(&equal,&match,0)==NO_ERROR);calls++;
 assert(calls==2101252UL);printf("actual_calls=%lu; bit-sign modular oracle, fullwidth length/window/sequence patterns, packed offsets0/1/3, readonly and partial inputs, complete frames passed\n",calls);
}
''');native_unit=w/'tcp_misc.c';original=(r/'core/tcp_misc.c').read_text();f=next(x for x in inventory.definitions(original) if x['name']=='tcpSendSegment');native_unit.write_text(original[:f['start']]+f['signature']+';'+original[f['end']:])
a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];a[-1]='core/tcp_misc.c';old=subprocess.check_output(a,cwd=r).decode();a[-1]=str(native_unit);new=subprocess.check_output(a,cwd=r).decode()
for fn in ['tcpCheckSeqNum']:
 f=next(x for x in inventory.definitions(old) if x['name']==fn);g=next(x for x in inventory.definitions(new) if x['name']==fn);assert v.verify.tokens(old[f['start']:f['end']])==v.verify.tokens(new[g['start']:g['end']])
v.write_json(w/'native-view.json',{'selected_function_preprocessed_tokens_identical':['tcpCheckSeqNum'],'omitted_definition':'tcpSendSegment','reason':'The independently excluded callee is intercepted by an aborting native test trap; all other source definitions are retained.'})
extra={src,control,native_unit,pathlib.Path(__file__),run/'run-inputs.json',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=[str(native_unit),'-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-Wl,--wrap=tcpSendSegment','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');text=(w/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m;controls={}
 for mode in ['send-control']:
  a=[str(w/'control'),mode];v.write_json(w/(mode+'.json'),a);(w/(mode+'.txt')).write_text(shlex.join(a)+'\n');test=subprocess.run(a,cwd=r,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,timeout=30);(w/(mode+'.log')).write_text(test.stdout);assert test.returncode==-6 and 'forbidden send reached' in test.stdout;controls[mode]=test.returncode
 v.write_json(w/'result.json',{'actual_calls':int(m[1]),'send_trap_negative_controls':controls,'scope':'Original TCP sequence check in the no-send domain. Independent unsigned bit-sign oracle matches this C acceptance predicate, not an RFC-level theorem. Send implementation omitted and its declaration wrapped by an aborting trap; a send-triggering control reaches it. No actual transmission claim.'});print(text,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
