"""Exercise original WebSocket and SDK TLS buffer-readiness implementations."""
import argparse,pathlib,json,sys,shlex
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'web_socket__web_socket.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "web_socket/web_socket.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#if WEB_SOCKET_TLS_SUPPORT != ENABLED || DTLS_SUPPORT != DISABLED
#error This test covers TLS enabled / DTLS disabled
#endif
_Static_assert(sizeof(size_t)==8,"Reviewed 64-bit size_t");
int main(void){
 unsigned long calls=0,helperCalls=0;WebSocket ws,savedWs;TlsContext tls,savedTls;
 memset(&ws,0xA7,sizeof ws);memset(&tls,0xD5,sizeof tls);ws.tlsContext=&tls;
 for(unsigned high=0;high<3;high++)for(unsigned low=0;low<65536;low++){
  tls.rxBufferLen=(size_t)low | (high==1 ? (size_t)1<<32 : high==2 ? (SIZE_MAX & ~(size_t)65535) : 0);
  memcpy(&savedWs,&ws,sizeof ws);memcpy(&savedTls,&tls,sizeof tls);
  assert(webSocketIsRxReady(&ws)==(tls.rxBufferLen>0 ? TRUE:FALSE));calls++;
  assert(tlsIsRxReady(&tls)==(tls.rxBufferLen>0 ? TRUE:FALSE));helperCalls++;
  assert(memcmp(&ws,&savedWs,sizeof ws)==0);assert(memcmp(&tls,&savedTls,sizeof tls)==0);
 }
 for(unsigned pattern=0;pattern<256;pattern++){
  memset(&ws,pattern,sizeof ws);ws.tlsContext=NULL;memcpy(&savedWs,&ws,sizeof ws);
  assert(webSocketIsRxReady(&ws)==FALSE);calls++;assert(memcmp(&ws,&savedWs,sizeof ws)==0);
 }
 WebSocket partial;TlsContext partialTls;partial.tlsContext=&partialTls;
 partialTls.rxBufferLen=0;assert(webSocketIsRxReady(&partial)==FALSE);calls++;
 partialTls.rxBufferLen=SIZE_MAX;assert(webSocketIsRxReady(&partial)==TRUE);calls++;
 static const TlsContext readonlyTls={.rxBufferLen=SIZE_MAX};
 static const WebSocket readonlyWs={.tlsContext=(TlsContext *)&readonlyTls};
 assert(webSocketIsRxReady((WebSocket *)&readonlyWs)==TRUE);calls++;
 assert(tlsIsRxReady(NULL)==FALSE);helperCalls++;
 assert(calls==196867UL && helperCalls==196609UL);
 printf("actual_calls=%lu; helper_calls=%lu; full frames, full low16 counts at three size_t high patterns, NULL TLS pointers, minimally initialized and actual read-only contexts passed\n",calls,helperCalls);
}
''')
helper=r.parent/'CycloneSSL/tls/tls.c';extra={native,control,helper,profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=[str(helper),'-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after
v.write_json(out/'result.json',{'inputs_unchanged':True,'actual_calls':196867,'helper_calls':196609,'scope':'Original WebSocket and full original SDK tls.c linked without replacement stubs. All 65536 low16 counts with three size_t high parts; full context frames. All256 uniform patterns with NULL TLS; two minimally initialized contexts and one actual read-only context; direct helper NULL. TLS enabled, DTLS disabled. ASan/UBSan finite controls, not exhaustive size_t domain.'});print((out/'run.log').read_text())
