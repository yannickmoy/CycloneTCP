"""Original Modbus/TLS units: state, readiness, flag and frame sweeps."""
import argparse,pathlib,json,sys,shlex,re,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);a=p.parse_args();run=a.run.resolve();w=a.out.resolve();w.mkdir();profile=run/'modbus__modbus_server_misc.c';src=w/'test.c';src.write_text(r'''
#include "modbus/modbus_server.h"
#include "modbus/modbus_server_misc.h"
#include <assert.h>
#include <string.h>
#include <stdio.h>
#include <stdint.h>
_Static_assert(MODBUS_SERVER_TLS_SUPPORT==ENABLED && DTLS_SUPPORT==DISABLED,"recorded profile");
_Static_assert(sizeof(ModbusConnectionState)==4 && sizeof(TlsTransportProtocol)==4,"recorded widths");
static unsigned long cases;
static Socket socket;
static void check(uint32_t state,uint32_t protocol,size_t pos,size_t len,size_t rx,uint32_t flags,int secure){
 ModbusClientConnection c,before;TlsContext t,tbefore;SocketEventDesc e,want;
 memset(&c,0xA5,sizeof c);memset(&t,0xC3,sizeof t);memset(&e,0x5A,sizeof e);
 c.state=(ModbusConnectionState)state;c.tlsContext=secure?&t:NULL;c.socket=flags&1?&socket:NULL;t.transportProtocol=(TlsTransportProtocol)protocol;t.txBufferPos=pos;t.txBufferLen=len;t.rxBufferLen=rx;e.eventFlags=flags;memcpy(&before,&c,sizeof c);memcpy(&tbefore,&t,sizeof t);memcpy(&want,&e,sizeof e);
 if(state>=1 && state<=6){
  if(state==2 && secure && rx){want.eventFlags|=SOCKET_EVENT_RX_READY;}
  else{want.socket=c.socket;want.eventMask=state==1?(secure && (protocol==TLS_TRANSPORT_PROTOCOL_STREAM || protocol==TLS_TRANSPORT_PROTOCOL_EAP) && pos<len?SOCKET_EVENT_TX_READY:SOCKET_EVENT_RX_READY):state==2?SOCKET_EVENT_RX_READY:state<=4?SOCKET_EVENT_TX_READY:state==5?SOCKET_EVENT_TX_SHUTDOWN:SOCKET_EVENT_RX_SHUTDOWN;}
 }
 modbusServerRegisterConnectionEvents(&c,&e);assert(!memcmp(&c,&before,sizeof c));assert(!memcmp(&t,&tbefore,sizeof t));assert(!memcmp(&e,&want,sizeof e));cases++;
 if(state==0 || state>=7){modbusServerRegisterConnectionEvents(&c,NULL);assert(!memcmp(&c,&before,sizeof c));cases++;}
}
int main(void){
 const size_t p[]={0,1,SIZE_MAX,0,SIZE_MAX},l[]={0,0,SIZE_MAX,SIZE_MAX,0};
 for(uint32_t x=0;x<65536;x++){
  uint32_t f=x*65537U;check(x,0,0,0,0,f,0);check(x<<16,0,0,0,0,f,0);check(0x80000000U|x,0,0,0,0,f,0);check(0xffff0000U|x,0,0,0,0,f,0);
  for(unsigned j=0;j<5;j++){check(1,x,p[j],l[j],0,f,1);check(1,0x80000000U|x,p[j],l[j],0,f,1);check(1,TLS_TRANSPORT_PROTOCOL_EAP,p[j],l[j],0,f,1);}
  check(2,0,0,0,0,f,1);check(2,0,0,0,1,f,1);check(2,0,0,0,SIZE_MAX,f,1);
 }
 static const TlsContext tx={.transportProtocol=TLS_TRANSPORT_PROTOCOL_STREAM,.txBufferPos=0,.txBufferLen=SIZE_MAX},rx={.rxBufferLen=SIZE_MAX};static const ModbusClientConnection c1={.state=1,.tlsContext=(TlsContext*)&tx,.socket=&socket},c2={.state=2,.tlsContext=(TlsContext*)&rx};SocketEventDesc e={0};modbusServerRegisterConnectionEvents((ModbusClientConnection*)&c1,&e);assert(e.socket==&socket && e.eventMask==SOCKET_EVENT_TX_READY);e.eventFlags=UINT32_MAX;modbusServerRegisterConnectionEvents((ModbusClientConnection*)&c2,&e);assert(e.eventFlags==UINT32_MAX);cases+=2;
 printf("ORIGINAL_REGISTER_EVENTS cases=%lu whole_connection_tls_descriptor_frames=checked readonly_paths=2\n",cases);return 0;
}
''')
extra={pathlib.Path(__file__),src,run/'run-inputs.json',profile/'native-command.txt',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 cmd=shlex.split((profile/'native-command.txt').read_text());cmd.remove('-fsyntax-only');cmd[-1]=str(src);cmd+=['modbus/modbus_server_misc.c',str(r.parent/'CycloneSSL/tls/tls.c'),'-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(w/'test')];v.command_run(cmd,w,'compile',120);v.command_run([str(w/'test')],w,'run',120);log=(w/'run.log').read_text();n=int(re.search(r'cases=(\d+)',log)[1]);v.write_json(w/'result.json',{'passed':True,'source_cases':n,'qualification':'Original complete Modbus misc and TLS units, O1 no inlining ASan/UBSan. No selected helper or backend replacements. All native storage initialized; formal partial-initialization callers separate.'});print(log,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
