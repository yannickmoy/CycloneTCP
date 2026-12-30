"""Absent callback scopes for the original TLS-enabled Modbus server wrappers."""
import argparse,pathlib,json,sys,shlex,re,subprocess,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
callbacks={'Lock':['lockCallback'],'Unlock':['unlockCallback'],'ReadCoil':['readCoilCallback'],'ReadDiscreteInput':['readDiscreteInputCallback','readCoilCallback'],'WriteCoil':['writeCoilCallback'],'ReadHoldingReg':['readHoldingRegCallback','readRegCallback'],'ReadInputReg':['readInputRegCallback','readRegCallback'],'WriteReg':['writeRegCallback']}
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--function',choices=callbacks,required=True);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'modbus').mkdir(parents=True);name=args.function;fn='modbusServer'+name;fields=callbacks[name];void=name in ['Lock','Unlock'];read=name.startswith('Read');coil='Coil' in name or name=='ReadDiscreteInput';source='modbus/modbus_server_misc.c';profile=run/'modbus__modbus_server_misc.c';target=profile/'modbusServerTranslateExceptionCode'
spec='/*@\n'+r' requires \valid_read(connection);'+'\n'+r' requires \initialized(&connection->context);'+'\n'+r' requires \valid_read(connection->context);'+'\n'
for f in fields:spec+=r' requires \initialized(&connection->context->'+f+');\n'+r' requires connection->context->'+f+r'==\null;'+'\n'
spec+=r' terminates \true;'+'\n'+r' exits \false;'+'\n'
if void:spec+=r' assigns \nothing;'+'\n'
else:spec+=r' assigns \result \from indirect:connection,indirect:connection->context,'+','.join('indirect:connection->context->'+f for f in fields)+';\n'+r' ensures \result==ERROR_INVALID_ADDRESS;'+'\n'
spec+='*/\n'
for rel in [source,source[:-1]+'h']:
 old=(r/rel).read_text();s=old;i=s.index(('void ' if void else 'error_t ')+fn+'(');a=s.rfind('/*@',0,i);z=s.index('*/',a)+2;assert not s[z:i].strip();s=s[:a]+spec+s[i:];assert v.verify.tokens(old)==v.verify.tokens(s);s=s.replace('#include "modbus/modbus_server_misc.h"','#include "'+str(view/'modbus/modbus_server_misc.h')+'"');(view/rel).write_text(s)
unit=view/source;profileh=view/'profile.h';profileh.write_text('#include "modbus/modbus_server.h"\n#include "'+str(view/'modbus/modbus_server_misc.h')+'"\n')
a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];a[-1]=source;old=subprocess.check_output(a);a[-1]=str(unit);new=subprocess.check_output(a);assert old==new
outtype='bool_t' if coil else 'uint16_t'
def call(conn,out):
 c=fn+'('+conn
 if not void:c+=',address,'+(out if read else 'state,commit' if coil else 'value,commit')
 return ('' if void else 'error_t e=')+c+');\n'
def asserts(tag,terms):return ''.join('/*@ assert case_'+tag+'_'+str(i)+': '+t+'; */\n' for i,t in enumerate(terms))
body='uint16_t address=(uint16_t)Frama_C_unsigned_int_interval(0,65535);uint16_t value=(uint16_t)Frama_C_unsigned_int_interval(0,65535);bool_t state=Frama_C_interval(INT_MIN,INT_MAX),commit=Frama_C_interval(INT_MIN,INT_MAX);\n'
for shape in ['separate','embedded']:
 for mode in (['null','uninitialized','readonly','onepast','alias'] if read else ['unused']):
  body+='{ModbusServerContext c;ModbusClientConnection separate;'+outtype+' output;static const '+outtype+' ro=17;\n';conn='c.connection[0]' if shape=='embedded' else 'separate';body+=conn+'.context=&c;\n'+''.join('c.'+f+'=NULL;\n' for f in fields)
  out={'null':'NULL','uninitialized':'&output','readonly':'('+outtype+'*)&ro','onepast':'('+outtype+'*)(&ro+1)','alias':'&c.'+('running' if coil else 'port'),'unused':'NULL'}[mode]
  body+=call('&'+conn,out);terms=[] if void else ['e==ERROR_INVALID_ADDRESS']
  terms += [conn+'.context==&c',r'!\initialized(&'+conn+'.socket)',r'!\initialized(&c.port)',r'!\initialized(&c.running)',r'!\initialized(&output)']+['c.'+f+r'==\null' for f in fields];body+=asserts(shape+'_'+mode,terms)+'}\n'
body+='{static const ModbusServerContext c={0};static const ModbusClientConnection connection={.context=(ModbusServerContext*)&c};'+call('(ModbusClientConnection*)&connection','NULL')+asserts('readonly',([] if void else ['e==ERROR_INVALID_ADDRESS'])+['connection.context==&c','c.port==0','c.running==0'])+'}\n'+r'/*@ assert deliberately_false: \false; */'+'\n'
entry=w/'entry.c';entry.write_text('#include "'+str(unit)+'"\n#include <__fc_builtin.h>\n#include <limits.h>\nvoid proofEvaGeneratedEntry(void){\n'+body+'}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index(source)]=str(unit);a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session');a[a.index('-wp-fct')+1]=fn;a[a.index('-rte-initialized')+1]=fn;a+=['-wp-no-filter-init','-wp-print']
eva_src=target/'eva/modbusServerTranslateExceptionCode/command.txt';ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');ev[ev.index('-rte-select')+1]=fn;ev[ev.index('-rte-initialized')+1]=fn;i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns']
a=[x+' -include '+str(profileh) if x.startswith('-cpp-extra-args=') else x for x in a];ev=[x+' -include '+str(profileh) if x.startswith('-cpp-extra-args=') else x for x in ev]
extra={unit,wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.rglob('*.[ch]'))|set(pathlib.Path('/opt/frama-c/share/frama-c/share/libc').rglob('*.h'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 c=['-no-eva','-lib-entry','-wp-why3-config',str(run/'why3.conf')]+a[a.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=fn+',proofEvaGeneratedEntry';c[c.index('-wp-report-json')+1]=str(w/'combined/report.json');c[c.index('-wp-session')+1]=str(w/'combined/session');c+=['-then','-report','-report-csv',str(w/'combined/properties.csv')]
 for mode,cmd in [('eva',ev),('independent',a),('combined',ev+['-then']+c)]:
  try:v.command_run(cmd,w/mode,timeout=180)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status[mode]=str(e)
  if (w/mode/'properties.csv').exists():
   rows=[x for x in csv.DictReader((w/mode/'properties.csv').open(),delimiter='\t') if x['function'] in [fn,'proofEvaGeneratedEntry']];v.write_json(w/mode/'properties.json',rows);print(name,mode,collections.Counter(x['status'] for x in rows),flush=True)
  if (w/mode/'report.json').exists():
   g=json.load((w/mode/'report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/mode/'command.log').read_text())==[str(len(g))];print(name,mode,sum(x['passed'] for x in g),len(g),flush=True)
   for x in g:
    if not x['passed']:print(x['goal'],flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
