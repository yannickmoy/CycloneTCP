"""Read-only successful-export and full-property inventory for a closed WP phase."""
from pathlib import Path
import argparse,json,hashlib,sys,re,shlex,collections
p=argparse.ArgumentParser();p.add_argument('--phase',type=Path,required=True);p.add_argument('--tools',type=Path,required=True);p.add_argument('--out',type=Path,required=True);z=p.parse_args();P=z.phase.resolve();O=z.out.resolve();O.mkdir();sys.path.insert(0,str(z.tools.resolve()));from csv_properties import read_report
J=lambda f:json.loads(f.read_text());H=lambda f:hashlib.sha256(f.read_bytes()).hexdigest();st=J(P/'status.json');assert st['inputs_unchanged'];cs=J(P/'commands.json');assert len(cs)==st['commands'];summaries={};identities={};csv={};warnings={}
for c in cs:
 n=c['name'];d=P/n;argv=c['argv'];assert c==J(d/'status.json')and argv==J(d/'argv.json')and (d/'command.txt').read_text()==shlex.join(argv)+'\n';assert '-wp'in argv and argv[argv.index('-wp-par')+1]=='1'and argv[argv.index('-wp-timeout')+1]=='1';raw=(d/'command.log').read_text();jp=Path(argv[argv.index('-wp-report-json')+1]);selected=argv[argv.index('-wp-fct')+1].split(',');rec={'complete':False,'exit':c['exit'],'timeout':c['timeout'],'selected':selected,'console_scheduled':re.findall(r'\[wp\] (\d+) goals? scheduled',raw),'log_sha256':H(d/'command.log'),'json_sha256':H(jp)if jp.exists()else None};summaries[n]=rec
 if jp.exists():
  try:rows=J(jp)
  except ValueError:rows=None
  if c['exit']==0 and not c['timeout']and isinstance(rows,list)and rows:
   assert all(type(x.get('passed'))is bool and isinstance(x.get('goal'),str)and isinstance(x.get('function'),str)and isinstance(x.get('property'),str)and isinstance(x.get('behavior',''),str)for x in rows)
   keys2=[(x['goal'],x.get('behavior',''))for x in rows];keys4=[(*a,x['function'],x['property'])for a,x in zip(keys2,rows)];assert len(rows)==len(set(keys2))==len(set(keys4));assert all(x['passed']==(x.get('verdict')=='valid')and x['function']in selected for x in rows);identities[n]=keys4
   rec.update(complete=True,total=len(rows),valid=sum(x['passed']for x in rows),rte=sum('_rte_'in x['goal']for x in rows),unproved=[x for x in rows if not x['passed']],console_matches_export=str(len(rows))in rec['console_scheduled'],functions_without_goals=sorted(set(selected)-{x['function']for x in rows}),by_function={f:{'total':sum(x['function']==f for x in rows),'valid':sum(x['function']==f and x['passed']for x in rows)}for f in sorted({x['function']for x in rows})})
   if n=='missing':rec['requirements']=[x for x in rows if 'requires'in x['property']or'_requires'in x['goal']]
   if n=='false-targets':
    controls=[x for x in rows if 'false_post'in x['property']];assert set(x['function']for x in controls)==set(selected);rec['false_post']={f:{'pieces':sum(x['function']==f for x in controls),'valid':sum(x['function']==f and x['passed']for x in controls),'all_valid':all(x['passed']for x in controls if x['function']==f)}for f in selected}
   if n=='helper-send-null':rec['partition']={'behaviors':sorted({x.get('behavior','')for x in rows}),'properties':sorted({x['property']for x in rows}),'qualification':'Only selected behavior obligations; default RTE/global termination not inferred.'}
  else:rec['diagnostic']='Empty/malformed/failed-command export is nonpositive.'
 else:rec['diagnostic']='Missing JSON is nonpositive.'
 cp=Path(argv[argv.index('-report-csv')+1]);
 if cp.exists():
  try:rows,meta=read_report(cp)
  except (AssertionError,UnicodeError)as e:
   if c['exit']==0 and not c['timeout']:raise
   rows=[];meta={'diagnostic':'Failed-command CSV could not be decoded completely; nonpositive.','reader_error':str(e)}
  csv[n]={'raw_sha256':H(cp),'metadata':meta,'rows':rows}
 warnings[n]=['\n'.join(raw.splitlines()[max(0,i-1):i+5])for i,line in enumerate(raw.splitlines())if re.search(r'Warning:|warning:|unsound|unsupported|skipp|error:|Fatal|User Error|assigns:missing',line,re.I)]
summary={'schedules':summaries,'totals':{'complete':sum(x['complete']for x in summaries.values()),'incomplete':sum(not x['complete']for x in summaries.values()),'csv':len(csv),'rows':sum(len(x['rows'])for x in csv.values())},'reviewed':False,'accepted':False,'certified':False}
for name,x in [('summary.json',summary),('goal-identities.json',identities),('literal-csv.json',csv),('warnings.json',warnings)]: (O/name).write_text(json.dumps(x,indent=2)+'\n')
print(summary['totals']);print({n:(x.get('valid'),x.get('total'))for n,x in summaries.items()})
