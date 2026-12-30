"""Recorded final validation/audit/first-tests/render only; no analyzer replay or seal."""
from pathlib import Path
import argparse,json,sys,subprocess,hashlib
p=argparse.ArgumentParser();p.add_argument('--assets-root',type=Path,required=True);p.add_argument('--out',type=Path,required=True);z=p.parse_args();A=z.assets_root.resolve();O=z.out.resolve();assert not O.exists();O.mkdir();R=Path.cwd();P=Path(__file__).resolve().parent;C=R/'proof/frama-c/specs/contracts/packages/tftp-client-io';py=[sys.executable,'-B'];J=lambda p:json.loads(p.read_text());steps=[]
def reader(name,script,args):return py+[str(P/'record_reader.py'),'--assets',str(A),'--extra-root',str(P),'--extra-root',str(C),'--extra-root',str(R/'fixes/tftp-read-file-counter-alias'),'--out',str(A/(name+'-record')),'--',*py,str(P/script),*args,'--out',str(A/name)]
steps.append(('consumers-01',reader('consumers-01','consumers.py',['--tools',str(P),'--contracts',str(C/'v2')])))
args=['--assets',str(A),'--baseline',str(A/'baseline-01')]
for label,phase in [('assess-eva','assess-eva-01'),('assess-wp','assess-wp-01'),('native','native-01'),('final-eva','final-eva-01'),('final-wp','final-wp-01')]:args+=['--phase',str(A/phase),'--sdk',str(A/(phase+'-sdk')),'--runtime',str(A/(phase+'-runtime')),'--label',label]
steps.append(('validation-01',reader('validation-01','validate_final.py',args)))
steps.append(('audit-tests-01',reader('audit-tests-01','audit_tests.py',['--assets',str(A),'--validation',str(A/'validation-01')])))
steps.append(('preview-01',reader('preview-01','render.py',['--assets',str(A),'--validation',str(A/'validation-01'),'--audit',str(A/'audit-tests-01')])))
assert all(not(A/name).exists()for name,_ in steps);pins={str(f):hashlib.sha256(f.read_bytes()).hexdigest()for root in [P,C]for f in root.rglob('*')if f.is_file()};(O/'plan.json').write_text(json.dumps({'argv':[sys.executable,*sys.argv],'cwd':str(R),'steps':steps,'pins':pins},indent=2)+'\n');records=[]
for name,cmd in steps:
 assert all(hashlib.sha256(Path(k).read_bytes()).hexdigest()==v for k,v in pins.items());print('START',name,flush=True)
 with(O/(name+'.log')).open('w')as stream:rc=subprocess.run(cmd,cwd=R,stdout=stream,stderr=subprocess.STDOUT).returncode
 records.append({'name':name,'argv':cmd,'exit':rc});(O/'commands.json').write_text(json.dumps(records,indent=2)+'\n');assert rc==0,(name,rc);st=J(A/(name+'-record')/'status.json');assert st['inputs_unchanged']and st['installed_paths_unchanged'];print('CLOSED',name,flush=True)
(O/'status.json').write_text(json.dumps({'exit':0,'steps':len(records),'reviewed':False,'accepted':False,'certified':False},indent=2)+'\n')
