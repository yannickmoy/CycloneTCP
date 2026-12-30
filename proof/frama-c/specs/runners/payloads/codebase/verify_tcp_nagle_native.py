"""ASan/UBSan original no-transmission Nagle paths and actual event helper, with an excluded-send trap."""
import argparse,pathlib,json,sys,shlex,re,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'core__net.c';src=profile/'native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include "core/tcp_misc.h"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
_Static_assert(sizeof(size_t)==8 && sizeof(uint_t)==4 && TCP_CONGEST_CONTROL_SUPPORT==ENABLED && TCP_TRACE_LEVEL==0,"Reviewed profile");
error_t tcpSendSegment(Socket *socket,uint8_t flags,uint32_t seq,uint32_t ack,size_t length,bool_t add){(void)socket;(void)flags;(void)seq;(void)ack;(void)length;(void)add;fputs("excluded send reached\n",stderr);abort();}
static Socket s,expected;static NetInterface iface,expected_iface;static TcpSynQueueItem opaque;static unsigned long calls,excluded,queued,empty;
static void check(uint32_t bits,unsigned pattern,unsigned mode){
 memset(&s,0x39,sizeof s);memset(&iface,0x75,sizeof iface);uint32_t x=bits*65537U;
 const uint64_t capacities[]={0,1,x,(uint64_t)x+UINT64_C(4294967296),SIZE_MAX,((uint64_t)x<<32)|~x,UINT32_MAX,(uint64_t)UINT32_MAX+1};
 s.sndWnd=pattern%3==0?0:pattern%3==1?x:UINT32_MAX;s.txBufferSize=capacities[pattern];s.cwnd=pattern&1?~x:x;
 uint64_t limit=s.sndWnd;if(limit>s.txBufferSize)limit=s.txBufferSize;if(limit>s.cwnd)limit=s.cwnd;
 s.sndUser=mode==0?0:mode==1?UINT32_MAX:x;s.sndUna=0;s.sndNxt=mode==1?(uint32_t)limit+(bits<<15):~x;
 uint32_t usable=(uint32_t)limit-s.sndNxt;if(s.sndUser!=0 && usable!=0 && usable<UINT32_C(0x80000000)){excluded++;return;}
 s.state=(TcpState)(pattern&1?x:bits);s.eventMask=0;s.rcvUser=~x;s.synQueue=pattern&1?&opaque:NULL;s.interface=pattern&2?&iface:NULL;iface.linkState=(int32_t)x;s.userEvent=(OsEvent *)&iface.linkState;
 memcpy(&expected,&s,sizeof s);memcpy(&expected_iface,&iface,sizeof iface);expected.eventFlags=0;
 error_t e=tcpNagleAlgo(&s,x);assert(e==NO_ERROR && !memcmp(&s,&expected,sizeof s) && !memcmp(&iface,&expected_iface,sizeof iface));calls++;if(s.sndUser)queued++;else empty++;
}
int main(int argc,char **argv){
 if(argc==2){(void)argv;memset(&s,0,sizeof s);s.state=TCP_STATE_CLOSED;s.sndWnd=1;s.cwnd=1;s.txBufferSize=1;s.sndUser=1;s.smss=1;tcpNagleAlgo(&s,SOCKET_FLAG_NO_DELAY);return 77;}
 for(uint32_t bits=0;bits<65536;bits++)for(unsigned pattern=0;pattern<8;pattern++)for(unsigned mode=0;mode<3;mode++)check(bits,pattern,mode);
 Socket partial;partial.state=TCP_STATE_CLOSED;partial.eventMask=0;partial.interface=NULL;partial.sndWnd=0;partial.cwnd=0;partial.txBufferSize=0;partial.sndUser=0;partial.sndNxt=UINT32_MAX;partial.sndUna=0;assert(tcpNagleAlgo(&partial,UINT32_MAX)==NO_ERROR && partial.eventFlags==0);calls++;empty++;
 partial.sndUser=UINT32_MAX;partial.sndNxt=UINT32_C(0x80000000);assert(tcpNagleAlgo(&partial,0)==NO_ERROR && partial.eventFlags==0);calls++;queued++;
 static const NetInterface readonly={.linkState=-1};partial.interface=(NetInterface *)&readonly;partial.userEvent=(OsEvent *)&readonly.linkState;assert(tcpNagleAlgo(&partial,SOCKET_FLAG_DELAY)==NO_ERROR && partial.eventFlags==0 && readonly.linkState==-1);calls++;queued++;
 printf("actual_calls=%lu; queued_calls=%lu; empty_calls=%lu; excluded_send_cases=%lu; fullwidth fields,wraparound windows,all flag bits,partial/readonly inputs and complete frames passed\n",calls,queued,empty,excluded);
}
''');native_unit=w/'tcp_misc.c';original=(r/'core/tcp_misc.c').read_text();f=next(x for x in inventory.definitions(original) if x['name']=='tcpSendSegment');native_unit.write_text(original[:f['start']]+f['signature']+';'+original[f['end']:])
a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];a[-1]='core/tcp_misc.c';old=subprocess.check_output(a,cwd=r).decode();a[-1]=str(native_unit);new=subprocess.check_output(a,cwd=r).decode()
for fn in ['tcpNagleAlgo','tcpUpdateEvents']:
 f=next(x for x in inventory.definitions(old) if x['name']==fn);g=next(x for x in inventory.definitions(new) if x['name']==fn);assert v.verify.tokens(old[f['start']:f['end']])==v.verify.tokens(new[g['start']:g['end']])
v.write_json(w/'native-view.json',{'selected_function_preprocessed_tokens_identical':['tcpNagleAlgo','tcpUpdateEvents'],'omitted_definition':'tcpSendSegment','typed_traps':['tcpSendSegment'],'reason':'Only independently excluded send path trapped; actual event helper and no-RTOS backend retained.'})
extra={src,control,native_unit,pathlib.Path(__file__),run/'run-inputs.json',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=[str(native_unit),'../Common/os_port_none.c','-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');text=(w/'run.log').read_text();counts={key:int(value) for key,value in re.findall(r'(actual_calls|queued_calls|empty_calls|excluded_send_cases)=(\d+);',text)};assert counts['actual_calls']==counts['queued_calls']+counts['empty_calls']
 a=[str(w/'control'),'send-control'];v.write_json(w/'send-control.json',a);(w/'send-control.txt').write_text(shlex.join(a)+'\n');test=subprocess.run(a,cwd=r,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,timeout=30);(w/'send-control.log').write_text(test.stdout);assert test.returncode==-6 and 'excluded send reached' in test.stdout
 v.write_json(w/'result.json',{**counts,'send_trap_control':test.returncode,'scope':'Original Nagle/event bodies. Zero mask and empty queue or nonpositive usable window; only tcpSendSegment omitted/trapped. Native bit-sign predicate mirrors the exact C scope, not an RFC-level theorem.'});print(text,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
