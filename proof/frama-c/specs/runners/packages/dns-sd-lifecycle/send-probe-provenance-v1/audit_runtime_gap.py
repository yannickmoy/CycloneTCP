"""Read-only postseal coverage qualification; never infer historical file hashes."""
from pathlib import Path
import argparse,hashlib,json
p=argparse.ArgumentParser();p.add_argument('--diagnostic',type=Path,required=True);p.add_argument('--evidence',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();assert not a.out.exists();a.out.mkdir(parents=True)
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
files=[Path(__file__),a.diagnostic,a.evidence/'publication01/SEAL.json'];d=json.loads(a.diagnostic.read_text());stages={}
for name in ['preparation-full04','formal-full03','native-capture01','native-capture02','tests-capture01']:
 b=a.evidence/name/'inputs-before.json';f=a.evidence/name/'inputs-after.json';files.extend([b,f]);before=json.loads(b.read_text());after=json.loads(f.read_text());assert before==after;rows=[]
 for tool in d['tools']:
  binary=str(Path(tool['argv'][1]).resolve());paths=[binary,*tool['resolved_dependencies']]
  rows.append({'observed_later_tool':tool['argv'],'captured_inputs':[x for x in paths if x in before],'absent_inputs':[x for x in paths if x not in before],'historical_captured_hashes':{x:before[x] for x in paths if x in before}})
 stdlib=Path(d['python_stdlib']);stages[name]={'manifest':str(b),'manifest_sha256':h(b),'entries':len(before),'stable_record':True,'tools':rows,'python_stdlib_captured_path_count':sum(Path(x).is_relative_to(stdlib) for x in before)}
pins={str(x):h(x) for x in files};result={'qualification':'Postseal manifest-membership audit against later observed tool paths. Missing historical hashes are not reconstructed. Frama/Opam/plugin/share coverage did not establish complete compiler/Python/prover runtime closure. Native02 whole-GCC capture is separate from formal03. Earlier sealed bytes unchanged; no analysis/test rerun. Future wrappers must capture selected executable/child/static-or-dynamic dependency paths and Python runtime prospectively.','later_diagnostic':str(a.diagnostic),'later_diagnostic_sha256':h(a.diagnostic),'sealed_result':str(a.evidence/'publication01/SEAL.json'),'stages':stages,'inputs':pins,'reviewed':False,'accepted':False,'certified':False};(a.out/'result.json').write_text(json.dumps(result,indent=2)+'\n');assert all(h(Path(x))==v for x,v in pins.items());(a.out/'freeze.json').write_text(json.dumps({'unchanged':True,'inputs':pins},indent=2)+'\n')
for name,s in stages.items():print(name,{Path(x['observed_later_tool'][1]).name:x['absent_inputs'] for x in s['tools'] if x['absent_inputs']},'python_stdlib_entries',s['python_stdlib_captured_path_count'])
