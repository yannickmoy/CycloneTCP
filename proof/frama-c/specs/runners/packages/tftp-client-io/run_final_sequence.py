"""Fixed sequential final pass; stop on orchestration/capture failure, never retry."""
from pathlib import Path
import argparse,json,sys,subprocess,hashlib,os
p=argparse.ArgumentParser();p.add_argument('--assets-root',type=Path,required=True);p.add_argument('--out',type=Path,required=True);z=p.parse_args();A=z.assets_root.resolve();O=z.out.resolve();assert not O.exists();O.mkdir();P=Path(__file__).resolve().parent;B=A/'baseline-01';D=A/'assets-final-01';I=A/'import-final-01';E=A/'final-eva-01';R=Path.cwd();J=lambda p:json.loads(p.read_text());py=[sys.executable,'-B'];steps=[]
def phase(name,mode,extra=[]):return py+[str(P/'run_phase_final.py'),'--run',str(B),'--assets',str(D),'--out',str(A/name),'--phase',mode,*extra]
def reader(name,script,args):return py+[str(P/'record_reader.py'),'--assets',str(A),'--extra-root',str(P),'--out',str(A/(name+'-record')),'--',*py,str(P/script),*args,'--out',str(A/name)]
steps.append(('setup-final-01',phase('setup-final-01','setup')))
steps.append(('setup-final-audit-01',reader('setup-final-audit-01','audit_setup.py',['--assets',str(D),'--phase',str(A/'setup-final-01'),'--sdk',str(A/'setup-final-01-sdk'),'--runtime',str(A/'setup-final-01-runtime')])))
steps.append(('import-final-01',phase('import-final-01','import')))
steps.append(('final-eva-01',phase('final-eva-01','final-eva',['--imports',str(I)])))
steps.append(('inspect-final-eva-01',reader('inspect-final-eva-01','inspect_assessment.py',['--phase',str(E)])))
steps.append(('inspect-final-from-01',reader('inspect-final-from-01','inspect_from.py',['--phase',str(E),'--tools',str(P)])))
steps.append(('final-wp-01',phase('final-wp-01','final-wp',['--imports',str(I),'--eva',str(E)])))
steps.append(('inspect-final-wp-01',reader('inspect-final-wp-01','analyze_wp_v2.py',['--phase',str(A/'final-wp-01'),'--tools',str(P)])))
for name,_ in steps:assert not(A/name).exists()
plan={'argv':[sys.executable,*sys.argv],'cwd':str(R),'steps':steps,'qualification':'Fixed final sequence; no unchanged helper rerun. Original target bodies, dependency-only revision; separately native-tested repair is not consumed here.','pins':{str(f):hashlib.sha256(f.read_bytes()).hexdigest()for root in [P,R/'proof/frama-c/specs/contracts/packages/tftp-client-io']for f in root.rglob('*')if f.is_file()}}
(O/'plan.json').write_text(json.dumps(plan,indent=2)+'\n');records=[]
for name,cmd in steps:
 assert all(hashlib.sha256(Path(k).read_bytes()).hexdigest()==v for k,v in plan['pins'].items());print('START',name,flush=True)
 with(O/(name+'.log')).open('w')as stream:rc=subprocess.run(cmd,cwd=R,stdout=stream,stderr=subprocess.STDOUT).returncode
 rec={'name':name,'argv':cmd,'exit':rc};records.append(rec);(O/'commands.json').write_text(json.dumps(records,indent=2)+'\n');assert rc==0,(name,rc)
 if '-record'in ' '.join(cmd):assert J(A/(name+'-record')/'status.json')['inputs_unchanged']
 else:assert J(A/(name+'-runtime')/'freeze.json')['unchanged']and J(A/(name+'-runtime')/'status.json')['exit']==0
 print('CLOSED',name,flush=True)
(O/'status.json').write_text(json.dumps({'exit':0,'steps':len(records),'reviewed':False,'accepted':False,'certified':False},indent=2)+'\n')
for f in O.rglob('*'):
 if f.is_file():
  with f.open('rb')as q:os.fsync(q.fileno())
