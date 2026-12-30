import pathlib,json,subprocess,hashlib,os
D=pathlib.Path(__file__).resolve().parent;R=D.parents[1];O=D/'policy-tests';O.mkdir(exist_ok=False);h=lambda p:hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
files=[p for p in (R/'proof/frama-c').rglob('*.py') if '__pycache__' not in p.parts]+[R/x for x in json.loads((D/'before.json').read_text())['files']]+[pathlib.Path(__file__)]
pins={str(p):h(p) for p in files};(O/'inputs-before.json').write_text(json.dumps(pins,indent=2)+'\n');rows=[]
for name,argv in [('policy',['python3','-m','unittest','discover','-s','proof/frama-c','-p','test_proof_policy.py']),('feature',['python3','-m','unittest','discover','-s','proof/frama-c/codebase','-p','test_features.py'])]:
 with (O/(name+'.log')).open('w') as f:rc=subprocess.run(argv,cwd=R,stdout=f,stderr=subprocess.STDOUT,timeout=100).returncode
 rows.append({'name':name,'argv':argv,'exit':rc});print(name,rc)
(O/'status.json').write_text(json.dumps(rows,indent=2)+'\n');after={p:h(p) for p in pins};(O/'inputs-after.json').write_text(json.dumps(after,indent=2)+'\n');assert after==pins and all(x['exit']==0 for x in rows)
for p in O.rglob('*'):
 if p.is_file():
  with p.open('rb') as f:os.fsync(f.fileno())
os.sync()
