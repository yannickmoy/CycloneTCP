"""Read-only ParseAnRecord preparation lineage bound to actual closed captures."""
from pathlib import Path
import argparse,hashlib,json
h=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();E=a.evidence;assert not a.out.exists()
checks=[('baseline-full01','BASELINE_MAP01.json','Original15-second diagnostic profile; wrapper success does not certify target.'),('preparation-full01','PREPARATION_MAP01.json','Original/reference/bare/imported readiness;763effectiveinterfaces and actual24units; unchanged helper contracts.'),('formal-preparation-full01','FORMAL_PREPARATION_MAP01.json','Canonical site/publication, actual-M, fixture strict compile and freshzero-goalparse. Byte-backed8-byteUDP storage.'),('native-preparation-full01','NATIVE_PREPARATION_MAP01.json','396actual-M/strict/preprocessing commands;12exactunsuppressed sign-compare original failures followed by narrow allowed diagnostics, no link/program.'),('source-audit-full01','SOURCE_AUDIT_MAP01.json','Read-only all763mergedinterfaces,actualbaseline omissions, selecteddirectcallcensus and48literalPPpairs/96Msets.'),('reader-preflight-full01','READER_PREFLIGHT_MAP01.json','Reader syntax and7syntheticvoidexit controls; no targetanalysis.')]
records=[]
for capture,mp,scope in checks:
 d=E/capture;b=json.loads((d/'inputs-before.json').read_text());assert b==json.loads((d/'inputs-after.json').read_text());assert json.loads((d/'freeze.json').read_text())['unchanged'];status=json.loads((d/'status.json').read_text());assert status['exit']==0
 records.append({'capture':str(d),'count':len(b),'before_sha256':h(d/'inputs-before.json'),'after_sha256':h(d/'inputs-after.json'),'map':str(E/mp),'map_sha256':h(E/mp),'actual_outer_status':status,'scope':scope})
result={'records':records,'unexecuted_maps':[],'scope':'Same final candidate source and helper clauses; no substantive refinement or retry. Diagnostic baseline/readiness and reader controls are not target proofs. Native and formal fixture declarations both use byte-backedUDP storage but are distinct finite contexts; no portable effective-type/provenance theorem.'}
a.out.write_text(json.dumps(result,indent=2)+'\n')
