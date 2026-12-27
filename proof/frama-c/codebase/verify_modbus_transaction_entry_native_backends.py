"""Original transaction and stack units: resource-free states, timing wrap patterns and complete frames."""
import argparse,pathlib,json,sys,shlex,re,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'modbus__modbus_client_misc.c';src=w/'test.c'
backend_names=['netLock','netUnlock','tcpSend','tcpReceive','udpSendDatagram','udpReceiveDatagram','rawSocketSendIpPacket','rawSocketReceiveIpPacket','rawSocketSendEthPacket','rawSocketReceiveEthPacket'];backend=w/'backends.c';parts=[];calls=[]
for i,name in enumerate(backend_names):
 file='core/net.c' if name.startswith('net') else 'core/tcp.c' if name.startswith('tcp') else 'core/udp.c' if name.startswith('udp') else 'core/raw_socket.c';s=(r/file).read_text();f=next(x for x in inventory.definitions(s) if x['name']==name);signature=s[f['start']:f['body_start']];parts.append(signature+'abort();}\n');n=signature[signature.index('(')+1:signature.rindex(')')].count(',')+1;calls.append('case '+str(i+1)+': '+name+'('+','.join(['0']*n)+');return 0;')
backend.write_text('#include \"core/net.h\"\n#include \"core/raw_socket.h\"\n#include <stdlib.h>\n'+'\n'.join(parts));v.write_json(w/'backend-boundary.json',{'abort_sentinels':backend_names,'selected_helpers':'original clock, socket timeout/send/receive and Modbus bodies retained'})
src.write_text(r'''
#include "modbus/modbus_client.h"
#include "modbus/modbus_client_misc.h"
#include <assert.h>
#include <string.h>
#include <stdio.h>
#include <limits.h>
#include <stdlib.h>
#include "core/raw_socket.h"
_Static_assert(MODBUS_CLIENT_TLS_SUPPORT==DISABLED,"recorded client-misc baseline");
int main(int argc,char **argv){
 if(argc==2){switch(atoi(argv[1])){BACKEND_CONTROLS default:abort();}}
 unsigned long cases=0;
 for(uint32_t x=0;x<65536;x++)for(unsigned t=0;t<4;t++){
  const uint32_t ticks[]={x*65537U,0,UINT_MAX,0x80000000U};systemTicks=ticks[t];
#if KIND==0
  const uint32_t states[]={0,1,2,5,6,UINT_MAX,0x80000000U|x,x<<16};
  for(unsigned k=0;k<8;k++){
#elif KIND==1
  for(unsigned k=0;k<3;k++){
#elif KIND==3 || KIND==4
  for(unsigned k=0;k<2;k++){
#else
  {unsigned k=0;
#endif
   ModbusClientContext c,expected;memset(&c,(unsigned char)x,sizeof c);c.socket=NULL;c.timestamp=x*0x01010101U;c.timeout=~c.timestamp;
#if KIND==0
   c.state=(ModbusClientState)states[k];
#elif KIND==1
   c.state=MODBUS_CLIENT_STATE_SENDING;size_t n=((size_t)x<<32)|x;c.requestAduPos=k==1?SIZE_MAX:n;c.requestAduLen=k==0?n:k==1?n:0;
#elif KIND==2
   c.state=MODBUS_CLIENT_STATE_RECEIVING;c.responseAduPos=x%7;
#elif KIND==3
   c.state=MODBUS_CLIENT_STATE_RECEIVING;c.responseAduPos=7+x%254;c.responseAduLen=k?SIZE_MAX:c.responseAduPos+1;
#else
   c.state=MODBUS_CLIENT_STATE_RECEIVING;c.responseAduPos=7;c.responseAduLen=7;c.requestAduLen=k?7:0;
#endif
   memcpy(&expected,&c,sizeof c);error_t result;
#if KIND==0
   result=ERROR_WRONG_STATE;expected.state=MODBUS_CLIENT_STATE_CONNECTED;
#elif KIND==1
   result=NO_ERROR;expected.state=MODBUS_CLIENT_STATE_RECEIVING;expected.responseAduLen=0;expected.responseAduPos=0;
#elif KIND==4
   result=ERROR_INVALID_LENGTH;expected.state=MODBUS_CLIENT_STATE_CONNECTED;
#else
   result=ERROR_INVALID_PARAMETER;expected.state=MODBUS_CLIENT_STATE_CONNECTED;
#endif
   assert(modbusClientTransaction(&c)==result);assert(!memcmp(&c,&expected,sizeof c));assert(systemTicks==ticks[t]);cases++;
  }
 }
 printf("cases=%lu\n",cases);return 0;
}
''')
src.write_text(src.read_text().replace('BACKEND_CONTROLS',''.join(calls)))
extra={pathlib.Path(__file__),src,backend,run/'run-inputs.json',profile/'native-command.txt',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 rows=[]
 for kind in range(5):
  nd=w/str(kind);nd.mkdir();cmd=shlex.split((profile/'native-command.txt').read_text());cmd.remove('-fsyntax-only');cmd=cmd[:-1]+['-O1','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-DKIND='+str(kind),'modbus/modbus_client_misc.c','modbus/modbus_client_transport.c','modbus/modbus_client_pdu.c','modbus/modbus_debug.c','core/socket.c',str(r.parent/'Common/os_port_none.c'),str(r.parent/'Common/cpu_endian.c'),str(r.parent/'Common/debug.c'),str(src),str(backend),'-Wl,--gc-sections','-o',str(nd/'test')];rec={'kind':kind,'scope':'outside formal scope: completed receive, short request' if kind==4 else 'formal resource-free scope'}
  try:
   v.command_run(cmd,nd,'compile',120);v.command_run([str(nd/'test')],nd,'run',120);n=int(re.search(r'cases=(\d+)',(nd/'run.log').read_text())[1]);rec.update(source_cases=n,passed=n==[2097152,786432,262144,524288,524288][kind])
  except (RuntimeError,subprocess.TimeoutExpired) as e:rec.update(passed=False,error=str(e))
  rows.append(rec);print(rec,flush=True)
 controls=[]
 for i in range(1,len(backend_names)+1):
  command=[str(w/'0/test'),str(i)];v.write_json(w/('backend-'+str(i)+'.json'),command);cp=subprocess.run(command,capture_output=True,text=True,timeout=20);(w/('backend-'+str(i)+'.log')).write_text(cp.stdout+cp.stderr);controls.append({'function':backend_names[i-1],'exit_code':cp.returncode,'expected_abort':cp.returncode==-6});assert cp.returncode==-6
 v.write_json(w/'result.json',{'all_passed':all(x['passed'] for x in rows),'fixtures':rows,'backend_controls':controls,'qualification':'Original complete target/socket/clock C units with GCC O1, no inlining, ASan/UBSan. Ten excluded deep-network functions are abort sentinels with positive controls. Native fields initialized; formal callers cover partial initialization.'})
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
