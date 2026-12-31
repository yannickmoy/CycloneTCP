"""Pin final read-only report or one-shot local publication commands."""
from pathlib import Path
import argparse,hashlib,json,os
p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);p.add_argument('--phase',choices=['report','seal'],required=True);p.add_argument('--out',type=Path,required=True);p.add_argument('--delivery',type=Path,required=True);a=p.parse_args();e=a.evidence.resolve();here=Path(__file__).resolve().parent;P=here.parent;root=e/'snapshot01/project/CycloneTCP';wrapper=P/'runtime-v5/capture.py';report=P/'timestamp-extension-report-v2';publication=P/'timestamp-extension-publication-v1'
assets=[P/x for x in ['snapshot-v3','runtime-v5','timestamp-extension-baseline-v1','timestamp-extension-preparation-v1','timestamp-extension-consumption-v1','timestamp-extension-consumption-v2','timestamp-extension-type-probe-v1','timestamp-extension-formal-v1','timestamp-extension-native-v1','timestamp-extension-audit-v1','timestamp-extension-audit-v2','timestamp-extension-operations-v1','timestamp-extension-operations-v2','timestamp-extension-publication-v1','timestamp-extension-report-v1','timestamp-extension-final-map-v1','timestamp-extension-report-v2','timestamp-extension-final-map-v2']]
assets += [P.parents[2]/'contracts/packages/ntp-utilities/timestamp-extension-v1',P.parent/'dns-sd-lifecycle/start-stop-audit-v1']
# P is specs/runners/packages/ntp-utilities; parent indexing is checked explicitly.
assert all(x.is_dir() for x in assets),[str(x) for x in assets if not x.is_dir()]
extra_files=[]
if a.phase=='report':
 inner=['python3','-B',str(report/'finalize_scope.py'),'--evidence',str(e),'--out',str(e/'final-report02')]
 inputs=[here,report,wrapper.parent,e/'baseline01',e/'validation01',e/'native-audit01',e/'native-attribution01']
 argv=['python3','-B',str(wrapper),'--root',str(root),'--out',str(e/'final-report-full02')]
 for directory in inputs:argv+=['--input-root',str(directory)]
 for name in ['FORMAL_CAPTURE_QUALIFICATION.json','FORMAL_CAPTURE_QUALIFICATION02.json','NATIVE_READER_CAPTURE_QUALIFICATION.json','PROFILE_CAPTURE_CENSUS01.json','NATIVE_ORACLE_SCOPE.json']:
  argv+=['--config',str(e/name)]
 validation=json.loads((e/'validation01/result.json').read_text())
 kinds={'initialization','mem_access','pointer_value','pointer_alignment','signed_overflow','unsigned_overflow','division_by_zero','loop invariant'}
 for name,stage in validation['stages'].items():
  if stage['kind']!='finite-eva-from':continue
  extra_files.append(e/'formal01'/name/'properties.csv')
  rows=[r for r in stage['properties']['rows'] if r[5] in ['Unknown','Invalid or unreachable'] and (r[4].startswith('precondition') or r[4] in kinds)]
  if rows and not stage['from_scope']['pruning_or_unknown_cuts']:extra_files.append(e/'formal01'/name/'proof.log')
 for path in extra_files:argv+=['--config',str(path)]
 argv+=['--config',str(a.out.resolve()),'--why3-config',str(e/'baseline01/run/why3.conf'),'--',*inner]
else:
 inner=['python3','-B',str(publication/'publish.py'),'seal','--root',str(root),'--evidence',str(e),'--out',str(e/'publication01'),'--scope',str(e/'final-report02/SCOPE.md'),'--delivery',str(a.delivery.resolve())]
 for path in assets:inner+=['--assets',str(path)]
 inputs=assets+[e/'validation01',e/'native-audit01',e/'native-attribution01',e/'final-report02',e/'tests01'];argv=inner
for path in [*here.glob('*.py'),*report.glob('*.py'),*publication.glob('*.py')]:compile(path.read_text(),str(path),'exec')
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
pins={str(path):sha(path) for directory in inputs for path in directory.rglob('*') if path.is_file()}
pins.update({str(path):sha(path) for path in extra_files})
for name in ['FORMAL_MAP01.json','NATIVE_MAP01.json','PREDECESSOR_ANCHORS.json','FORMAL_CAPTURE_QUALIFICATION02.json','NATIVE_READER_CAPTURE_QUALIFICATION.json','PROFILE_CAPTURE_CENSUS01.json','NATIVE_ORACLE_SCOPE.json']:
 path=e/name;pins[str(path)]=sha(path)
data={'argv':argv,'inner_argv':inner,'pins':pins,'phase':a.phase,'source_packages':[str(x) for x in assets],'producer':{'path':str(Path(__file__).resolve()),'sha256':sha(Path(__file__))},'scope':'Read-only scoped report aggregation or one-shot manifest/publication. No analysis/native rerun or acceptance; preserve failed setup and capture qualification lineage. Seal execution receipt belongs outside evidence root to avoid active-output manifest ambiguity.'}
with a.out.open('x')as f:json.dump(data,f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
print(json.dumps({'map':str(a.out),'sha256':sha(a.out),'assets_roots':len(assets),'pins':len(pins)}))
