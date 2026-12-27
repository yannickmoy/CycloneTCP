"""Native original-body Modbus server lifecycle checks and excluded-backend controls."""
import argparse,pathlib,json,sys,shlex,subprocess,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);a=p.parse_args();run=a.run.resolve();w=a.out.resolve();w.mkdir();profile=run/'modbus__modbus_server_misc.c'
selected={'modbus/modbus_server_misc.c':['modbusServerProcessConnectionEvents'],'modbus/modbus_server_transport.c':['modbusServerShutdownConnection','modbusServerCloseConnection','modbusServerReceiveData'],'core/socket.c':['socketShutdown','socketReceive','socketReceiveFrom']};units=[];audit=[]
for src,names in selected.items():
 s=(r/src).read_text();prefix=s[:s.index('/*@')];prefix=prefix[:prefix.rfind('/**')];parts=[]
 for name in names:
  f=next(x for x in inventory.definitions(s) if x['name']==name);parts.append(s[f['start']:f['end']])
 # Includes are copied exactly from the original unit; no preceding functions/macros are imported.
 includes='\n'.join(x for x in s.splitlines() if x.startswith(('#include','#define TRACE_LEVEL')))
 constants=''
 if src=='core/socket.c':
  aa=s.index('const SocketMsg SOCKET_DEFAULT_MSG');zz=s.index('};',aa)+2;constants=s[aa:zz]+'\n'
 dst=w/(pathlib.Path(src).stem+'_selected.c');dst.write_text(includes+'\n'+constants+'\n'.join(parts)+'\n');units.append(dst)
 cmd=shlex.split((profile/'native-command.txt').read_text());cmd.remove('-fsyntax-only');cmd[1:1]=['-E','-P'];cmd[-1]=src;orig=subprocess.check_output(cmd,text=True);cmd[-1]=str(dst);new=subprocess.check_output(cmd,text=True)
 for name in names:
  f=next(x for x in inventory.definitions(orig) if x['name']==name);g=next(x for x in inventory.definitions(new) if x['name']==name);assert v.verify.tokens(orig[f['start']:f['end']])==v.verify.tokens(new[g['start']:g['end']]);audit.append(name)
backends={'modbus/modbus_server_misc.c':['modbusServerParseMbapHeader'],'modbus/modbus_server_pdu.c':['modbusServerProcessRequest'],'modbus/modbus_server_security.c':['modbusServerEstablishSecureConnection'],'modbus/modbus_server_transport.c':['modbusServerSendData'],'core/socket.c':['socketClose'],'../CycloneSSL/tls/tls.c':['tlsFree','tlsShutdown','tlsRead'],'core/net.c':['netLock','netUnlock'],'core/tcp.c':['tcpShutdown','tcpReceive'],'core/udp.c':['udpReceiveDatagram'],'core/raw_socket.c':['rawSocketReceiveIpPacket','rawSocketReceiveEthPacket']}
# Locate definitions if the established source path differs in this checkout.
def definition(name,preferred):
 candidates=[r/preferred]
 if not candidates[0].exists() or not any(x['name']==name for x in inventory.definitions(candidates[0].read_text(errors='replace'))):
  candidates=[pathlib.Path(x) for x in subprocess.check_output(['rg','-l','^.*\\b'+name+r'\(',str(r),str(r.parent/'Common'),str(r.parent/'CycloneSSL'),'--glob','*.c','--glob','!out-*','--glob','!proof/**'],text=True).splitlines() if '/proof/' not in x]
 for pp in candidates:
  s=pp.read_text(errors='replace');ff=next((x for x in inventory.definitions(s) if x['name']==name),None)
  if ff:return s[ff['start']:ff['body_start']-1].strip()
 raise AssertionError(name)
stubs=[];controls=[]
for src,names in backends.items():
 for name in names:
  sig=definition(name,src);stubs.append(sig+'{abort();}\n');params=sig[sig.index('(')+1:sig.rfind(')')];n=0 if params.strip() in ['void',''] else len(params.split(','));controls.append((name,name+'('+','.join('0' for _ in range(n))+');'))
units += [r.parent/'Common/os_port_none.c',r.parent/'Common/cpu_endian.c']
test=w/'test.c';test.write_text(r'''
#include "modbus/modbus_server.h"
#include "modbus/modbus_server_transport.h"
#include "modbus/modbus_server_misc.h"
#include "modbus/modbus_server_pdu.h"
#include "modbus/modbus_server_security.h"
#include "core/udp.h"
#include "core/raw_socket.h"
#include "core/tcp.h"
#include "core/net_mem.h"
#include <assert.h>
#include <string.h>
#include <stdio.h>
#include <stdlib.h>
#include <limits.h>
_Static_assert(MODBUS_SERVER_TLS_SUPPORT==ENABLED && NET_RTOS_SUPPORT==DISABLED && TCP_SUPPORT==ENABLED && MODBUS_SERVER_DIAG_SUPPORT==DISABLED,"recorded profile");
_Static_assert(sizeof(bool_t)==4 && sizeof(ModbusConnectionState)==4,"recorded widths");
'''+''.join(stubs)+r'''
extern volatile systime_t systemTicks;
static unsigned long tests;
static void cb(ModbusClientConnection *c){(void)c;abort();}
static void check(uint32_t state,size_t pos,size_t len,uint32_t ticks){
 if(state==1 || state==4)return;
 for(unsigned embedded=0;embedded<2;embedded++){
  ModbusServerContext owner,expected;ModbusClientConnection standalone,want;memset(&owner,0xA5,sizeof owner);memset(&standalone,0x5A,sizeof standalone);ModbusClientConnection *c=embedded?&owner.connection[0]:&standalone;
  owner.closeCallback=NULL;c->context=&owner;c->socket=NULL;c->tlsContext=NULL;c->state=(ModbusConnectionState)state;c->requestAduPos=state==2?pos:SIZE_MAX;c->requestAduLen=state==2?len:SIZE_MAX;c->responseAduPos=state==3?pos:SIZE_MAX;c->responseAduLen=state==3?len:SIZE_MAX;c->timestamp=~ticks;systemTicks=ticks;
  memcpy(&expected,&owner,sizeof owner);memcpy(&want,c,sizeof *c);want.state=0;want.timestamp=ticks;if(embedded){expected.connection[0].state=0;expected.connection[0].timestamp=ticks;}
  modbusServerProcessConnectionEvents(c);assert(!memcmp(c,&want,sizeof *c));assert(!memcmp(&owner,&expected,sizeof owner));assert(systemTicks==ticks);tests++;
 }
}
int main(int argc,char **argv){
 if(argc==2){switch(atoi(argv[1])){
'''+''.join('case '+str(i+1)+':'+call+'return 0;\n' for i,(name,call) in enumerate(controls))+r'''
 default:abort();}}
 if(argc==3){ModbusServerContext o={0};ModbusClientConnection c={0};Socket so={0};TlsContext t;c.context=&o;systemTicks=0;
 switch(atoi(argv[2])){
 case 1:c.state=1;break;
 case 2:c.state=4;c.tlsContext=&t;break;
 case 3:c.state=3;c.responseAduLen=1;break;
 case 4:c.state=2;c.socket=&so;break;
 case 5:c.state=2;c.tlsContext=&t;break;
 case 6:c.state=6;c.socket=&so;break;
 case 7:c.state=6;c.tlsContext=&t;break;
 case 8:c.state=0;o.closeCallback=cb;break;
 default:abort();}
 modbusServerProcessConnectionEvents(&c);return 0;}
 for(uint32_t x=0;x<65536;x++){
  uint32_t t=x*65537U;uint32_t states[]={x,0xffff0000U|x,0x80000000U|x,x<<16};
  for(unsigned j=0;j<4;j++){uint32_t st=states[j];size_t pos=st==2?x%261U:SIZE_MAX;size_t len=st==2?pos+1:x;check(st,pos,len,t);}
  check(2,x%7U,SIZE_MAX,t);check(2,7+x%254U,SIZE_MAX,~t);check(3,SIZE_MAX,((size_t)x<<32)|x,t);check(3,x,0,~t);check(5,SIZE_MAX,SIZE_MAX,0x80000000U);check(6,SIZE_MAX,SIZE_MAX,UINT32_MAX);
 }
 static const ModbusServerContext owner={.closeCallback=NULL};ModbusClientConnection c={.context=(ModbusServerContext*)&owner,.socket=NULL,.tlsContext=NULL,.state=0};systemTicks=0;modbusServerProcessConnectionEvents(&c);assert(c.state==0 && c.timestamp==0);tests++;
 printf("ORIGINAL_PROCESS_EVENTS calls=%lu whole_connection_owner_clock_frames=checked readonly_owner=1\n",tests);return 0;
}
''')
v.write_json(w/'source-audit.json',{'original_native_bodies':audit,'excluded_abort_backends':[n for n,c in controls]});extra={pathlib.Path(__file__),test,run/'run-inputs.json',profile/'native-command.txt',profile/'config/net_config.h'}|set(units);before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 cmd=shlex.split((profile/'native-command.txt').read_text());cmd[0]='gcc';cmd.remove('-fsyntax-only');cmd=cmd[:-1]+['-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-fno-omit-frame-pointer','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration']+[str(x) for x in units]+[str(test),'-Wl,--gc-sections','-o',str(w/'test')];v.command_run(cmd,w,'compile',120)
 rows=[]
 for label,argv in [('run',[str(w/'test')])]+[('backend-'+n,[str(w/'test'),str(i+1)]) for i,(n,_) in enumerate(controls)]+[('outside-'+str(i),[str(w/'test'),'outside',str(i)]) for i in range(1,9)]:
  v.write_json(w/(label+'.json'),argv);cp=subprocess.run(argv,capture_output=True,text=True,timeout=60);(w/(label+'.log')).write_text(cp.stdout+cp.stderr);ok=(cp.returncode==0 and 'ORIGINAL_PROCESS_EVENTS' in cp.stdout and not cp.stderr) if label=='run' else cp.returncode==-6;rows.append({'case':label,'exit_code':cp.returncode,'expectation_met':ok});print(rows[-1],flush=True);assert ok
 v.write_json(w/'result.json',{'all_passed':True,'results':rows,'qualification':'Seven original preprocessed-body-audited functions plus original complete clock/endian units in separate native units, ASan/UBSan O1 without inlining. Excluded lower backends abort with direct and path controls. Native fields initialized.'})
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
