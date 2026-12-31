"""Pin read-only reporting, contemporaneous tests and one-shot local publication."""
from pathlib import Path
import argparse,json,hashlib,os
p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);p.add_argument('--phase',choices=['anchors','tests','report','seal'],required=True);p.add_argument('--out',type=Path,required=True);p.add_argument('--delivery',type=Path,required=True);a=p.parse_args();e=a.evidence.resolve();here=Path(__file__).resolve().parent;P=here.parent;root=e/'snapshot01/project/CycloneTCP';wrapper=P.parent/'ntp-utilities/runtime-v5/capture.py';report=P/'arp-create-entry-report-v2'
assets=sorted(x for x in P.glob('arp-create-entry-*')if x.is_dir());assets += [P.parent/'ntp-utilities'/x for x in ['runtime-v5','snapshot-v3','structural-dump-consumption-v1']];assets += [P.parent/'dns-sd-lifecycle/start-stop-audit-v1',P/'snapshot-v1'];assets += sorted((here.parents[3]/'contracts/packages/ipv4-utilities').glob('arp-create-entry-v*'));assets += [here.parents[3]/'contracts/packages/ipv4-utilities/arp-flush-cache-v2'];assert all(x.is_dir()for x in assets)
if a.phase=='anchors':
 prior=Path(json.loads((e/'ACTIVATION01.json').read_text())['predecessor']['publication']);inner=['python3','-B',str(here/'anchors.py'),'--evidence',str(e),'--out',str(e/'PREDECESSOR_ANCHORS.json')];inputs=[here,wrapper.parent,prior];extra=[e/'ACTIVATION01.json',prior.parent/'PREDECESSOR_ANCHORS.json'];extra += [Path(x)for x in json.loads((prior.parent/'PREDECESSOR_ANCHORS.json').read_text())['files']];full=e/'anchors-full01'
elif a.phase=='tests':
 inner=['python3','-B',str(here/'publish.py'),'tests','--root',str(root),'--evidence',str(e),'--out',str(e/'tests01')];inputs=[here,wrapper.parent];extra=[e/'ACTIVATION01.json'];full=e/'tests-full01'
elif a.phase=='report':
 inner=['python3','-B',str(report/'report.py'),'--evidence',str(e),'--out',str(e/'final-report01')];inputs=[here,report,wrapper.parent,e/'validation01',e/'native-audit01',e/'native01',e/'prepared01',e/'consumption01',e/'formal-full01',e/'formal01',e/'formal-readiness02',e/'selection-audit01',P/'arp-create-entry-native-source-v1'];extra=[e/'FORMAL_MAP01.json'];full=e/'final-report-full01'
else:
 inner=['python3','-B',str(here/'publish.py'),'seal','--root',str(root),'--evidence',str(e),'--out',str(e/'publication01'),'--scope',str(e/'final-report01/SCOPE.md'),'--delivery',str(a.delivery.resolve())]
 for x in assets:inner+=['--assets',str(x)]
 inputs=assets+[e/'validation01',e/'native-audit01',e/'final-report01',e/'tests01'];extra=[e/'PREDECESSOR_ANCHORS.json',e/'FORMAL_MAP01.json',e/'NATIVE_MAP01.json',e/'ACTIVATION01.json'];full=None
if full:
 argv=['python3','-B',str(wrapper),'--root',str(root),'--out',str(full)]
 for x in inputs:argv+=['--input-root',str(x)]
 for x in extra:argv+=['--config',str(x)]
 argv+=['--config',str(a.out.resolve()),'--why3-config',str(e/'baseline01/run/why3.conf'),'--',*inner]
else:argv=inner
h=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest();pins={str(p):h(p)for d in inputs for p in d.rglob('*')if p.is_file()}
for x in extra:pins[str(x)]=h(x)
for x in [*here.glob('*.py'),*report.glob('*.py')]:compile(x.read_text(),str(x),'exec')
with a.out.open('x')as f:json.dump({'argv':argv,'inner_argv':inner,'pins':pins,'phase':a.phase,'source_packages':[str(x)for x in assets],'scope':'Read-only exact scope aggregation or first contemporaneously captured tests or one-shot local seal; no proof/native retry or acceptance. Historical failures and source-bound native/formal revisions remain separate. Seal receipt must be outside task evidence root.'},f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
print(json.dumps({'map':str(a.out),'sha256':h(a.out),'source_roots':len(assets),'pins':len(pins)}))
