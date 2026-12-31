"""Bounded postprocessing-read membership supplement; preserve all historical bytes."""
from pathlib import Path
import argparse,hashlib,json,sys,os
p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();e=a.evidence.resolve();out=a.out.resolve();assert not out.exists()and not out.is_relative_to(e)
h=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
reads={}
def load(p):reads[str(p)]=h(p);return json.loads(p.read_text())
specs=Path(__file__).resolve().parents[4];runner=specs/'runners/packages/ipv4-utilities';contracts=specs/'contracts/packages/ipv4-utilities'
cases=[('validation-full01','VALIDATION_MAP01.json',e/'FORMAL_MAP01.json'),('validation-full02','VALIDATION_MAP02.json',e/'FORMAL_MAP02.json'),('native-audit-full01','NATIVE_AUDIT_MAP01.json',e/'NATIVE_MAP01.json'),('final-report-full01','FINAL_REPORT_MAP01.json',runner/'arp-flush-cache-native-source-v1/native.c')]
for version in ['v1','v2']:
 for name in ['state-helper.acsl.in','queue-helper.acsl.in']:cases.append(('final-report-full01','FINAL_REPORT_MAP01.json',contracts/('arp-flush-cache-'+version)/name))
all_manifests={str(p):load(p)for p in sorted(e.glob('*/inputs-before.json'))};rows=[]
for cap,mapname,path in cases:
 before=load(e/cap/'inputs-before.json');after=load(e/cap/'inputs-after.json');assert before==after and str(path)not in before and str(path.resolve())not in before
 mapping=load(e/mapname);producer=Path(mapping['inner_argv'][2]);reads[str(producer)]=h(producer);reads[str(path)]=h(path)
 rows.append({'reader_capture':cap,'reader_map':str(e/mapname),'producer':str(producer),'producer_sha256':h(producer),'read_path':str(path),'current_sha256':h(path),'reader_map_pin':mapping['pins'].get(str(path)),'captured_before':False,'captured_after':False,'other_before_manifests_with_same_current_hash':[m for m,x in all_manifests.items()if x.get(str(path),x.get(str(path.resolve())))==h(path)]})
publication={}
for name in ['result.json','HANDOFF.md','SEAL.json','assets-manifest.json','raw-manifest.json','POSTSEAL.json']:
 q=e/'publication01'/name;reads[str(q)]=h(q);publication[name]=h(q)
for path,digest in reads.items():assert h(path)==digest
out.mkdir(parents=True)
result={'producer':str(Path(__file__).resolve()),'producer_sha256':h(__file__),'argv':sys.argv,'cwd':os.getcwd(),'scope':'Eight explicit auxiliary validation/native-audit/final-report reads were outside those readers own before/after manifests. Some are pinned by reader maps and all appear in separately identified earlier substantive/preparation captures. Pin verification and earlier capture do not retrospectively extend the auxiliary capture scope. Primary analyzer/native outcomes are unchanged and remain bound to their own recorded inputs. The prior two-predecessor preparation supplement remains separately applicable. No historical run, source, result, handoff or seal bytes changed; this audit rehashes current bytes only.','cases':rows,'sealed_publication_hashes':publication,'read_hashes':reads,'reviewed':False,'accepted':False,'certified':False}
with(out/'supplement.json').open('x')as f:json.dump(result,f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
(out/'README.md').write_text('# Cache auxiliary capture qualification\n\n'+result['scope']+'\n')
print(json.dumps({'supplement':str(out/'supplement.json'),'sha256':h(out/'supplement.json'),'cases':len(rows),'publication_unchanged':True}))
