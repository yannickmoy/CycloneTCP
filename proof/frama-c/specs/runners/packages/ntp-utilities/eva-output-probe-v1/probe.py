"""Bounded tool-only comparison of Eva initial-state message filtering."""
from pathlib import Path
import argparse,collections,hashlib,json,os,subprocess,re
p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);p.add_argument('--out',type=Path,required=True);p.add_argument('--reader',type=Path,required=True);p.add_argument('--plan-only',action='store_true');a=p.parse_args();here=Path(__file__).resolve().parent;source=here/'probe.c';rows=[]
for entry in ['entry','falseEntry']:
 for mode in ['plain','filtered']:
  out=a.out/(entry+'-'+mode);argv=['frama-c','-machdep','x86_64','-main',entry]
  if mode=='filtered':argv+=['-eva-msg-key=-initial-state']
  argv+=[str(source),'-then','-rte','-rte-select',entry,'-rte-initialized',entry,'-then','-no-rte','-eva','-eva-precision','4','-eva-no-remove-redundant-alarms','-then','-report','-report-csv',str(out/'properties.csv')]
  rows.append({'entry':entry,'mode':mode,'argv':argv,'cwd':str(a.root),'wall_seconds':15,'out':str(out)})
if a.plan_only:print(json.dumps(rows,indent=2));raise SystemExit
assert not a.out.exists();a.out.mkdir(parents=True)
def save(p,x):
 with p.open('x')as f:json.dump(x,f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
def h(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
save(a.out/'schedule.json',rows)
import importlib.util
spec=importlib.util.spec_from_file_location('literal_reader',a.reader);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);data={}
for row in rows:
 out=Path(row['out']);out.mkdir();save(out/'command.json',row)
 with (out/'log').open('xb')as f:
  try:r=subprocess.run(row['argv'],cwd=row['cwd'],stdout=f,stderr=subprocess.STDOUT,timeout=row['wall_seconds']);status={'returncode':r.returncode,'timeout':False}
  except subprocess.TimeoutExpired:status={'returncode':None,'timeout':True}
 save(out/'status.json',{**status,'log_sha256':h(out/'log')});assert status=={'returncode':0,'timeout':False}
 table=m.rows(out/'properties.csv');text=(out/'log').read_text();data[(row['entry'],row['mode'])]={'properties':table,'log':text}
checks=[]
for entry in ['entry','falseEntry']:
 plain=data[(entry,'plain')];filtered=data[(entry,'filtered')]
 assert collections.Counter(map(tuple,plain['properties']['rows']))==collections.Counter(map(tuple,filtered['properties']['rows']))
 assert '[eva:initial-state]'in plain['log'] and '[eva:initial-state]'not in filtered['log']
 assertions=[r for r in plain['properties']['rows'] if r[3]==entry and r[4]=='user assertion'];assert len(assertions)==1 and assertions[0][5]==('Valid' if entry=='entry' else 'Invalid or unreachable')
 def final(text):
  match=re.search(r'\[eva:final-states\] Values at end of function '+entry+r':\n(.*?)(?=\n\[|\Z)',text,re.S);assert match;return match[1]
 assert final(plain['log'])==final(filtered['log'])
 prop='positive_post'if entry=='entry'else'negative_post';needle="assertion '"+prop+"' got status "
 alarms=[[line for line in x['log'].splitlines()if needle in line]for x in [plain,filtered]];assert alarms[0]==alarms[1]
 if entry=='falseEntry':assert alarms[0] and any('invalid'in x for x in alarms[0])
 checks.append({'entry':entry,'row_count':len(plain['properties']['rows']),'same_exact_seven_field_multiset':True,'final_state':final(plain['log']),'named_assertion_alarm_lines':alarms[0],'initial_state_filter_effective':True})
save(a.out/'result.json',{'checks':checks,'source_sha256':h(source),'reader_sha256':h(a.reader),'scope':'Tool-only positive/false assertion contexts; exact property/negative alarm/final-state equality under an output message-category filter. No NTP proof replay or result transfer; no settings changed in active captures.','reviewed':False,'accepted':False,'certified':False});print(json.dumps({'comparisons':len(checks),'commands':len(rows)}))
