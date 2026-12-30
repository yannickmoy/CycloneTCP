"""Single coil/register rejection scopes with absent write callbacks."""
import argparse,pathlib,json,sys,shlex,re,subprocess,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--kind',choices=['Coil','Reg'],required=True);args=p.parse_args();kind=args.kind;run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'modbus').mkdir(parents=True);(view/'common').mkdir();fn='modbusServerProcessWriteSingle'+kind+'Req';wire='ModbusWriteSingle'+kind+'Req';addr='outputAddr' if kind=='Coil' else 'regAddr';val='outputValue' if kind=='Coil' else 'regValue';callback='write'+kind+'Callback';source='modbus/modbus_server_pdu.c';profile=run/'modbus__modbus_server_pdu.c';target=profile/fn;helpers=['modbusServerGetResponsePdu','modbusServerLock','modbusServerUnlock','modbusServerWrite'+kind,'swapInt16'];inline=','.join(helpers)
long='length>=sizeof('+wire+')';legal='(request->outputValue==HTONS(0xFF00) || request->outputValue==0)';active=long+(' && '+legal if kind=='Coil' else '')
spec='/*@\n requires '+long+r' ==> \valid_read(request);'+'\n requires '+long+r' ==> \initialized(&request->'+addr+r') && \initialized(&request->'+val+');\n'
for cond in [r'\valid_read(connection)',r'\initialized(&connection->context)',r'\valid_read(connection->context)']:spec+=' requires '+active+' ==> '+cond+';\n'
for f in ['lockCallback','unlockCallback',callback]:spec+=' requires '+active+r' ==> \initialized(&connection->context->'+f+');\n requires '+active+' ==> connection->context->'+f+r'==\null;'+'\n'
spec+=r' terminates \true; exits \false;'+'\n behavior short_request:\n  assumes length<sizeof('+wire+');\n'+r'  assigns \result \from indirect:length;'+'\n'+r'  ensures \result==ERROR_INVALID_LENGTH;'+'\n'
if kind=='Coil':spec+=' behavior invalid_value:\n  assumes '+long+';\n  assumes !'+legal+';\n'+r'  assigns \result \from indirect:length,indirect:request,indirect:request->outputValue;'+'\n'+r'  ensures \result==ERROR_INVALID_VALUE;'+'\n'
spec+=' behavior absent_write:\n  assumes '+active+';\n'+r'  assigns \result \from indirect:length,indirect:connection,indirect:connection->context,'+'\n'+r'   indirect:connection->context->lockCallback,indirect:connection->context->unlockCallback,'+'\n   indirect:connection->context->'+callback+(',indirect:request,indirect:request->outputValue' if kind=='Coil' else '')+';\n'+r'  ensures \result==ERROR_INVALID_ADDRESS;'+'\n complete behaviors; disjoint behaviors;\n*/\n'
for rel in [source,source[:-1]+'h']:
 old=(r/rel).read_text();i=old.index('error_t '+fn+'(');a=old.rfind('/*@',0,i);z=old.index('*/',a)+2;assert not old[z:i].strip();s=old[:a]+spec+old[i:]
 if rel.endswith('.c'):
  ff=next(x for x in inventory.definitions(s) if x['name']==fn);body=s[ff['body_start']:ff['end']];mark='   //Point to the Modbus response PDU';assert body.count(mark)==1;body=body.replace(mark,r'   /*@ assert excluded_response: \false; */'+'\n'+mark)
  if kind=='Coil':
   mark='   //Lock access to Modbus table';assert body.count(mark)==1;body=body.replace(mark,r'   /*@ assert wire_value_accepted: request->outputValue==HTONS(0xFF00) || request->outputValue==0; */'+'\n'+mark)
  s=s[:ff['body_start']]+body+s[ff['end']:]
 assert v.verify.tokens(old)==v.verify.tokens(s)
 for h in ['modbus_server_pdu','modbus_server_misc']:s=s.replace('#include "modbus/'+h+'.h"','#include "'+str(view/'modbus'/(h+'.h'))+'"')
 (view/rel).write_text(s)
old=(r/'modbus/modbus_server_misc.h').read_text();s=old
for name in helpers[:-1]:
 m=re.search(r'\b(?:void\s*\*?|error_t)\s*'+name+r'\(',s);assert m,name;i=m.start();a=s.rfind('/*@',0,i);z=s.index('*/',a)+2;assert not s[z:i].strip();s=s[:a]+'/*@ */\n'+s[i:]
assert v.verify.tokens(old)==v.verify.tokens(s);(view/'modbus/modbus_server_misc.h').write_text(s)
old=(r.parent/'Common/cpu_endian.h').read_text();s=old;i=s.index('uint16_t swapInt16(');a=s.rfind('/*@',0,i);z=s.index('*/',a)+2;assert not s[z:i].strip();s=s[:a]+'/*@ */\n'+s[i:];assert v.verify.tokens(old)==v.verify.tokens(s);(view/'common/cpu_endian.h').write_text(s)
profileh=view/'profile.h';profileh.write_text('#include "'+str(view/'common/cpu_endian.h')+'"\n#include "core/net.h"\n#include "modbus/modbus_server.h"\n#include "'+str(view/'modbus/modbus_server_misc.h')+'"\n#include "'+str(view/'modbus/modbus_server_pdu.h')+'"\n');helper=view/'helpers.c';bodies=[]
for name in helpers:
 file=r.parent/'Common/cpu_endian.c' if name=='swapInt16' else r/'modbus/modbus_server_misc.c';s=file.read_text();ff=next(x for x in inventory.definitions(s) if x['name']==name);bodies.append(s[ff['start']:ff['end']])
helper.write_text('#include "'+str(profileh)+'"\n'+'\n'.join(bodies)+'\n');unit=w/'unit.c';unit.write_text('#include "'+str(helper)+'"\n#include "'+str(view/source)+'"\n')
an=shlex.split((profile/'native-command.txt').read_text());an.remove('-fsyntax-only');an[1:1]=['-E','-P'];old=subprocess.check_output(an);an[-1]=str(view/source);new=subprocess.check_output(an);assert old==new
body='size_t shortLen=Frama_C_interval(0,4);error_t error='+fn+'(NULL,NULL,shortLen);\n'+r'/*@ assert short_null: error==ERROR_INVALID_LENGTH; */'+'\nstatic const ModbusServerContext owner={0};static const ModbusClientConnection connection={.context=(ModbusServerContext*)&owner};static const '+wire+' ro={.'+addr+'=0xFFFF,.'+val+'=0};\nerror='+fn+'((ModbusClientConnection*)(&connection+1),&ro+1,shortLen);\n'+r'/*@ assert short_onepast: error==ERROR_INVALID_LENGTH; */'+'\n'+wire+' request;request.'+addr+'=Frama_C_interval(0,65535);request.'+val+'=Frama_C_interval(0,65535);size_t length=Frama_C_unsigned_long_long_interval(5,18446744073709551615ULL);error='+fn+'((ModbusClientConnection*)&connection,&request,length);\n'+r'/*@ assert arbitrary_value: error=='+('((request.outputValue==HTONS(0xFF00)||request.outputValue==0)?ERROR_INVALID_ADDRESS:ERROR_INVALID_VALUE)' if kind=='Coil' else 'ERROR_INVALID_ADDRESS')+'; */\nerror='+fn+'((ModbusClientConnection*)&connection,&ro,5);\n'+r'/*@ assert readonly_request: error==ERROR_INVALID_ADDRESS; */'+'\nModbusServerContext partial;ModbusClientConnection partialConnection;partialConnection.context=&partial;partial.lockCallback=NULL;partial.unlockCallback=NULL;partial.'+callback+'=NULL;request.'+val+'=HTONS(0xFF00);error='+fn+'(&partialConnection,&request,5);\n'+r'/*@ assert partial_initialized: error==ERROR_INVALID_ADDRESS; */'+'\n'
if kind=='Coil':body+='request.outputValue=HTONS(0x1234);error='+fn+'(NULL,&request,length);\n'+r'/*@ assert invalid_null_connection: error==ERROR_INVALID_VALUE; */'+'\n'
body+=r'/*@ assert deliberately_false: \false; */'+'\n';entry=w/'entry.c';entry.write_text('#include "'+str(unit)+'"\n#include <__fc_builtin.h>\nvoid proofEvaGeneratedEntry(void){\n'+body+'}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index(source)]=str(unit);a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session')
if '-wp-no-pruning' in a:a[a.index('-wp-no-pruning')]='-wp-pruning'
a[a.index('-wp-no-init-const')]='-wp-init-const';a[a.index('-wp-fct')+1]=fn;a[a.index('-rte-initialized')+1]=fn;a+=['-wp-no-filter-init','-wp-print','-wp-model','Typed']
eva_src=target/('eva/'+fn+'/command.txt');ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-rte-select')+1]=fn;ev[ev.index('-rte-initialized')+1]=fn;ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns']
a[a.index('-then'):a.index('-then')]=['-inline-calls',inline,'-generated-spec-mode','safe'];ev[ev.index('-main'):ev.index('-main')]=['-inline-calls',inline,'-generated-spec-mode','safe']
a=[x+' -include '+str(profileh) if x.startswith('-cpp-extra-args=') else x for x in a];ev=[x+' -include '+str(profileh) if x.startswith('-cpp-extra-args=') else x for x in ev]
extra={unit,wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.rglob('*.[ch]'))|set(pathlib.Path('/opt/frama-c/share/frama-c/share/libc').rglob('*.h'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 c=['-no-eva','-lib-entry','-wp-why3-config',str(run/'why3.conf')]+a[a.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=fn+',proofEvaGeneratedEntry';c[c.index('-wp-report-json')+1]=str(w/'combined/report.json');c[c.index('-wp-session')+1]=str(w/'combined/session');c+=['-then','-report','-report-csv',str(w/'combined/properties.csv')]
 for mode,cmd in [('eva',ev),('independent',a),('combined',ev+['-then']+c)]:
  try:v.command_run(cmd,w/mode,timeout=180)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status[mode]=str(e)
  if (w/mode/'properties.csv').exists():
   rows=[x for x in csv.DictReader((w/mode/'properties.csv').open(),delimiter='\t') if x['function'] in [fn,'proofEvaGeneratedEntry']];v.write_json(w/mode/'properties.json',rows);print(mode,collections.Counter(x['status'] for x in rows),flush=True)
  if (w/mode/'report.json').exists():
   g=json.load((w/mode/'report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/mode/'command.log').read_text())==[str(len(g))];print(mode,sum(x['passed'] for x in g),len(g),flush=True)
   for x in g:
    if not x['passed']:print(x['goal'],flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
