"""All23 diagnostic short-packet exits under the unchanged DEBUG-enabled profile."""
import argparse,pathlib,json,sys,shlex,re,subprocess,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'modbus').mkdir(parents=True);source='modbus/modbus_debug.c';profile=run/'modbus__modbus_debug.c';original=(r/source).read_text();defs=[x for x in inventory.definitions(original) if x['name'].startswith('modbusDump')];names=[x['name'] for x in defs];assert len(names)==23;fn=names[0];target=profile/fn;specs={};meta=[]
for f in defs:
 name=f['name'];signature=original[f['start']:f['body_start']];m=re.search(r'\(const\s+(\w+)\s*\*\s*(\w+),\s*size_t\s+length\)',signature);assert m,(name,signature);typ,ptr=m.groups();bound='1' if typ=='void' else 'sizeof('+typ+')';spec='/*@\n requires length<'+bound+';\n'+r' terminates \true; exits \false;'+'\n'+r' assigns \result \from indirect:length;'+'\n'+r' ensures \result==ERROR_INVALID_LENGTH;'+'\n*/\n';specs[name]=spec;meta.append({'name':name,'type':typ,'pointer':ptr,'bound':bound})
for rel in [source,source[:-1]+'h']:
 old=(r/rel).read_text();s=old
 for name in names:
  i=s.index('error_t '+name+'(');a=s.rfind('/*@',0,i);z=s.index('*/',a)+2;assert not s[z:i].strip();s=s[:a]+specs[name]+s[i:]
  if rel.endswith('.c'):
   f=next(x for x in inventory.definitions(s) if x['name']==name);body=s[f['body_start']:f['end']];m=re.search(r'if\(length (?:< sizeof\(\w+\)|== 0)\)\s*\{\s*return ERROR_INVALID_LENGTH;\s*\}',body);assert m,name;body=body[:m.end()]+'\n'+r'   /*@ assert excluded_payload: \false; */'+'\n'+body[m.end():];s=s[:f['body_start']]+body+s[f['end']:]
 assert v.verify.tokens(old)==v.verify.tokens(s);s=s.replace('#include "modbus/modbus_debug.h"','#include "'+str(view/'modbus/modbus_debug.h')+'"');(view/rel).write_text(s)
unit=w/'unit.c';unit.write_text('#include "'+str(view/source)+'"\n');an=shlex.split((profile/'native-command.txt').read_text());an.remove('-fsyntax-only');an[1:1]=['-E','-P'];old=subprocess.check_output(an);an[-1]=str(view/source);new=subprocess.check_output(an);assert old==new;native=new.decode();audit=[]
for x in meta:
 f=next(a for a in inventory.definitions(native) if a['name']==x['name']);body=native[f['body_start']:f['end']];assert re.search(r'\b'+x['pointer']+r'\b',body),x['name'];audit.append({'name':x['name'],'debug_payload_branch_present':True,'native_body':body})
macro=an.copy();macro.remove('-P');macro.insert(1,'-dM');macros=subprocess.check_output(macro,text=True);selected=[line for line in macros.splitlines() if re.search(r'\b(?:MODBUS_TRACE_LEVEL|TRACE_LEVEL|TRACE_LEVEL_DEBUG|MODBUS_CLIENT_SUPPORT|MODBUS_SERVER_SUPPORT)\b',line)];v.write_json(w/'source-audit.json',{'native_preprocessing_identical':True,'unchanged_trace_macro_definitions':selected,'bodies':audit});v.write_json(w/'targets.json',meta)
body=''
for j,x in enumerate(meta):
 name=x['name'];typ=x['type'] if x['type']!='void' else 'uint8_t';body+='{'+'static const '+typ+' ro={0};'+typ+' partial;\n'
 ranges=[('short','0',x['bound']+'-1','ERROR_INVALID_LENGTH')]
 for label,lo,hi,expected in ranges:
  body+='{size_t length=Frama_C_unsigned_long_long_interval('+lo+','+hi+');\n'
  for k,ptr in enumerate(['NULL','&ro','&ro+1','&partial']):body+='error_t e'+str(k)+'='+name+'('+ptr+',length);\n/*@ assert f'+str(j)+'_'+label+'_'+str(k)+': e'+str(k)+'=='+expected+'; */\n'
  body+='}\n'
 body+=r'/*@ assert f'+str(j)+r'_unread: !\initialized(&partial); */'+'\n}\n'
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
