"""Compare a fresh zero-goal original-C reimport with the checked setup."""
from pathlib import Path
import argparse,json,hashlib,importlib.util,os
p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);a=p.parse_args();e=a.evidence.resolve();rp=Path(__file__).resolve().parent.parent
sp=importlib.util.spec_from_file_location('lane',rp/'original-body-adapter-continuous-v3/lane_importer.py');m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);u=m.upstream()
assert json.loads((e/'calibration3-full/freeze.json').read_text())['unchanged']
a=e/'setup3/parse/effective.c';b=e/'calibration3/parse/effective.c';x=a.read_text();y=b.read_text();assert u.c_tokens(x)==u.c_tokens(y)
contracts={}
for fn in ['osSuspendAllTasks','osResumeAllTasks','swapInt16','swapInt32','ipv6AddrToString','slaacDumpConfig']:
 def one(text):
  rows=[r for r in u.extract(text) if r['function']==fn and r['definition']];assert len(rows)==1,(fn,len(rows));return rows[0]['raw']
 assert one(x)==one(y),fn
 contracts[fn]=hashlib.sha256(one(x).encode()).hexdigest()
receipt=e/'calibration3/parse/reuse-run.json';r=json.loads(receipt.read_text());assert r['analysis']=={'returncode':0} and r['dependencies_equal'] and not r['saved_state_loaded']
result={'effective_tokens_equal':True,'exact_merged_contracts':contracts,'setup_raw_sha256':hashlib.sha256(a.read_bytes()).hexdigest(),'calibration_raw_sha256':hashlib.sha256(b.read_bytes()).hexdigest(),'receipt':str(receipt),'receipt_sha256':hashlib.sha256(receipt.read_bytes()).hexdigest(),'reviewed':False,'accepted':False,'certified':False,'qualification':'Zero-goal reimport equivalence; no proof, no catalog normalization rerun or saved context. Actual Eva display argument serialization is exercised at parsing only.'}
with (e/'calibration3-equivalence.json').open('x') as f:json.dump(result,f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
print('CALIBRATION 6 matched definition contracts; effective tokens equal')
