"""Read-only actual materialization/contract/schedule gate before analysis."""
from pathlib import Path
import argparse,json,importlib.util,sys,hashlib,os,re
p=argparse.ArgumentParser();p.add_argument('--setup',type=Path,required=True);p.add_argument('--plans',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();a.out.mkdir();rp=Path(__file__).resolve().parent.parent
sp=importlib.util.spec_from_file_location('reuse',rp/'original-body-reuse-continuous-v6/replay.py');m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);u=m.load_upstream();setup=a.setup/'parse'
assert json.loads((a.setup.parent/(a.setup.name+'-full/freeze.json')).read_text())['unchanged']
assert json.loads((setup/'analysis.status.json').read_text())=={'returncode':0}
text=(setup/'effective.c').read_text();rows=u.extract(text);bindings={}
for name in ['slaacDumpConfig','ipv6AddrToString','osSuspendAllTasks','osResumeAllTasks','swapInt16','swapInt32']:
 matches=[x for x in rows if x['function']==name];assert len(matches)==1 and matches[0]['definition'],name
 bindings[name]={'contract':matches[0]['body'],'raw_sha256':hashlib.sha256(matches[0]['raw'].encode()).hexdigest()}
for name in ['swapInt16','swapInt32']:
 assert 'ensures' in bindings[name]['contract'] and 'terminates \\true' in bindings[name]['contract'],name
for name in ['osSuspendAllTasks','osResumeAllTasks','swapInt16','swapInt32']:
 exc=json.loads((setup/('original-definition-exception-'+name+'.json')).read_text());assert exc['executable_tokens_equal'] and exc['initialization_bridge'] is False
 assert not set(exc['unconsumed_model_files'])&set(exc['active_dependencies'])
 counts={name:len(re.findall(r'loop invariant\s+'+name+r':',text)) for name in ['search_index','zero_bounds','zero_length','run_index','format_index','format_zero_bounds','format_zero_length','display_index']};assert all(counts[k]==(4 if k=='display_index' else 1) for k in counts),counts
definitions=m.definition_names(text);schedule=json.loads((a.plans/'schedule.json').read_text());checks=[]
for phase,stages in schedule['phases'].items():
 for row in stages:
  args=json.loads((a.plans/row['analysis']).read_text())
  for flag in m.SELECT:
   for i,x in enumerate(args):
    if x==flag:assert set(args[i+1].split(','))<=definitions,(row,flag,args[i+1])
  checks.append({'phase':phase,'name':row['name'],'args_sha256':hashlib.sha256((a.plans/row['analysis']).read_bytes()).hexdigest()})
consumption=json.loads((setup/'resolved/project-consumption.json').read_text());assert consumption['body_source']=='original profile-resolved C, not a normalized-C reparse'
(a.out/'result.json').write_text(json.dumps({'bindings':bindings,'schedule':checks,'consumption_sha256':hashlib.sha256((setup/'resolved/project-consumption.json').read_bytes()).hexdigest(),'original_definition_exceptions':['osSuspendAllTasks','osResumeAllTasks','swapInt16','swapInt32'],'reviewed':False,'accepted':False,'certified':False,'qualification':'Zero-goal structure/merged-interface gate; no proof, helper closure or formatter output initialization claim.'},indent=2)+'\n');os.sync();print('PREFLIGHT',len(checks),'scheduled exact analysis arrays')
