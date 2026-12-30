"""Modbus server deinitialization in the existing no-RTOS, tickets-disabled profile."""
import argparse,pathlib,json,sys,shlex,re,subprocess,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--model',choices=['Typed','Region'],default='Typed');p.add_argument('--null-scope',action='store_true');args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'modbus').mkdir(parents=True);fn='modbusServerDeinit';source='modbus/modbus_server.c';profile=run/'modbus__modbus_server.c';template=fn;target=profile/fn;helpers=['osDeleteEvent'];clock=r.parent/'Common/os_port_none.c'
spec=r"""/*@
 requires context==\null || \valid(context);
 terminates \true; exits \false;
 behavior absent:
 assumes context==\null;
 assigns \nothing;
 behavior present:
 assumes context!=\null;
 assigns ((char*)context)[0 .. sizeof(ModbusServerContext)-1] \from indirect:context;
 ensures \initialized((char*)context+(0 .. sizeof(ModbusServerContext)-1));
 ensures \forall integer i; 0<=i<sizeof(ModbusServerContext) ==> ((char*)context)[i]==0;
 complete behaviors; disjoint behaviors;
*/
"""
if args.null_scope:spec=r'''/*@ requires context==\null; terminates \true; exits \false; assigns \nothing; */'''+'\n'
for rel in [source,source[:-1]+'h']:
 old=(r/rel).read_text();i=old.index('void '+fn+'(');aa=old.rfind('/*@',0,i);z=old.index('*/',aa)+2;s=old[:aa]+spec+old[i:] if not old[z:i].strip() else old[:i]+spec+old[i:];assert v.verify.tokens(old)==v.verify.tokens(s);s=s.replace('#include "modbus/modbus_server.h"','#include "'+str(view/'modbus/modbus_server.h')+'"');(view/rel).write_text(s)
profileh=view/'profile.h';profileh.write_text('#include "core/net.h"\n#include "'+str(view/'modbus/modbus_server.h')+'"\n#if MODBUS_SERVER_TLS_SUPPORT != ENABLED || TLS_TICKET_SUPPORT != DISABLED || NET_RTOS_SUPPORT != DISABLED || !defined(_OS_PORT_NONE_H)\n#error Recorded TLS enabled tickets disabled no-RTOS profile required\n#endif\n')
unit=w/'unit.c';unit.write_text('#include "'+str(profileh)+'"\n#include "'+str(view/source)+'"\n#undef TRACE_LEVEL\n#include "'+str(clock)+'"\n')
an=shlex.split((profile/'native-command.txt').read_text());an.remove('-fsyntax-only');an[1:1]=['-E','-P'];old=subprocess.check_output(an);an[-1]=str(view/source);new=subprocess.check_output(an);assert old==new;an[-1]=str(unit);joined=subprocess.check_output(an,text=True);audit=[]
for name in helpers+[fn]:
 an[-1]=str(clock) if name in helpers else source;separate=subprocess.check_output(an,text=True);f1=next(x for x in inventory.definitions(joined) if x['name']==name);f2=next(x for x in inventory.definitions(separate) if x['name']==name);assert v.verify.tokens(joined[f1['start']:f1['end']])==v.verify.tokens(separate[f2['start']:f2['end']]);audit.append(name)
v.write_json(w/'source-audit.json',{'native_amalgamation_body_identity':audit,'tls_enabled':True,'tickets_enabled':False,'rtos_enabled':False})
def ass(tag,terms):return ''.join('/*@ assert '+tag+'_'+str(i)+': '+term+'; */\n' for i,term in enumerate(terms))
body=fn+'(NULL);'+ass('null',['1==1'])+'\n'
body+='{ModbusServerContext c;'+fn+'(&c);'+ass('uninit',[r'\initialized(&c)',r'\forall integer i; 0<=i<sizeof(c) ==> ((char*)&c)[i]==0','c.socket==NULL && c.running==0 && c.stop==0','c.connection[0].state==0 && c.connection[MODBUS_SERVER_MAX_CONNECTIONS-1].state==0'])+'}\n'
body+='{struct {unsigned before;ModbusServerContext c;unsigned after;} s;s.before=Frama_C_unsigned_int_interval(0,4294967295U);s.after=Frama_C_unsigned_int_interval(0,4294967295U);unsigned before=s.before,after=s.after;s.c.running=Frama_C_int_interval(-2147483647-1,2147483647);'+fn+'(&s.c);'+ass('embedded',['s.before==before && s.after==after',r'\initialized(&s.c)',r'\forall integer i; 0<=i<sizeof(s.c) ==> ((char*)&s.c)[i]==0','s.c.running==0 && s.c.socket==NULL'])+'}\n'
if args.null_scope:body=fn+'(NULL);'+ass('null',['1==1'])+'\n'
body+=r'/*@ assert deliberately_false: \false; */'+'\n';entry=w/'entry.c';entry.write_text('#include "'+str(unit)+'"\n#include <__fc_builtin.h>\nvoid proofEvaGeneratedEntry(void){\n'+body+'}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index(source)]=str(unit);a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session')
if '-wp-no-pruning' in a:a[a.index('-wp-no-pruning')]='-wp-pruning'
a[a.index('-wp-no-init-const')]='-wp-init-const';a[a.index('-wp-fct')+1]=fn;a[a.index('-rte-initialized')+1]=fn
if '-wp-model' in a:i=a.index('-wp-model');del a[i:i+2]
a+=['-wp-no-filter-init','-wp-print','-wp-model',args.model]
eva_src=target/('eva/'+template+'/command.txt');ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-rte-select')+1]=fn;ev[ev.index('-rte-initialized')+1]=fn;ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns']
if helpers:
 a[a.index('-then'):a.index('-then')]=['-inline-calls',','.join(helpers),'-generated-spec-mode','safe'];ev[ev.index('-main'):ev.index('-main')]=['-inline-calls',','.join(helpers),'-generated-spec-mode','safe']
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
