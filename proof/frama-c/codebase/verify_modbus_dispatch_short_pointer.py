"""Empty and recognized header-short server requests, using twelve original helper bodies."""
import argparse,pathlib,json,sys,shlex,re,subprocess,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--mode',choices=['general','empty'],default='general');p.add_argument('--callee');args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'modbus').mkdir(parents=True);fn='modbusServerProcessRequest';source='modbus/modbus_server_pdu.c';profile=run/'modbus__modbus_server_pdu.c';template=fn;target=profile/fn;cases=[(1,'ReadCoils'),(2,'ReadDiscreteInputs'),(3,'ReadHoldingRegs'),(4,'ReadInputRegs'),(5,'WriteSingleCoil'),(6,'WriteSingleReg'),(15,'WriteMultipleCoils'),(16,'WriteMultipleRegs'),(22,'MaskWriteReg'),(23,'ReadWriteMultipleRegs')];handlers=['modbusServerProcess'+x+'Req' for _,x in cases];helpers=['modbusServerGetRequestPdu','modbusDumpRequestPdu']+handlers;short='connection->requestAduLen>7';code='connection->requestAdu[7]';allowed=' || '.join('('+code+'=='+str(n)+' && connection->requestAduLen<7+sizeof(Modbus'+x+'Req))' for n,x in cases)
spec='/*@\n'+r' requires \valid_read(connection);'+'\n'+r' requires \initialized(&connection->context) && \initialized(&connection->requestAduLen);'+'\n'+r' requires connection->context==\null || \object_pointer(connection->context);'+'\n requires '+short+r' ==> \initialized(&connection->requestAdu[7]);'+'\n requires '+short+' ==> ('+allowed+');\n requires '+short+r' ==> \valid_read(&connection->context->processPduCallback) && \initialized(&connection->context->processPduCallback) && connection->context->processPduCallback==\null;'+'\n'
if args.mode=='empty':spec+=' requires connection->requestAduLen<=7;\n'
spec+=r' terminates \true; exits \false;'+'\n behavior empty:\n assumes connection->requestAduLen<=7;\n'+r' assigns \result \from indirect:connection,indirect:connection->requestAduLen;'+'\n'+r' ensures \result==ERROR_INVALID_LENGTH;'+'\n behavior short_header:\n assumes '+short+';\n'+r' assigns \result \from indirect:connection,indirect:connection->requestAduLen,indirect:connection->requestAdu[7],indirect:connection->context,indirect:connection->context->processPduCallback;'+'\n'+r' ensures \result==ERROR_INVALID_LENGTH;'+'\n complete behaviors; disjoint behaviors;\n*/\n'
def change(s,name,contract):
 m=re.search(r'\b(?:void\s*\*\s*|error_t\s+)'+name+r'\(',s);assert m,name;i=m.start();a=s.rfind('/*@',0,i);z=s.index('*/',a)+2;a=i if s[z:i].strip() else a;return s[:a]+contract+s[i:]
for rel in [source,source[:-1]+'h','modbus/modbus_server_misc.h','modbus/modbus_debug.h']:
 old=(r/rel).read_text();s=old
 if rel in [source,source[:-1]+'h']:
  s=change(s,fn,spec)
  for h,(_,x) in zip(handlers,cases):s=change(s,h,'/*@\n requires length<sizeof(Modbus'+x+'Req);\n'+r' terminates \true; exits \false;'+'\n'+r' assigns \result \from indirect:length;'+'\n'+r' ensures \result==ERROR_INVALID_LENGTH;'+'\n*/\n')
 if rel.endswith('modbus_server_misc.h'):s=change(s,helpers[0],'/* Actual helper body is analyzed. */\n')
 if rel.endswith('modbus_debug.h'):s=change(s,helpers[1],'/* Actual helper body is analyzed. */\n')
 if rel==source:
  f=next(x for x in inventory.definitions(s) if x['name']==fn);body=s[f['body_start']:f['end']];point=body.index('if(context->processPduCallback != NULL)');point=body.index('{',point)+1;body=body[:point]+'\n      /*@ assert excluded_callback: \\false; */\n'+body[point:]
  for n,x in cases:
   call='         error = modbusServerProcess'+x+'Req(connection,';assert body.count(call)==1;body=body.replace(call,'         /*@ assert header_'+str(n)+': requestLen<sizeof(Modbus'+x+'Req); */\n'+call)
  mark2='   //Any exception?';assert body.count(mark2)==1;body=body.replace(mark2,'   /*@ assert dispatch_result: error==ERROR_INVALID_LENGTH; */\n'+mark2);s=s[:f['body_start']]+body+s[f['end']:]
 assert v.verify.tokens(old)==v.verify.tokens(s)
 for h in ['modbus_server_pdu','modbus_server_misc','modbus_debug']:s=s.replace('#include "modbus/'+h+'.h"','#include "'+str(view/'modbus'/(h+'.h'))+'"')
 (view/rel).write_text(s)
profileh=view/'profile.h';profileh.write_text('#include "core/net.h"\n#include "modbus/modbus_server.h"\n'+''.join('#include "'+str(view/'modbus'/(h+'.h'))+'"\n' for h in ['modbus_server_pdu','modbus_server_misc','modbus_debug']))
parts=[]
for name,file in [(helpers[0],'modbus/modbus_server_misc.c'),(helpers[1],'modbus/modbus_debug.c')]:
 s=(r/file).read_text();f=next(x for x in inventory.definitions(s) if x['name']==name);parts.append(s[f['start']:f['end']])
helper=view/'helpers.c';helper.write_text('#define TRACE_LEVEL MODBUS_TRACE_LEVEL\n#include "'+str(profileh)+'"\n#include "debug.h"\n'+'\n'.join(parts)+'\n');unit=w/'unit.c';unit.write_text('#include "'+str(helper)+'"\n#include "'+str(view/source)+'"\n')
an=shlex.split((profile/'native-command.txt').read_text());an.remove('-fsyntax-only');an[1:1]=['-E','-P'];old=subprocess.check_output(an);an[-1]=str(view/source);new=subprocess.check_output(an);assert old==new;an[-1]=str(unit);joined=subprocess.check_output(an,text=True);audit=[]
for name in helpers+[fn]:
 an[-1]='modbus/modbus_server_misc.c' if name==helpers[0] else 'modbus/modbus_debug.c' if name==helpers[1] else source;separate=subprocess.check_output(an,text=True);f1=next(x for x in inventory.definitions(joined) if x['name']==name);f2=next(x for x in inventory.definitions(separate) if x['name']==name);assert v.verify.tokens(joined[f1['start']:f1['end']])==v.verify.tokens(separate[f2['start']:f2['end']]);audit.append(name)
v.write_json(w/'source-audit.json',{'native_amalgamation_body_identity':audit,'configuration':'Original server PDU baseline; original diagnostic preprocessing retained','header_sizes':{str(n):'sizeof(Modbus'+x+'Req)' for n,x in cases}})
def ass(tag,terms):return ''.join('/*@ assert '+tag+'_'+str(i)+': '+term+'; */\n' for i,term in enumerate(terms))
body='{ModbusClientConnection c;c.context=NULL;c.requestAduLen=Frama_C_unsigned_long_long_interval(0,7);error_t e='+fn+'(&c);\n'+ass('empty',['e==ERROR_INVALID_LENGTH',r'!\initialized(&c.requestAdu[0]) && !\initialized(&c.responseAduLen) && !\initialized(&c.state)'])+'}\n'
body+='{static const ModbusClientConnection c={.context=NULL,.requestAduLen=7};error_t e='+fn+'((ModbusClientConnection*)&c);\n'+ass('readonly_empty',['e==ERROR_INVALID_LENGTH'])+'}\n'
if args.mode=='general':
 for n,x in cases:
  body+='{ModbusServerContext owner;ModbusClientConnection c;c.context=&owner;c.requestAduLen=Frama_C_unsigned_long_long_interval(8,6+sizeof(Modbus'+x+'Req));c.requestAdu[7]='+str(n)+';owner.processPduCallback=NULL;error_t e='+fn+'(&c);\n'+ass('code_'+str(n),['e==ERROR_INVALID_LENGTH',r'!\initialized(&c.responseAduLen) && !\initialized(&c.responseAdu[7]) && !\initialized(&c.requestAdu[8]) && !\initialized(&c.state)',r'!\initialized(&owner.readCoilCallback) && !\initialized(&owner.writeRegCallback)'])+'}\n'
 body+='{static const ModbusServerContext owner={.processPduCallback=NULL};static const ModbusClientConnection c={.context=(ModbusServerContext*)&owner,.requestAduLen=11,.requestAdu={[7]=1}};error_t e='+fn+'((ModbusClientConnection*)&c);\n'+ass('readonly_header',['e==ERROR_INVALID_LENGTH'])+'}\n'
 body+='{ModbusServerContext owner;owner.processPduCallback=NULL;owner.connection[0].context=&owner;owner.connection[0].requestAduLen=16;owner.connection[0].requestAdu[7]=23;error_t e='+fn+'(&owner.connection[0]);\n'+ass('embedded',['e==ERROR_INVALID_LENGTH',r'!\initialized(&owner.connection[0].responseAduLen) && !\initialized(&owner.connection[0].state)'])+'}\n'
body+=r'/*@ assert deliberately_false: \false; */'+'\n';entry=w/'entry.c';entry.write_text('#include "'+str(unit)+'"\n#include <__fc_builtin.h>\nvoid proofEvaGeneratedEntry(void){\n'+body+'}\n')
if args.callee:
 assert args.callee in handlers;fn=args.callee
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index(source)]=str(unit);a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session')
if '-wp-no-pruning' in a:a[a.index('-wp-no-pruning')]='-wp-pruning'
a[a.index('-wp-no-init-const')]='-wp-init-const';a[a.index('-wp-fct')+1]=fn;a[a.index('-rte-initialized')+1]=fn
if '-wp-model' in a:i=a.index('-wp-model');del a[i:i+2]
a+=['-wp-no-filter-init','-wp-print','-wp-model','Typed']
eva_src=target/('eva/'+template+'/command.txt');ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-rte-select')+1]=','.join([fn]+handlers);ev[ev.index('-rte-initialized')+1]=','.join([fn]+handlers);ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns'];a[a.index('-then'):a.index('-then')]=['-inline-calls',','.join(helpers[:2]),'-generated-spec-mode','safe'];ev[ev.index('-main'):ev.index('-main')]=['-inline-calls',','.join(helpers[:2]),'-generated-spec-mode','safe'];a=[x+' -include '+str(profileh) if x.startswith('-cpp-extra-args=') else x for x in a];ev=[x+' -include '+str(profileh) if x.startswith('-cpp-extra-args=') else x for x in ev]
extra={unit,wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.rglob('*.[ch]'))|set(pathlib.Path('/opt/frama-c/share/frama-c/share/libc').rglob('*.h'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 c=['-no-eva','-lib-entry','-wp-why3-config',str(run/'why3.conf')]+a[a.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=fn+',proofEvaGeneratedEntry';c[c.index('-wp-report-json')+1]=str(w/'combined/report.json');c[c.index('-wp-session')+1]=str(w/'combined/session');c+=['-then','-report','-report-csv',str(w/'combined/properties.csv')]
 for mode,cmd in ([('independent',a)] if args.callee else [('eva',ev),('independent',a),('combined',ev+['-then']+c)]):
  try:v.command_run(cmd,w/mode,timeout=180)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status[mode]=str(e)
  if (w/mode/'properties.csv').exists():
   rows=[x for x in csv.DictReader((w/mode/'properties.csv').open(),delimiter='\t') if x['function'] in [fn,'proofEvaGeneratedEntry']+handlers];v.write_json(w/mode/'properties.json',rows);print(mode,collections.Counter(x['status'] for x in rows),flush=True)
  if (w/mode/'report.json').exists():
   g=json.load((w/mode/'report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/mode/'command.log').read_text())==[str(len(g))];print(mode,sum(x['passed'] for x in g),len(g),flush=True)
   for x in g:
    if not x['passed']:print(x['goal'],flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
