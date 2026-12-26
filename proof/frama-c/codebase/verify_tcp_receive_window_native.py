"""ASan/UBSan checks of receive-window arithmetic in the independently proved no-send scope."""
import argparse,pathlib,json,sys,shlex,subprocess,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'core__net.c';src=profile/'native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include "core/tcp_misc.h"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
_Static_assert(sizeof(size_t)==8 && sizeof(uint32_t)==4 && TCP_TRACE_LEVEL==0,"Reviewed profile");
static Socket state,expected;
static unsigned long calls,excluded;
error_t __wrap_tcpSendSegment(Socket *socket,uint8_t flags,uint32_t seq,uint32_t ack,size_t length,bool_t add){(void)socket;(void)flags;(void)seq;(void)ack;(void)length;(void)add;fputs("forbidden send reached\n",stderr);abort();}
static void check(size_t capacity,uint32_t used,uint32_t current,uint16_t rmss){
 uint32_t next=(uint32_t)(capacity-(uint64_t)used);
 uint64_t threshold=rmss<capacity/2?rmss:capacity/2;
 if(next>=threshold && current<threshold){excluded++;return;}
 memset(&state,0x39,sizeof state);state.rxBufferSize=capacity;state.rcvUser=used;state.rcvWnd=current;state.rmss=rmss;memcpy(&expected,&state,sizeof state);
 if(next>=threshold)expected.rcvWnd=next;
 tcpUpdateReceiveWindow(&state);calls++;assert(!memcmp(&state,&expected,sizeof state));
}
int main(int argc,char **argv){
 if(argc==2 && !strcmp(argv[1],"send-control")){state.rxBufferSize=100;state.rcvUser=0;state.rcvWnd=0;state.rmss=10;tcpUpdateReceiveWindow(&state);return 77;}
 const uint16_t thresholds[]={0,1,32768,UINT16_MAX};
 for(uint32_t bits=0;bits<65536;bits++)for(unsigned k=0;k<8;k++)for(unsigned m=0;m<4;m++){
  uint32_t pattern=bits*65537U;
  uint64_t sizes[]={0,1,pattern,(uint64_t)pattern+UINT64_C(4294967296),((uint64_t)pattern<<32)|~pattern,SIZE_MAX,SIZE_MAX-pattern,((uint64_t)pattern<<32)|pattern};
  check(sizes[k],~pattern,pattern,thresholds[m]);
 }
 const uint64_t sizes[]={0,1,2,65534,65535,65536,UINT32_MAX,UINT64_C(4294967296),UINT64_C(4294967297),UINT64_C(9223372036854775807),UINT64_C(9223372036854775808),SIZE_MAX};
 const uint32_t edges[]={0,1,2,32767,32768,65534,65535,65536,UINT32_C(2147483647),UINT32_C(2147483648),UINT32_MAX};
 for(unsigned a=0;a<12;a++)for(unsigned u=0;u<11;u++)for(unsigned c=0;c<11;c++)for(unsigned m=0;m<4;m++)check(sizes[a],edges[u],edges[c],thresholds[m]);
 static const Socket readonly={.rxBufferSize=100,.rcvUser=95,.rcvWnd=0,.rmss=10};tcpUpdateReceiveWindow((Socket *)&readonly);calls++;
 printf("actual_calls=%lu; excluded_send_cases=%lu; fullwidth capacity/window patterns, uint64-to-uint32 wrap, threshold boundaries, readonly inactive storage and complete frames passed\n",calls,excluded);
 assert(calls>2000000 && excluded>0);
}
''');native_unit=w/'tcp_misc.c';original=(r/'core/tcp_misc.c').read_text();f=next(x for x in inventory.definitions(original) if x['name']=='tcpSendSegment');native_unit.write_text(original[:f['start']]+f['signature']+';'+original[f['end']:])
a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];a[-1]='core/tcp_misc.c';old=subprocess.check_output(a,cwd=r).decode();a[-1]=str(native_unit);new=subprocess.check_output(a,cwd=r).decode()
def selected(s):
 f=next(x for x in inventory.definitions(s) if x['name']=='tcpUpdateReceiveWindow');return v.verify.tokens(s[f['start']:f['end']])
assert selected(old)==selected(new);v.write_json(w/'native-view.json',{'selected_function_preprocessed_tokens_identical':True,'omitted_definition':'tcpSendSegment','reason':'The independently excluded callee is intercepted by an aborting native test trap; all other source definitions are retained.'})
extra={src,control,native_unit,pathlib.Path(__file__),run/'run-inputs.json',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=[str(native_unit),'-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-Wl,--wrap=tcpSendSegment','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');text=(w/'run.log').read_text();m=re.search(r'actual_calls=(\d+); excluded_send_cases=(\d+);',text);assert m
 a=[str(w/'control'),'send-control'];v.write_json(w/'send-control.json',a);(w/'send-control.txt').write_text(shlex.join(a)+'\n');test=subprocess.run(a,cwd=r,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,timeout=30);(w/'send-control.log').write_text(test.stdout);assert test.returncode==-6 and 'forbidden send reached' in test.stdout
 v.write_json(w/'result.json',{'actual_calls':int(m[1]),'excluded_send_cases':int(m[2]),'send_trap_negative_control_returncode':test.returncode,'scope':'Original receive-window body in no-send domain only. Linker wraps tcpSendSegment with an aborting trap; independently checked unreachable-send assertion is required for composition. Native checks preserve full size_t capacity/uint32 state domains and do not claim the send path.'});print(text,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
