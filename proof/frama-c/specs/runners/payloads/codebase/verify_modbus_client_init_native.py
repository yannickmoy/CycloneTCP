"""Original client initializer, TLS reset, network generator and no-RTOS port."""
import argparse,pathlib,json,sys,shlex,re,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);a=p.parse_args();run=a.run.resolve();w=a.out.resolve();w.mkdir();profile=run/'modbus__modbus_client.c';test=w/'test.c';net=(r/'core/net.c').read_text();tls=r.parent/'CycloneSSL/tls/tls.c';prefix='#include "core/net.h"\n#include "modbus/modbus_client.h"\n';decl='static NetContext *netDefaultContext;';assert net.count(decl)==1;parts=[];names=['netGetDefaultContext','netGetRand','netLock','netUnlock'];netunit=w/'network_helpers.c'
for name in names:
 f=next(x for x in inventory.definitions(net) if x['name']==name);parts.append(net[f['start']:f['end']])
netunit.write_text(prefix+decl+'\n'+'\n'.join(parts)+'\nvoid proofSetDefault(NetContext *p){netDefaultContext=p;}\n');text=tls.read_text();f=next(x for x in inventory.definitions(text) if x['name']=='tlsInitSessionState');tlsunit=w/'tls_session_init.c';tlsunit.write_text(prefix+text[f['start']:f['end']]+'\n')
test.write_text(prefix+r'''
#include <assert.h>
#include <stdlib.h>
#include <stdio.h>
#include <stdint.h>
#include <string.h>
_Static_assert(MODBUS_CLIENT_TLS_SUPPORT==ENABLED && NET_RTOS_SUPPORT==DISABLED,"recorded profile");
void proofSetDefault(NetContext *p);
static unsigned long cases;
static void check(uint32_t x,int running){
 struct {uint32_t before;ModbusClientContext c;uint32_t after;} box,want;
 NetContext net,reference;memset(&net,(unsigned char)x,sizeof net);net.running=running;net.entropy=x;
 for(unsigned i=0;i<36;i++)net.randState.s[i]=(uint8_t)(x+(i*17));
 memcpy(&reference,&net,sizeof net);uint16_t transaction=(uint16_t)netGetRand(&reference);
 memset(&box,0xa5,sizeof box);box.before=x;box.after=~x;memcpy(&want,&box,sizeof box);memset(&want.c,0,sizeof want.c);want.c.netContext=&net;want.c.state=MODBUS_CLIENT_STATE_DISCONNECTED;want.c.timeout=MODBUS_CLIENT_DEFAULT_TIMEOUT;want.c.unitId=MODBUS_DEFAULT_UNIT_ID;want.c.transactionId=transaction;
 proofSetDefault(&net);assert(modbusClientInit(&box.c)==NO_ERROR);assert(!memcmp(&box,&want,sizeof box));assert(!memcmp(&net,&reference,sizeof net));cases++;
}
int main(int argc,char **argv){
 if(argc==2){ModbusClientContext c;unsigned mode=(unsigned)atoi(argv[1]);if(mode&1)memset(&c,0,sizeof c);if(mode&2){NetContext net={0};proofSetDefault(&net);assert(modbusClientInit(&c)==NO_ERROR);}proofSetDefault(NULL);return modbusClientInit(&c);}
 proofSetDefault(NULL);assert(modbusClientInit(NULL)==ERROR_INVALID_PARAMETER);cases++;
 for(uint32_t i=0;i<65536;i++){check(i,0);check(0xffff0000U|i,(int32_t)(0xffff0000U|i));check(i<<16,(int32_t)i);}
 printf("ORIGINAL_CLIENT_INIT calls=%lu whole_client_frame=checked exact_generator_wiring=checked network_frame=checked\n",cases);return 0;
}
''')
cmd=shlex.split((profile/'native-command.txt').read_text());an=list(cmd);an.remove('-fsyntax-only');an[1:1]=['-E','-P'];audit=[]
for src,unit,selected in [('core/net.c',netunit,names),(str(tls),tlsunit,['tlsInitSessionState'])]:
 an[-1]=src;x=subprocess.check_output(an,text=True);an[-1]=str(unit);y=subprocess.check_output(an,text=True)
 for name in selected:
  f1=next(f for f in inventory.definitions(x) if f['name']==name);f2=next(f for f in inventory.definitions(y) if f['name']==name);assert v.verify.tokens(x[f1['start']:f1['end']])==v.verify.tokens(y[f2['start']:f2['end']]);audit.append(name)
v.write_json(w/'source-audit.json',{'original_bodies':audit,'original_static_default_declaration':decl,'test_only_default_setter':True,'original_full_units':['modbus/modbus_client.c','core/net_misc.c','../Common/os_port_none.c']})
units=[r/'modbus/modbus_client.c',r/'core/net_misc.c',r.parent/'Common/os_port_none.c',netunit,tlsunit];extra={pathlib.Path(__file__),test,run/'run-inputs.json',profile/'native-command.txt',profile/'config/net_config.h'}|set(units);before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 cmd[0]='gcc';cmd.remove('-fsyntax-only');cmd=cmd[:-1]+['-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-fno-omit-frame-pointer','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration']+[str(x) for x in units]+[str(test),'-Wl,--gc-sections','-o',str(w/'test')];v.command_run(cmd,w,'compile',120);rows=[];cases=0
 for label,argv in [('run',[str(w/'test')])]+[('outside-null-default-'+str(i),[str(w/'test'),str(i)]) for i in range(4)]:
  v.write_json(w/(label+'.json'),argv);cp=subprocess.run(argv,capture_output=True,text=True,timeout=60);(w/(label+'.log')).write_text(cp.stdout+cp.stderr)
  if label=='run':
   m=re.fullmatch(r'ORIGINAL_CLIENT_INIT calls=(\d+) whole_client_frame=checked exact_generator_wiring=checked network_frame=checked\n',cp.stdout);ok=cp.returncode==0 and bool(m) and not cp.stderr;cases=int(m[1]) if m else 0
  else:ok=cp.returncode!=0 and 'member access within null pointer' in cp.stderr
  row={'case':label,'exit_code':cp.returncode,'expectation_met':ok};rows.append(row);print(row,flush=True);assert ok
 v.write_json(w/'result.json',{'all_passed':True,'source_cases':cases,'results':rows,'qualification':'Original client/net-misc/OS units and audited getter/locking/TLS-reset bodies. Transaction-ID wiring checked against an actual netGetRand call on an identical cloned state, not an independent generator oracle. Four NULL-default sanitizer diagnostics are outside the valid-network contract. No randomness-strength claim.'})
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
