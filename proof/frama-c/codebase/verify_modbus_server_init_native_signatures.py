"""Original server initializer and no-RTOS event implementation with complete frames."""
import argparse,pathlib,json,sys,shlex,subprocess,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);a=p.parse_args();run=a.run.resolve();w=a.out.resolve();w.mkdir();profile=run/'modbus__modbus_server.c'
s=(r/'core/net.c').read_text();f=next(x for x in inventory.definitions(s) if x['name']=='netGetDefaultContext');decl='static NetContext *netDefaultContext;';assert s.count(decl)==1;helper=w/'default_context.c';helper.write_text('#include "core/net.h"\n'+decl+'\n'+s[f['start']:f['end']]+'\nvoid proofSetDefaultContext(NetContext *p){netDefaultContext=p;}\n')
an=shlex.split((profile/'native-command.txt').read_text());an.remove('-fsyntax-only');an[1:1]=['-E','-P'];an[-1]='core/net.c';orig=subprocess.check_output(an,text=True);an[-1]=str(helper);new=subprocess.check_output(an,text=True);f=next(x for x in inventory.definitions(orig) if x['name']=='netGetDefaultContext');g=next(x for x in inventory.definitions(new) if x['name']=='netGetDefaultContext');assert v.verify.tokens(orig[f['start']:f['end']])==v.verify.tokens(new[g['start']:g['end']]);v.write_json(w/'source-audit.json',{'netGetDefaultContext_original_body':True,'original_static_declaration':decl,'test_only_default_context_setter':True})
fields=['interface','port','unitId','timeout','openCallback','closeCallback','lockCallback','unlockCallback','readCoilCallback','readDiscreteInputCallback','writeCoilCallback','readRegCallback','readHoldingRegCallback','readInputRegCallback','writeRegCallback','processPduCallback','tickCallback','tlsInitCallback'];h=(r/'modbus/modbus_server.h').read_text();callbacks=[];setters=''
for field in fields:
 if not field.endswith('Callback'):continue
 typ=re.search(r'\b(\w+)\s+'+field+r';',h)[1];m=re.search(r'typedef\s+(error_t|void)\s+\(\*'+typ+r'\)\s*\((.*?)\);',h,re.S);assert m,typ;name='fixture_'+field;callbacks.append('static '+m[1]+' '+name+'('+m[2]+'){abort();}\n');setters+='s.'+field+'=(x&1)?'+name+':NULL;'
test=w/'test.c';test.write_text(r'''
#include "modbus/modbus_server.h"
#include <assert.h>
#include <string.h>
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
_Static_assert(MODBUS_SERVER_TLS_SUPPORT==ENABLED && TLS_TICKET_SUPPORT==DISABLED && NET_RTOS_SUPPORT==DISABLED,"recorded profile");
void proofSetDefaultContext(NetContext *p);
'''+''.join(callbacks)+r'''
static unsigned long cases;
static void check(unsigned x,unsigned mode){
 ModbusServerContext c,want;ModbusServerSettings s,saved;NetContext a,b,old_a,old_b;NetInterface iface,old_iface;
 memset(&c,0xa5,sizeof c);memset(&s,0x5a,sizeof s);memset(&a,0x17,sizeof a);memset(&b,0x23,sizeof b);memset(&iface,0x31,sizeof iface);
 unsigned word=x*65537U;s.task.stackSize=((size_t)word<<32)|~word;s.task.priority=~word;s.port=(uint16_t)x;s.unitId=(uint8_t)x;s.timeout=word;
 s.netContext=mode<2?&b:NULL;s.interface=mode==1 || mode==2 || mode==3?&iface:NULL;iface.netContext=mode==3?NULL:&b;NetContext *fallback=mode==5?NULL:&a;proofSetDefaultContext(fallback);
'''+setters+r'''
 memcpy(&saved,&s,sizeof s);memcpy(&old_a,&a,sizeof a);memcpy(&old_b,&b,sizeof b);memcpy(&old_iface,&iface,sizeof iface);memset(&want,0,sizeof want);want.taskParams=s.task;want.taskId=OS_INVALID_TASK_ID;want.netContext=s.netContext?s.netContext:s.interface?s.interface->netContext:fallback;
'''+''.join('want.'+field+'=s.'+field+';\n' for field in fields)+r'''
 assert(modbusServerInit(&c,&s)==NO_ERROR);assert(!memcmp(&c,&want,sizeof c));assert(!memcmp(&s,&saved,sizeof s));assert(!memcmp(&a,&old_a,sizeof a));assert(!memcmp(&b,&old_b,sizeof b));assert(!memcmp(&iface,&old_iface,sizeof iface));assert(netGetDefaultContext()==fallback);cases++;
}
int main(void){
 assert(modbusServerInit(NULL,NULL)==ERROR_INVALID_PARAMETER);cases++;
 static const ModbusServerContext c={0};static const ModbusServerSettings s={0};assert(modbusServerInit((ModbusServerContext*)&c,NULL)==ERROR_INVALID_PARAMETER);cases++;assert(modbusServerInit(NULL,&s)==ERROR_INVALID_PARAMETER);cases++;
 for(unsigned x=0;x<65536;x++)for(unsigned mode=0;mode<6;mode++)check(x,mode);
 printf("ORIGINAL_SERVER_INIT calls=%lu whole_context_settings_interface_network_frames=checked readonly_invalid=2 nonnull_callback_patterns=1\n",cases);return 0;
}
''')
units=[r/'modbus/modbus_server.c',r.parent/'Common/os_port_none.c',helper];extra={pathlib.Path(__file__),test,run/'run-inputs.json',profile/'native-command.txt',profile/'config/net_config.h'}|set(units);before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 cmd=shlex.split((profile/'native-command.txt').read_text());cmd[0]='gcc';cmd.remove('-fsyntax-only');cmd=cmd[:-1]+['-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-fno-omit-frame-pointer','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration']+[str(x) for x in units]+[str(test),'-Wl,--gc-sections','-o',str(w/'test')];v.command_run(cmd,w,'compile',120);v.command_run([str(w/'test')],w,'run',60);s=(w/'run.log').read_text();assert s=='ORIGINAL_SERVER_INIT calls=393219 whole_context_settings_interface_network_frames=checked readonly_invalid=2 nonnull_callback_patterns=1\n';v.write_json(w/'result.json',{'passed':True,'source_cases':393219,'source_audit':str(w/'source-audit.json'),'original_units':[str(x) for x in units],'qualification':'Original server/no-RTOS units, source-body-audited default-context helper and original static declaration; test-only setter selects that static state. All callback slots alternate NULL/valid aborting function pointers, never invoked. Native source padding initialized; full representation frames are specific to this native build.'});print(s,end='')
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
