"""Read-only retrospective dependency membership audit; never upgrades old captures."""
from pathlib import Path
import argparse,hashlib,json,os,sys
p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();e=a.evidence.resolve();out=a.out.resolve();assert not out.exists()and not out.is_relative_to(e);out.mkdir(parents=True)
h=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
reads={}
def load(p):
 reads[str(p)]=h(p);return json.loads(p.read_text())
family=Path(__file__).resolve().parents[4]/'contracts/packages/ipv4-utilities';dep=family/'arp-flush-cache-v2/dependencies.json';d=load(dep);paths={k:Path(d[k]['path'])for k in ['state_predecessor','queue_predecessor']}
for k,q in paths.items():assert h(q)==d[k]['sha256'];reads[str(q)]=h(q)
rows=[]
for before in sorted(e.glob('*/inputs-before.json')):
 after=before.with_name('inputs-after.json');b=load(before);af=load(after)if after.exists()else None
 rows.append({'before':str(before),'after':str(after)if af is not None else None,'same_manifests':af==b if af is not None else None,'members':{k:{'before':b.get(str(q)),'after':af.get(str(q))if af is not None else None}for k,q in paths.items()}})
maps={}
for name in ['PREPARATION_MAP01.json','PREPARATION_MAP02.json']:
 m=load(e/name);maps[name]={k:m['pins'].get(str(q))for k,q in paths.items()}
copy_members={}
for ver in ['v1','v2']:
 for name in ['state-helper.acsl.in','queue-helper.acsl.in']:
  q=family/('arp-flush-cache-'+ver)/name;reads[str(q)]=h(q);copy_members[str(q)]={'sha256':h(q),'captures':[r['before']for r in rows if json.loads(Path(r['before']).read_text()).get(str(q))==h(q)]}
anchors={}
for name in ['result.json','HANDOFF.md','SEAL.json','assets-manifest.json','raw-manifest.json','POSTSEAL.json']:
 q=e/'publication01'/name;reads[str(q)]=h(q);anchors[name]=h(q)
for name in ['result.json','SEAL.json','POSTSEAL.json']:load(e/'publication01'/name)
assert maps['PREPARATION_MAP01.json']=={k:d[k]['sha256']for k in paths}and maps['PREPARATION_MAP02.json']==maps['PREPARATION_MAP01.json']
assert all(all(x['before']is None and x['after']is None for x in r['members'].values())for r in rows)
result={'schema':'retrospective-provenance-supplement-v1','producer':str(Path(__file__).resolve()),'producer_sha256':h(__file__),'argv':sys.argv,'cwd':os.getcwd(),'sealed_publication_hashes':anchors,'predecessors':d,'current_read_hashes':reads,'manifest_membership':rows,'preparation_map_pins':maps,'copied_helper_capture_membership':copy_members,'qualification':'The two original predecessor template paths were pinned and hash-checked by setup but absent from every enumerated historical before/after manifest. Their copied task helper templates and resulting generated C/ACSL views were captured independently; that does not retrospectively capture the original paths. Existing full-capture descriptions must be read with this two-path preparation provenance limitation. Current hashes match pinned values, not proof of unobserved historical stability. No proof/native rerun, sealed byte change, expanded certificate or acceptance. Earlier same-layout replay limitation remains separate.','reviewed':False,'accepted':False,'certified':False}
assert all(h(q)==v for q,v in reads.items())
with(out/'supplement.json').open('x')as f:json.dump(result,f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
(out/'README.md').write_text('# ARP Flush Cache predecessor capture qualification\n\n'+result['qualification']+'\n\nMachine-readable membership, original map pins, current hashes, and unchanged publication anchors: `supplement.json`.\n')
print(json.dumps({'supplement':str(out/'supplement.json'),'sha256':h(out/'supplement.json'),'captures':len(rows),'uncovered_predecessors':len(paths),'publication_unchanged':True}))
