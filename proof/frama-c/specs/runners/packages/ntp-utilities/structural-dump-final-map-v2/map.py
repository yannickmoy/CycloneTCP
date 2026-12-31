"""Pin final read-only aggregation or one-shot source-bound local publication."""
from pathlib import Path
import argparse,hashlib,json,os
p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);p.add_argument('--phase',choices=['report','seal'],required=True);p.add_argument('--out',type=Path,required=True);p.add_argument('--delivery',type=Path,required=True);a=p.parse_args();e=a.evidence.resolve();here=Path(__file__).resolve().parent;P=here.parent;root=e/'snapshot01/project/CycloneTCP';wrapper=P/'runtime-v5/capture.py';report=P/'structural-dump-report-v2';publication=P/'structural-dump-publication-v1'
assets=[P/x for x in ['snapshot-v3','runtime-v5','structural-dump-baseline-v1','structural-dump-preparation-v1','structural-dump-consumption-v1','structural-dump-formal-v1','structural-dump-native-source-v1','structural-dump-native-v1','structural-dump-maps-v1','structural-dump-maps-v2','structural-dump-audit-v1','structural-dump-audit-v2','structural-dump-audit-v3','structural-dump-operations-v1','structural-dump-operations-v2','structural-dump-operations-v3','structural-dump-publication-v1','structural-dump-report-v1','structural-dump-final-map-v1','structural-dump-report-v2','structural-dump-final-map-v2']]
assets += [P.parents[2]/'contracts/packages/ntp-utilities'/x for x in ['structural-dump-v1','structural-dump-v2']]+[P.parent/'dns-sd-lifecycle/start-stop-audit-v1']
assert all(x.is_dir() for x in assets)
if a.phase=='report':
 inner=['python3','-B',str(report/'finalize_scope.py'),'--evidence',str(e),'--out',str(e/'final-report02')]
 inputs=[here,report,wrapper.parent,e/'baseline01',e/'validation01',e/'native-audit01',e/'native-attribution01',e/'consumption02',e/'prepared01',e/'formal-full01',e/'formal01']
 argv=['python3','-B',str(wrapper),'--root',str(root),'--out',str(e/'final-report-full02')]
 for directory in inputs:argv+=['--input-root',str(directory)]
 argv+=['--config',str(a.out.resolve()),'--why3-config',str(e/'baseline01/run/why3.conf'),'--',*inner]
else:
 inner=['python3','-B',str(publication/'publish.py'),'seal','--root',str(root),'--evidence',str(e),'--out',str(e/'publication01'),'--scope',str(e/'final-report02/SCOPE.md'),'--delivery',str(a.delivery.resolve())]
 for path in assets:inner+=['--assets',str(path)]
 inputs=assets+[e/'validation01',e/'native-audit01',e/'native-attribution01',e/'final-report02',e/'tests01'];argv=inner
for path in [*here.glob('*.py'),*report.glob('*.py'),*publication.glob('*.py')]:compile(path.read_text(),str(path),'exec')
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
pins={str(path):sha(path) for directory in inputs for path in directory.rglob('*') if path.is_file()}
for name in ['FORMAL_MAP01.json','NATIVE_MAP01.json','PREDECESSOR_ANCHORS.json','ACTIVATION01.json']:
 path=e/name;pins[str(path)]=sha(path)
data={'argv':argv,'inner_argv':inner,'pins':pins,'phase':a.phase,'source_packages':[str(x) for x in assets],'producer':{'path':str(Path(__file__).resolve()),'sha256':sha(Path(__file__))},'scope':'Read-only scope aggregation or one-shot local publication. No analysis/native rerun or acceptance. Preserve initial full-print setup failure and all source/runtime qualifications. Seal launch receipt stays outside evidence root.'}
with a.out.open('x')as f:json.dump(data,f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
print(json.dumps({'map':str(a.out),'sha256':sha(a.out),'assets_roots':len(assets),'pins':len(pins)}))
