"""Fresh changed-fixture M/optimized strict compile/PP/M; unchanged unit bindings retained explicitly."""
from pathlib import Path
import argparse,hashlib,json,os,shlex,subprocess,time
HERE=Path(__file__).resolve().parent
h=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
def save(p,x):
 with p.open('x')as f:json.dump(x,f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
def plan(e,out):
 old=json.loads((e/'native-prepared03/logical-schedule.json').read_text());fixture=HERE.parent/'header-native-source-v3/native.c';rows=[]
 for key in ['original-plain','original-san','candidate-plain','candidate-san']:
  for role,name in [('dependency','M-before-'),('compile','strict-'),('preprocessing','PP-'),('dependency','M-after-')]:
   row=next(x for x in old if x['name']==name+key+'-3');row=json.loads(json.dumps(row));row['argv']=[str(fixture)if x.endswith('/header-native-source-v2/native.c')else x for x in row['argv']]
   if role=='compile':
    row['name']='compile-'+key+'-3';row['argv']=['-c'if x=='-fsyntax-only'else x for x in row['argv']]+['-o',str(out/(key+'-3.o'))];row['role']='compile'
   rows.append(row)
 assert len(rows)==16 and len({x['name']for x in rows})==16
 return rows
p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);p.add_argument('--out',type=Path,required=True);p.add_argument('--runtime-before',type=Path,required=True);p.add_argument('--plan-only',action='store_true');a=p.parse_args();rows=plan(a.evidence,a.out)
if a.plan_only:print(json.dumps(rows,indent=2));raise SystemExit
assert not a.out.exists();a.out.mkdir();save(a.out/'schedule.json',rows);before=json.loads(a.runtime_before.read_text());prior=a.evidence/'native-prepared03/headers.json';old=json.loads(prior.read_text());assert old['before']==old['after'];bindings={k:v for k,v in old['before'].items()if not k.endswith('-3')};assert len(bindings)==12
for values in bindings.values():
 for path,digest in values.items():assert before.get(path)==digest and h(path)==digest,path
fresh={'before':{},'after':{}};statuses=[]
for row in rows:
 log=a.out/(row['name']+'.log');save(a.out/(row['name']+'.argv.json'),row);t=time.monotonic()
 with log.open('xb')as f:r=subprocess.run(row['argv'],cwd=row['cwd'],stdout=f,stderr=subprocess.STDOUT,timeout=90)
 status={'returncode':r.returncode,'log_sha256':h(log),'elapsed':time.monotonic()-t};save(a.out/(row['name']+'.status.json'),status);statuses.append(status);assert r.returncode==0,row
 text=log.read_text()
 if row['role']=='compile':assert not text.strip(),row
 if row['role']=='dependency':
  paths=shlex.split(text.replace('\\\n',' ').split(':',1)[1]);found={}
  for name in paths:
   x=Path(name);x=(x if x.is_absolute()else Path(row['cwd'])/x).resolve();digest=h(x);assert before.get(str(x))==digest,x;found[str(x)]=digest
  fresh[row['when']][row['unit']]=found
assert fresh['before']==fresh['after']and len(fresh['before'])==4
for flavor in ['plain','san']:
 values=[]
 for label,root in [('original',a.evidence/'snapshot01/project/CycloneTCP'),('candidate',a.evidence/'prepared01/candidate/CycloneTCP')]:values.append((a.out/('PP-'+label+'-'+flavor+'-3.log')).read_text().replace(str(root.parent),'PROJECT'))
 assert values[0]==values[1],flavor
all_bindings={**bindings,**fresh['before']};save(a.out/'headers.json',{'before':all_bindings,'after':all_bindings});save(a.out/'result.json',{'commands':16,'fresh_fixture_sets':4,'retained_nonfixture_sets':12,'retained_from':str(prior),'retained_sha256':h(prior),'fresh':fresh,'fixture_sha256':h(HERE.parent/'header-native-source-v3/native.c'),'scope':'Twelve original/candidate source-unit dependency sets historical, rehashed against current before capture; four changed-fixture dependency sets discovered before/after optimized strict compilation and preprocessing. No linker/program execution.'});print(json.dumps({'commands':16,'fresh':4,'retained':12}))
