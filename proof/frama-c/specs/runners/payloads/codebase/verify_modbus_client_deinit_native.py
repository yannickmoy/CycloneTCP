"""Original client cleanup and volatile erasure implementation, resource-free native checks."""
import argparse,pathlib,json,sys,shlex,re,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);a=p.parse_args();run=a.run.resolve();w=a.out.resolve();w.mkdir();profile=run/'modbus__modbus_client.c';test=w/'test.c';units=[];bodies={}
prefix='#define TRACE_LEVEL MODBUS_TRACE_LEVEL\n#include "core/net.h"\n#include "modbus/modbus_client.h"\n#include "modbus/modbus_client_transport.h"\n#include "debug.h"\n'
selected=[('modbus/modbus_client.c','modbusClientDeinit'),('modbus/modbus_client_transport.c','modbusClientCloseConnection'),('../CycloneSSL/tls/tls.c','tlsFreeSessionState')]
for src,name in selected:
 s=(r/src).read_text();f=next(x for x in inventory.definitions(s) if x['name']==name);unit=w/(name+'.c');unit.write_text(prefix+s[f['start']:f['end']]+'\n');units.append(unit);bodies[name]=(src,unit)
test.write_text(prefix+r'''
#include <assert.h>
#include <stdlib.h>
#include <stdio.h>
#include <stdint.h>
#include <string.h>
_Static_assert(MODBUS_CLIENT_TLS_SUPPORT==ENABLED && TLS_MAX_VERSION>=TLS_VERSION_1_3 && TLS_SNI_SUPPORT==ENABLED && NET_RTOS_SUPPORT==DISABLED,"recorded profile");
void tlsFree(TlsContext *p){abort();}
void socketClose(Socket *p){abort();}
void osFreeMem(void *p){abort();}
static unsigned long cases;
static void check(uint32_t x){
 struct {uint32_t before;ModbusClientContext c;uint32_t after;} box,saved;unsigned char zero[sizeof box.c]={0};
 memset(&box,(unsigned char)x,sizeof box);box.before=x;box.after=~x;box.c.socket=NULL;box.c.tlsContext=NULL;box.c.tlsSession.ticket=NULL;box.c.tlsSession.ticketAlpn=NULL;box.c.tlsSession.serverName=NULL;
 memcpy(&saved,&box,sizeof box);memset(&saved.c,0,sizeof saved.c);modbusClientDeinit(&box.c);assert(!memcmp(&box,&saved,sizeof box));assert(!memcmp(&box.c,zero,sizeof zero));cases++;
 modbusClientDeinit(&box.c);assert(!memcmp(&box,&saved,sizeof box));cases++;
}
int main(int argc,char **argv){
 if(argc==2){switch(atoi(argv[1])){case 0:tlsFree(NULL);break;case 1:socketClose(NULL);break;case 2:osFreeMem(NULL);break;}return 0;}
 if(argc==3){ModbusClientContext c={0};TlsContext t;Socket s;uint8_t ticket[8]={0};char name[8]={0};switch(atoi(argv[2])){case 0:c.tlsContext=&t;break;case 1:c.socket=&s;break;case 2:c.tlsSession.ticket=ticket;c.tlsSession.ticketLen=sizeof ticket;break;case 3:c.tlsSession.ticketAlpn=name;break;case 4:c.tlsSession.serverName=name;break;}modbusClientDeinit(&c);return 0;}
 modbusClientDeinit(NULL);cases++;
 for(uint32_t i=0;i<65536;i++){check(i);check(0xffff0000U|i);check(i<<16);}
 printf("ORIGINAL_CLIENT_DEINIT calls=%lu whole_byte_clear=checked surrounding_frame=checked actual_volatile_memset=1\n",cases);return 0;
}
''')
cmd=shlex.split((profile/'native-command.txt').read_text());an=list(cmd);an.remove('-fsyntax-only');an[1:1]=['-E','-P'];audit=[]
for name,(src,unit) in bodies.items():
 an[-1]=src;x=subprocess.check_output(an,text=True);an[-1]=str(unit);y=subprocess.check_output(an,text=True);f1=next(f for f in inventory.definitions(x) if f['name']==name);f2=next(f for f in inventory.definitions(y) if f['name']==name);assert v.verify.tokens(x[f1['start']:f1['end']])==v.verify.tokens(y[f2['start']:f2['end']]);audit.append(name)
v.write_json(w/'source-audit.json',{'original_bodies':audit,'original_complete_erasure_unit':str(r.parent/'CycloneCRYPTO/core/crypto_mem.c')});units.append(r.parent/'CycloneCRYPTO/core/crypto_mem.c');extra={pathlib.Path(__file__),test,run/'run-inputs.json',profile/'native-command.txt',profile/'config/net_config.h'}|set(units);before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 cmd[0]='gcc';cmd.remove('-fsyntax-only');cmd=cmd[:-1]+['-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-fno-omit-frame-pointer','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration']+[str(x) for x in units]+[str(test),'-Wl,--gc-sections','-o',str(w/'test')];v.command_run(cmd,w,'compile',120);rows=[];cases=0
 for label,argv in [('run',[str(w/'test')])]+[('backend-'+str(i),[str(w/'test'),str(i)]) for i in range(3)]+[('outside-'+str(i),[str(w/'test'),'outside',str(i)]) for i in range(5)]:
  v.write_json(w/(label+'.json'),argv);cp=subprocess.run(argv,capture_output=True,text=True,timeout=60);(w/(label+'.log')).write_text(cp.stdout+cp.stderr)
  if label=='run':
   m=re.fullmatch(r'ORIGINAL_CLIENT_DEINIT calls=(\d+) whole_byte_clear=checked surrounding_frame=checked actual_volatile_memset=1\n',cp.stdout);ok=cp.returncode==0 and bool(m) and not cp.stderr;cases=int(m[1]) if m else 0
  else:ok=cp.returncode==-6
  row={'case':label,'exit_code':cp.returncode,'expectation_met':ok};rows.append(row);print(row,flush=True);assert ok
 v.write_json(w/'result.json',{'all_passed':True,'source_cases':cases,'results':rows,'qualification':'Original selected cleanup bodies, complete original crypto_mem.c with actual volatile function pointer; excluded resource release backends abort with direct/path controls. Fully initialized native byte patterns.'})
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
