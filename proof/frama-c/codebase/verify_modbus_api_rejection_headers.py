"""Ten Modbus API invalid-argument and inactive-state scopes; original transaction bodies retained."""
import argparse,pathlib,json,sys,shlex,re,subprocess,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'modbus').mkdir(parents=True);source='modbus/modbus_client.c';profile=run/'modbus__modbus_client.c';original=(r/source).read_text();defs=[x for x in inventory.definitions(original) if x['name'].startswith('modbusClient') and any(a in x['name'] for a in ['Read','Write'])];names=[x['name'] for x in defs];assert len(names)==10;fn=names[0];target=profile/fn;specs={};meta=[]
active='context->state==MODBUS_CLIENT_STATE_CONNECTED || context->state==MODBUS_CLIENT_STATE_SENDING || context->state==MODBUS_CLIENT_STATE_RECEIVING || context->state==MODBUS_CLIENT_STATE_COMPLETE'
for f in defs:
 name=f['name'];signature=original[f['start']:f['body_start']];params=re.search(r'\((.*)\)\s*\{',signature,re.S).group(1);decls=[x.strip() for x in params.split(',')];argsnames=[re.search(r'(\w+)\s*$',x).group(1) for x in decls];ptrs=[argsnames[i] for i,x in enumerate(decls) if '*' in x];limits={}
 body=original[f['body_start']:f['end']]
 for q,lim in re.findall(r'if\((\w+) < 1 \|\| \w+ > (\d+)\)',body):limits[q]=int(lim)
 reject=' || '.join([x+'==NULL' for x in ptrs]+[f'{q}<1 || {q}>{lim}' for q,lim in limits.items()]);deps=', '.join('indirect:'+x for x in ptrs+list(limits));spec='/*@\n'+f' requires ({reject}) || (\\valid_read(&context->state) && \\initialized(&context->state) && !({active}));\n'+r' terminates \true; exits \false;'+'\n'+f' behavior rejected:\n assumes {reject};\n assigns \\result \\from {deps};\n ensures \\result==ERROR_INVALID_PARAMETER;\n behavior inactive:\n assumes !({reject});\n assigns \\result \\from {deps}, indirect:context->state;\n ensures \\result==ERROR_NOT_CONNECTED;\n complete behaviors; disjoint behaviors;\n*/\n';specs[name]=spec;meta.append({'name':name,'declarations':decls,'arguments':argsnames,'pointers':ptrs,'limits':limits,'rejection':reject})
for rel in [source,source[:-1]+'h']:
 old=(r/rel).read_text();s=old
 for x in meta:
  name=x['name'];i=s.index('error_t '+name+'(');a=s.rfind('/*@',0,i);z=s.index('*/',a)+2;a=a if not s[z:i].strip() else i;s=s[:a]+specs[name]+s[i:]
  if rel.endswith('.c'):
   f=next(a for a in inventory.definitions(s) if a['name']==name);body=s[f['body_start']:f['end']];assert body.count('while(!error)')==1
   inv='/*@ loop invariant error==NO_ERROR || error==ERROR_NOT_CONNECTED;\n loop invariant !('+active+');\n loop assigns error;\n loop variant error==NO_ERROR ? 1 : 0; */\n   '
   body=body.replace('while(!error)',inv+'while(!error)')
   for marker in ['//Format request','//Send Modbus request and wait for a matching response','//Parse response']:
    assert marker in body;body=body.replace(marker,r'/*@ assert excluded_transaction: \false; */'+'\n         '+marker)
   s=s[:f['body_start']]+body+s[f['end']:]
 assert v.verify.tokens(old)==v.verify.tokens(s);s=s.replace('#include "modbus/modbus_client.h"','#include "'+str(view/'modbus/modbus_client.h')+'"');(view/rel).write_text(s)
unit=w/'unit.c';unit.write_text('#include "'+str(view/source)+'"\n');an=shlex.split((profile/'native-command.txt').read_text());an.remove('-fsyntax-only');an[1:1]=['-E','-P'];old=subprocess.check_output(an);an[-1]=str(view/source);new=subprocess.check_output(an);assert old==new
v.write_json(w/'source-audit.json',{'native_preprocessing_identical':True,'original_transaction_branches_retained':True,'matching_contracts':specs});v.write_json(w/'targets.json',meta)
body=''
for j,x in enumerate(meta):
 name=x['name'];body+='{\nstatic const ModbusClientContext ro={.state=MODBUS_CLIENT_STATE_DISCONNECTED};\nModbusClientContext partial; partial.state=(ModbusClientState)Frama_C_unsigned_int_interval(6,4294967295U);\nuint16_t cell;\n'
 vals={}
 for decl,arg in zip(x['declarations'],x['arguments']):
  if arg=='context':vals[arg]='&partial'
  elif arg in x['pointers']:vals[arg]='('+decl.rsplit(arg,1)[0].strip()+')(&cell+1)'
  elif arg in x['limits']:body+='uint_t '+arg+'=Frama_C_unsigned_int_interval(1,'+str(x['limits'][arg])+');\n';vals[arg]=arg
  elif 'bool_t' in decl:body+='bool_t '+arg+'=Frama_C_interval(-2147483647-1,2147483647);\n';vals[arg]=arg
  else:body+='uint16_t '+arg+'=(uint16_t)Frama_C_unsigned_int_interval(0,65535);\n';vals[arg]=arg
 cases=[]
 for ptr in x['pointers']:
  vs=vals.copy();vs[ptr]='NULL';cases.append((vs,'ERROR_INVALID_PARAMETER'))
 for q,lim in x['limits'].items():
  for val in ['0','Frama_C_unsigned_int_interval('+str(lim+1)+',4294967295U)']:
   vs=vals.copy();vs[q]=val;vs['context']='(ModbusClientContext *)(&ro+1)';cases.append((vs,'ERROR_INVALID_PARAMETER'))
 cases.append((vals.copy(),'ERROR_NOT_CONNECTED'));vs=vals.copy();vs['context']='(ModbusClientContext *)&ro';cases.append((vs,'ERROR_NOT_CONNECTED'))
 for k,(vs,expected) in enumerate(cases):body+='error_t e'+str(k)+'='+name+'('+','.join(vs[a] for a in x['arguments'])+');\n/*@ assert f'+str(j)+'_'+str(k)+': e'+str(k)+'=='+expected+'; */\n'
 body+=r'/*@ assert f'+str(j)+r'_cell_unread: !\initialized(&cell); */'+'\n'+r'/*@ assert f'+str(j)+r'_partial_unread: !\initialized(&partial.transactionId); */'+'\n}\n'
body+=r'/*@ assert deliberately_false: \false; */'+'\n';entry=w/'entry.c';entry.write_text('#include "'+str(unit)+'"\n#include <__fc_builtin.h>\nvoid proofEvaGeneratedEntry(void){\n'+body+'}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index(source)]=str(unit);a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session')
if '-wp-no-pruning' in a:a[a.index('-wp-no-pruning')]='-wp-pruning'
a[a.index('-wp-no-init-const')]='-wp-init-const';a[a.index('-wp-fct')+1]=','.join(names);a[a.index('-rte-initialized')+1]=','.join(names);a+=['-wp-no-filter-init','-wp-print','-wp-model','Typed']
eva_src=target/('eva/'+fn+'/command.txt');ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-rte-select')+1]=','.join(names);ev[ev.index('-rte-initialized')+1]=','.join(names);ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns']
extra={unit,wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.rglob('*.[ch]'))|set(pathlib.Path('/opt/frama-c/share/frama-c/share/libc').rglob('*.h'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 c=['-no-eva','-lib-entry','-wp-why3-config',str(run/'why3.conf')]+a[a.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=','.join(names+['proofEvaGeneratedEntry']);c[c.index('-wp-report-json')+1]=str(w/'combined/report.json');c[c.index('-wp-session')+1]=str(w/'combined/session');c+=['-then','-report','-report-csv',str(w/'combined/properties.csv')]
 for mode,cmd in [('eva',ev),('independent',a),('combined',ev+['-then']+c)]:
  try:v.command_run(cmd,w/mode,timeout=180)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status[mode]=str(e)
  if (w/mode/'properties.csv').exists():
   rows=[x for x in csv.DictReader((w/mode/'properties.csv').open(),delimiter='\t') if x['function'] in names+['proofEvaGeneratedEntry']];v.write_json(w/mode/'properties.json',rows);print(mode,collections.Counter(x['status'] for x in rows),flush=True)
  if (w/mode/'report.json').exists():
   g=json.load((w/mode/'report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/mode/'command.log').read_text())==[str(len(g))];print(mode,sum(x['passed'] for x in g),len(g),flush=True)
   for x in g:
    if not x['passed']:print(x['goal'],flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
