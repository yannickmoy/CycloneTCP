"""Native original-body Modbus server lifecycle checks and excluded-backend controls."""
import argparse,pathlib,json,sys,shlex,subprocess,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);a=p.parse_args();run=a.run.resolve();w=a.out.resolve();w.mkdir();profile=run/'modbus__modbus_server.c'
selected={'modbus/modbus_server.c':['modbusServerStart','modbusServerStop'],'modbus/modbus_server_transport.c':['modbusServerShutdownConnection','modbusServerCloseConnection'],'core/socket.c':['socketClose','socketShutdown']};units=[];audit=[]
for src,names in selected.items():
 s=(r/src).read_text();prefix=s[:s.index('/*@')];prefix=prefix[:prefix.rfind('/**')];parts=[]
 for name in names:
  f=next(x for x in inventory.definitions(s) if x['name']==name);parts.append(s[f['start']:f['end']])
 # Includes are copied exactly from the original unit; no preceding functions/macros are imported.
 includes='\n'.join(x for x in s.splitlines() if x.startswith(('#include','#define TRACE_LEVEL')))
 dst=w/(pathlib.Path(src).stem+'_selected.c');dst.write_text(includes+'\n'+'\n'.join(parts)+'\n');units.append(dst)
 cmd=shlex.split((profile/'native-command.txt').read_text());cmd.remove('-fsyntax-only');cmd[1:1]=['-E','-P'];cmd[-1]=src;orig=subprocess.check_output(cmd,text=True);cmd[-1]=str(dst);new=subprocess.check_output(cmd,text=True)
 for name in names:
  f=next(x for x in inventory.definitions(orig) if x['name']==name);g=next(x for x in inventory.definitions(new) if x['name']==name);assert v.verify.tokens(orig[f['start']:f['end']])==v.verify.tokens(new[g['start']:g['end']]);audit.append(name)
backends={'core/socket.c':['socketOpenEx','socketSetTimeout','socketSetInterface','socketBind','socketListen'],'../Common/os_port_none.c':['osCreateTask'],'modbus/modbus_server.c':['modbusServerTask'],'../CycloneSSL/tls.c':['tlsFree'],'../CycloneSSL/tls_io.c':['tlsShutdown'],'core/net.c':['netLock','netUnlock'],'core/tcp.c':['tcpShutdown','tcpAbort'],'core/ip.c':['ipUpdateMulticastFilter'],'core/net_mem.c':['netBufferFree']}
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
constants=w/'ip_constants.c';ss=(r/'core/ip.c').read_text();aa=ss.index('const IpAddr IP_ADDR_ANY');zz=ss.index(';',ss.index('const IpAddr IP_ADDR_UNSPECIFIED',aa))+1;constants.write_text('#include \"core/net.h\"\n#include \"core/ip.h\"\n'+ss[aa:zz]+'\n');units.append(constants)
test=w/'test.c';test.write_text(r'''
#include "modbus/modbus_server.h"
#include "modbus/modbus_server_transport.h"
#include "core/tcp.h"
#include "core/net_mem.h"
#include <assert.h>
#include <string.h>
#include <stdio.h>
#include <stdlib.h>
#include <limits.h>
_Static_assert(MODBUS_SERVER_TLS_SUPPORT==ENABLED && NET_RTOS_SUPPORT==DISABLED && TCP_SUPPORT==ENABLED,"recorded profile");
_Static_assert(sizeof(bool_t)==4 && sizeof(ModbusConnectionState)==4,"recorded widths");
'''+''.join(stubs)+r'''
static unsigned long tests,stale_running;
static void cb(ModbusClientConnection *c){(void)c;abort();}
static void check(uint32_t x){
 ModbusServerContext owner,expected;ModbusClientConnection c,want;TlsContext tls;
 memset(&owner,0xA5,sizeof owner);owner.running=(int32_t)x;memcpy(&expected,&owner,sizeof owner);
 if(owner.running){assert(modbusServerStart(&owner)==ERROR_ALREADY_RUNNING);assert(!memcmp(&owner,&expected,sizeof owner));tests++;}
 owner.socket=NULL;for(unsigned i=0;i<MODBUS_SERVER_MAX_CONNECTIONS;i++)owner.connection[i].state=0;memcpy(&expected,&owner,sizeof owner);
 assert(modbusServerStop(&owner)==NO_ERROR);assert(!memcmp(&owner,&expected,sizeof owner));tests++;
 if(owner.running){assert(modbusServerStart(&owner)==ERROR_ALREADY_RUNNING);assert(!memcmp(&owner,&expected,sizeof owner));tests++;stale_running++;}
 owner.closeCallback=NULL;
 memset(&c,0xA5,sizeof c);c.context=&owner;c.socket=NULL;c.tlsContext=NULL;c.state=(ModbusConnectionState)x;memcpy(&want,&c,sizeof c);want.state=0;memcpy(&expected,&owner,sizeof owner);modbusServerCloseConnection(&c);assert(!memcmp(&c,&want,sizeof c));assert(!memcmp(&owner,&expected,sizeof owner));tests++;
 ModbusClientConnection *embedded=&owner.connection[0];embedded->context=&owner;embedded->socket=NULL;embedded->tlsContext=NULL;embedded->state=(ModbusConnectionState)x;memcpy(&expected,&owner,sizeof owner);expected.connection[0].state=0;modbusServerCloseConnection(embedded);assert(!memcmp(&owner,&expected,sizeof owner));tests++;
 memset(&c,0xA5,sizeof c);c.state=(ModbusConnectionState)x;c.socket=NULL;c.tlsContext=NULL;memcpy(&want,&c,sizeof c);
 if(x!=4){error_t e=ERROR_WRONG_STATE;if(x==2){e=ERROR_INVALID_PARAMETER;want.state=5;}else if(x==5){e=ERROR_INVALID_PARAMETER;want.state=6;}assert(modbusServerShutdownConnection(&c)==e);assert(!memcmp(&c,&want,sizeof c));tests++;}
 c.state=2;c.tlsContext=&tls;memcpy(&want,&c,sizeof c);want.state=4;assert(modbusServerShutdownConnection(&c)==NO_ERROR);assert(!memcmp(&c,&want,sizeof c));tests++;
}
int main(int argc,char **argv){
 if(argc==2){switch(atoi(argv[1])){
'''+''.join('case '+str(i+1)+':'+call+'return 0;\n' for i,(name,call) in enumerate(controls))+r'''
 default:abort();}}
 if(argc==3){ModbusServerContext o={0};ModbusClientConnection c={0};Socket s={0};TlsContext t;c.context=&o;for(unsigned i=0;i<MODBUS_SERVER_MAX_CONNECTIONS;i++)o.connection[i].context=&o;
 switch(atoi(argv[2])){
 case 1:return modbusServerStart(&o);
 case 2:o.running=1;o.connection[0].state=2;o.closeCallback=cb;return modbusServerStop(&o);
 case 3:o.running=1;o.socket=&s;return modbusServerStop(&o);
 case 4:c.tlsContext=&t;modbusServerCloseConnection(&c);return 0;
 case 5:o.closeCallback=cb;modbusServerCloseConnection(&c);return 0;
 case 6:c.state=4;c.tlsContext=&t;return modbusServerShutdownConnection(&c);
 case 7:c.state=2;c.socket=&s;s.type=SOCKET_TYPE_STREAM;return modbusServerShutdownConnection(&c);
 case 8:c.state=5;c.socket=&s;s.type=SOCKET_TYPE_STREAM;return modbusServerShutdownConnection(&c);
 default:abort();}}
 for(uint32_t x=0;x<65536;x++){check(x);check(0xffff0000U|x);check(0x80000000U|x);check(x<<16);}
 assert(modbusServerStart(NULL)==ERROR_INVALID_PARAMETER);assert(modbusServerStop(NULL)==ERROR_INVALID_PARAMETER);tests+=2;
 static const ModbusServerContext running={.running=-1},inactive={.running=0},owner={.closeCallback=NULL};static const ModbusClientConnection wrong={.state=3};ModbusClientConnection c={.context=(ModbusServerContext*)&owner,.socket=NULL,.tlsContext=NULL};assert(modbusServerStart((ModbusServerContext*)&running)==ERROR_ALREADY_RUNNING);assert(modbusServerStop((ModbusServerContext*)&inactive)==NO_ERROR);assert(modbusServerShutdownConnection((ModbusClientConnection*)&wrong)==ERROR_WRONG_STATE);modbusServerCloseConnection(&c);assert(c.state==0);tests+=4;
 printf("ORIGINAL_SERVER_ENTRY calls=%lu stop_then_already_running=%lu readonly_paths=4 whole_frames=checked\n",tests,stale_running);return 0;
}
''')
v.write_json(w/'source-audit.json',{'original_native_bodies':audit,'excluded_abort_backends':[n for n,c in controls]});extra={pathlib.Path(__file__),test,run/'run-inputs.json',profile/'native-command.txt',profile/'config/net_config.h'}|set(units);before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 cmd=shlex.split((profile/'native-command.txt').read_text());cmd[0]='gcc';cmd.remove('-fsyntax-only');cmd=cmd[:-1]+['-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-fno-omit-frame-pointer','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration']+[str(x) for x in units]+[str(test),'-Wl,--gc-sections','-o',str(w/'test')];v.command_run(cmd,w,'compile',120)
 rows=[]
 for label,argv in [('run',[str(w/'test')])]+[('backend-'+n,[str(w/'test'),str(i+1)]) for i,(n,_) in enumerate(controls)]+[('outside-'+str(i),[str(w/'test'),'outside',str(i)]) for i in range(1,9)]:
  v.write_json(w/(label+'.json'),argv);cp=subprocess.run(argv,capture_output=True,text=True,timeout=60);(w/(label+'.log')).write_text(cp.stdout+cp.stderr);ok=(cp.returncode==0 and 'ORIGINAL_SERVER_ENTRY' in cp.stdout and not cp.stderr) if label=='run' else cp.returncode==-6;rows.append({'case':label,'exit_code':cp.returncode,'expectation_met':ok});print(rows[-1],flush=True);assert ok
 v.write_json(w/'result.json',{'all_passed':True,'results':rows,'qualification':'Six original preprocessed-body-audited functions in separate native units, ASan/UBSan O1 without inlining. Excluded lower backends abort with direct and path controls. Native fields initialized.'})
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
