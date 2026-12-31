"""Captured read-only consumer-loop qualification and unchanged-output corroboration."""
from pathlib import Path
import argparse,hashlib,json,os
p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);p.add_argument('--prior',type=Path,required=True);p.add_argument('--runtime-before',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();assert not a.out.exists();e=a.evidence.resolve();prior=a.prior.resolve();captured=json.loads(a.runtime_before.read_text());reads={}
h=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
def read(p):
 p=Path(p).resolve();assert captured.get(str(p))==h(p),('Uncaptured audit read',p);reads[str(p)]=h(p);return json.loads(p.read_text())
rows=[]
for base,tag in [(prior,'01'),(prior,'02'),(e,'01')]:
 generated=read(base/('prepared'+tag)/'generated-inputs-before.json');before=read(base/('consumption-full'+tag)/'inputs-before.json');after=read(base/('consumption-full'+tag)/'inputs-after.json');assert before==after
 missing=[]
 for path,binding in generated.items():
  if before.get(path,before.get(binding['resolved']))==binding['sha256']:continue
  q=Path(path).resolve();assert captured.get(str(q))==h(q)==binding['sha256'];reads[str(q)]=h(q);missing.append({'path':path,'resolved':binding['resolved'],'sha256':binding['sha256']})
 assert len(missing)==(6 if base==e else (5 if tag=='01'else 8)),(base,tag,len(missing));rows.append({'task':str(base),'consumer':tag,'generated_manifest_sha256':h(base/('prepared'+tag)/'generated-inputs-before.json'),'missing_from_own_historical_capture':missing,'interpretation':'Template-package rehashes were outside this read-only consumer own before/after scope; captured concrete C/ACSL views and analyzer phases remain separately bound. No retrospective scope extension.'})
old=read(e/'consumption01/consumption.json');new=read(e/'consumption02/consumption.json');oldbody=old.pop('body_audit');newbody=new.pop('body_audit');assert old==new and oldbody['sha256']==newbody['sha256'];assert read(oldbody['path'])==read(newbody['path'])
formal=read(e/'formal-full01/inputs-before.json');assert formal==read(e/'formal-full01/inputs-after.json');corrected=read(e/'consumption-full02/inputs-before.json');assert corrected==read(e/'consumption-full02/inputs-after.json');assert read(e/'consumption-full02/freeze.json')['unchanged']and read(e/'consumption-full02/status.json')['exit']==0
for row in rows:
 if row['task']==str(e):
  for x in row['missing_from_own_historical_capture']:assert formal.get(x['path'])==x['sha256']and corrected.get(x['path'])==x['sha256']
for path,digest in reads.items():assert h(path)==digest
a.out.mkdir(parents=True)
result={'cases':rows,'corrected_consumer':{'path':str(e/'consumption02/consumption.json'),'sha256':h(e/'consumption02/consumption.json'),'original_path':str(e/'consumption01/consumption.json'),'original_sha256':h(e/'consumption01/consumption.json'),'effective_interfaces':len(old['comparison_effective_contracts']),'source_inputs':len(old['source_inputs']),'equal_except_body_audit_output_path':True,'body_audit_bytes_equal':True,'all_six_template_files_present_in_formal_and_corrected_consumer_captures':True},'read_hashes':reads,'scope':'Auxiliary consumer coverage correction only. Existing formal01 continues to bind historical consumption01, with this explicit auxiliary qualification; analysis inputs include the actual template package and concrete generated contracts. Corrected consumption02 is a separate read-only corroboration, no parse/Eva/WP/native rerun or substitution of solver outcomes. Historical Cache seals and existing supplements are untouched.','reviewed':False,'accepted':False,'certified':False}
with(a.out/'result.json').open('x')as f:json.dump(result,f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
print(json.dumps({'historical_cases':len(rows),'missing_auxiliary_paths':sum(len(x['missing_from_own_historical_capture'])for x in rows),'matching_interfaces':len(old['comparison_effective_contracts']),'source_inputs':len(old['source_inputs'])}))
