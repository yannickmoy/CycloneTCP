"""Native entry-state sweeps with original transport close/shutdown and aborting excluded backends."""
import argparse,pathlib,json,sys,shlex,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'modbus__modbus_client.c';src=w/'test.c';helper=w/'helpers.c';s=(r/'modbus/modbus_client_transport.c').read_text();names=['modbusClientShutdownConnection','modbusClientCloseConnection'];parts=[]
for name in names:
 f=next(x for x in inventory.definitions(s) if x['name']==name);parts.append(s[f['start']:f['end']])
helper.write_text('#include "modbus/modbus_client.h"\n#include "modbus/modbus_client_transport.h"\n'+'\n'.join(parts)+'\n')
an=shlex.split((profile/'native-command.txt').read_text());an.remove('-fsyntax-only');an[1:1]=['-E','-P'];an[-1]=str(helper);joined=subprocess.check_output(an,text=True);an[-1]='modbus/modbus_client_transport.c';original=subprocess.check_output(an,text=True)
for name in names:
 f=next(x for x in inventory.definitions(joined) if x['name']==name);g=next(x for x in inventory.definitions(original) if x['name']==name);assert v.verify.tokens(joined[f['start']:f['end']])==v.verify.tokens(original[g['start']:g['end']])
v.write_json(w/'source-audit.json',{'original_helper_native_bodies':names,'client':'original full production C unit','excluded_backend':'abort sentinels, tested with seven outside-scope controls'})
src.write_text(r'''
#include "modbus/modbus_client.h"
#include "modbus/modbus_client_misc.h"
#include "modbus/modbus_client_transport.h"
#include <assert.h>
#include <string.h>
#include <stdio.h>
#include <stdlib.h>
_Static_assert(MODBUS_CLIENT_TLS_SUPPORT==ENABLED,"TLS retained");
_Static_assert(sizeof(ModbusClientState)==4,"recorded enum width");
error_t modbusClientOpenConnection(ModbusClientContext *c){(void)c;abort();}
error_t modbusClientEstablishConnection(ModbusClientContext *c,const IpAddr *a,uint16_t p){(void)c;(void)a;(void)p;abort();}
error_t modbusClientCheckTimeout(ModbusClientContext *c){(void)c;abort();}
systime_t osGetSystemTime(void){abort();}
error_t socketShutdown(Socket *s,uint_t how){(void)s;(void)how;abort();}
void socketClose(Socket *s){(void)s;abort();}
error_t tlsShutdown(TlsContext *t){(void)t;abort();}
void tlsFree(TlsContext *t){(void)t;abort();}
static unsigned long tests;
static void check(uint32_t state,uint16_t port){
 ModbusClientContext c,expected;IpAddr addr;memset(&c,0xA5,sizeof c);c.state=(ModbusClientState)state;c.socket=NULL;c.tlsContext=NULL;memcpy(&expected,&c,sizeof c);
 if(state>=2){error_t want=state==2?NO_ERROR:ERROR_WRONG_STATE;if(state!=2)expected.state=0;assert(modbusClientConnect(&c,&addr,port)==want);assert(!memcmp(&c,&expected,sizeof c));tests++;}
 c.state=(ModbusClientState)state;memcpy(&expected,&c,sizeof c);
 if(state!=2 && state!=6){error_t want=state==0?NO_ERROR:ERROR_WRONG_STATE;if(state!=0)expected.state=0;assert(modbusClientDisconnect(&c)==want);assert(!memcmp(&c,&expected,sizeof c));tests++;}
 c.state=(ModbusClientState)state;memcpy(&expected,&c,sizeof c);expected.state=0;assert(modbusClientClose(&c)==NO_ERROR);assert(!memcmp(&c,&expected,sizeof c));tests++;
 c.state=(ModbusClientState)state;memcpy(&expected,&c,sizeof c);assert(modbusClientShutdownConnection(&c)==NO_ERROR);assert(!memcmp(&c,&expected,sizeof c));tests++;modbusClientCloseConnection(&c);assert(!memcmp(&c,&expected,sizeof c));tests++;
 c.state=(ModbusClientState)state;memcpy(&expected,&c,sizeof c);assert(modbusClientConnect(&c,NULL,port)==ERROR_INVALID_PARAMETER);assert(!memcmp(&c,&expected,sizeof c));tests++;
 assert(modbusClientConnect(NULL,&addr,port)==ERROR_INVALID_PARAMETER);assert(modbusClientConnect(NULL,NULL,port)==ERROR_INVALID_PARAMETER);assert(modbusClientDisconnect(NULL)==ERROR_INVALID_PARAMETER);assert(modbusClientClose(NULL)==ERROR_INVALID_PARAMETER);tests+=4;
}
int main(int argc,char **argv){
 if(argc==2){ModbusClientContext c={0};IpAddr a;char storage;switch(atoi(argv[1])){
 case 1:return modbusClientConnect(&c,&a,0);
 case 2:c.state=1;return modbusClientConnect(&c,&a,0);
 case 3:c.state=2;return modbusClientDisconnect(&c);
 case 4:c.socket=(Socket*)&storage;return modbusClientShutdownConnection(&c);
 case 5:c.tlsContext=(TlsContext*)&storage;return modbusClientShutdownConnection(&c);
 case 6:c.socket=(Socket*)&storage;modbusClientCloseConnection(&c);return 0;
 case 7:c.tlsContext=(TlsContext*)&storage;modbusClientCloseConnection(&c);return 0;
 default:abort();}}
 for(uint32_t x=0;x<65536;x++){check(x,(uint16_t)x);check(0xffff0000U|x,(uint16_t)x);check(0x80000000U|x,(uint16_t)x);check(x<<16,(uint16_t)x);}
 static const ModbusClientContext connected={.state=2},disconnected={.state=0},noresources={.socket=NULL,.tlsContext=NULL};IpAddr a;
 assert(modbusClientConnect((ModbusClientContext*)&connected,&a,65535)==NO_ERROR);assert(modbusClientDisconnect((ModbusClientContext*)&disconnected)==NO_ERROR);assert(modbusClientShutdownConnection((ModbusClientContext*)&noresources)==NO_ERROR);modbusClientCloseConnection((ModbusClientContext*)&noresources);tests+=4;
 printf("ORIGINAL_CONNECTION_ENTRY calls=%lu whole_context_frames=checked readonly_paths=4\n",tests);return 0;
}
''')
extra={pathlib.Path(__file__),src,helper,run/'run-inputs.json',profile/'native-command.txt',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 cmd=shlex.split((profile/'native-command.txt').read_text());cmd[0]='gcc';cmd.remove('-fsyntax-only');cmd=cmd[:-1]+['-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-fno-omit-frame-pointer','modbus/modbus_client.c',str(helper),str(src),'-Wl,--gc-sections','-o',str(w/'test')];v.command_run(cmd,w,'compile',120);command=[str(w/'test')];v.write_json(w/'run.json',command);cp=subprocess.run(command,capture_output=True,text=True,timeout=60);(w/'run.log').write_text(cp.stdout+cp.stderr);row={'exit_code':cp.returncode,'expectation_met':cp.returncode==0 and 'ORIGINAL_CONNECTION_ENTRY calls=' in cp.stdout and not cp.stderr};assert row['expectation_met']
 controls=[]
 for i in range(1,8):
  command=[str(w/'test'),str(i)];v.write_json(w/('control-'+str(i)+'.json'),command);cp=subprocess.run(command,capture_output=True,text=True,timeout=20);(w/('control-'+str(i)+'.log')).write_text(cp.stdout+cp.stderr);controls.append({'case':i,'exit_code':cp.returncode,'expected_abort':cp.returncode==-6});assert cp.returncode==-6
 row['excluded_backend_controls']=controls;row['qualification']='Original client bodies and audited original transport helpers. Live resource/progress calls abort; outside-scope positive controls confirm interception. Native initialized contexts; formal callers cover partial initialization.';v.write_json(w/'result.json',row);print(row,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
