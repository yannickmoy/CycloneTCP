"""Read-only actual source, merged contracts and fixed argv preflight."""
from pathlib import Path
import argparse,json,hashlib,importlib.util,os
p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);a=p.parse_args();e=a.evidence.resolve();rp=Path(__file__).resolve().parent.parent;cp=rp.parents[2]/'contracts/packages/router-advertisement-lifecycle/ipv6-extension-parsing-continuous-v2';h=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
spec=importlib.util.spec_from_file_location('lane',rp/'original-body-adapter-continuous-v3/lane_importer.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);u=m.upstream()
for stage in ['baseline-qualification1','generation2','setup3','plans2','calibration1']:
 assert json.loads((e/(stage+'-full/freeze.json')).read_text())['unchanged'],stage
 assert json.loads((e/(stage+'-full/status.json')).read_text())['exit']==0,stage
cal=e/'calibration1/parse';assert json.loads((cal/'analysis.status.json').read_text())=={'returncode':0};assert json.loads((cal/'reuse-inputs-before.json').read_text())==json.loads((cal/'reuse-inputs-after.json').read_text())
cmd=json.loads((cal/'analysis.argv.json').read_text())['argv'];assert cmd.count('-eva-msg-key=-initial-state')==1 and '-eva-msg-key' not in cmd
assert u.c_tokens((e/'setup3/parse/effective.c').read_text())==u.c_tokens((cal/'effective.c').read_text())
prepared=e/'generation2/prepared';record=json.loads((prepared/'preparation.json').read_text());source_checks=[]
for rel,row in record['copied_sources'].items():
 src=Path(row['source']);dst=prepared/'project'/rel;assert h(src)==row['sha256'];exact=src.read_bytes()==dst.read_bytes()
 if not exact:assert u.c_tokens(src.read_text())==u.c_tokens(dst.read_text()),rel
 source_checks.append({'path':rel,'original_sha256':h(src),'candidate_sha256':h(dst),'comparison':'exact_bytes' if exact else 'strict_utf8_executable_tokens'})
interfaces=json.loads((cp/'interfaces.json').read_text());contract_pairs=[]
for row in interfaces['interfaces']:
 expected=(cp/row['template']).read_text().split('  contract:\n',1)[1];bodies=[]
 for rel,operation in row['sites'].items():
  text=(prepared/'project'/rel).read_text();hits=[x for x in u.extract(text) if x['function']==row['function']]
  if operation=='remove':
   assert row['function']=='ipv6ParseOptions' and rel=='CycloneTCP/ipv6/ipv6.h' and not hits
   bodies.append({'source':rel,'operation':'remove','qualification':'Incomplete public ancillary type; same C-definition contract imported globally after complete type, not an installed public-header contract.'});continue
  assert operation=='replace' and len(hits)==1,(row['function'],rel,len(hits));assert ' '.join(hits[0]['body'].split())==' '.join(expected.split()),(row['function'],rel)
  bodies.append({'source':rel,'raw_contract_sha256':hashlib.sha256(hits[0]['raw'].encode()).hexdigest(),'body_sha256':hashlib.sha256(hits[0]['body'].encode()).hexdigest()})
 assert len(bodies)==2;contract_pairs.append({'function':row['function'],'template_sha256':h(cp/row['template']),'matched_sites':bodies})
assert len(contract_pairs)==4
assert json.loads((e/'setup1-full/freeze.json').read_text())['unchanged'] and json.loads((e/'setup1-full/status.json').read_text())['exit']==1
assert 'Cannot find field routerAlert' in (e/'setup1/parse/normalize.log').read_text()
assert json.loads((e/'setup2-full/freeze.json').read_text())['unchanged'] and json.loads((e/'setup2-full/status.json').read_text())['exit']==1
assert 'Library-model override needs an explicit imported recipe: swapInt32' in (e/'setup2/wrapper.log').read_text()
old=e/'generation1/prepared/project';changed=[]
for src in old.rglob('*'):
 if src.is_file():
  rel=src.relative_to(old);dst=prepared/'project'/rel
  assert dst.is_file(),str(rel)
  if src.read_bytes()!=dst.read_bytes():changed.append(str(rel))
assert changed==['CycloneTCP/ipv6/ipv6.h'] or sorted(changed)==['CycloneTCP/ipv6/ipv6.h'],changed
for src in (cp.parent/'ipv6-extension-parsing-continuous-v1').glob('*.acsl.in'):assert src.read_bytes()==(cp/src.name).read_bytes(),src.name

for edit in interfaces['annotation_edits']:
 text=(prepared/'project'/edit['path']).read_text();assert text.count(edit['after'])==1
 assert u.c_tokens(edit['before'])==u.c_tokens(edit['after'])
assert len(interfaces['annotation_edits'])==2
bindings=json.loads((e/'setup3/effective-bindings.json').read_text());assert len(bindings)==10
calrows=u.extract((cal/'effective.c').read_text())
for fn,b in bindings.items():
 hits=[x for x in calrows if x['function']==fn];assert len(hits)==1 and hits[0]['definition'];assert hits[0]['body']==b['contract'],fn
for fn in ['ipv6ParseHopByHopOptHeader','ipv6ParseDestOptHeader','icmpv6SendErrorMessage']:assert any(x['function']==fn and x['definition'] for x in calrows),fn
text=(cal/'effective.c').read_text();assert 'returned_chunk_range' in text and 'n_upper' in text and 'options_bound' in text
schedule=json.loads((e/'plans2/schedule.json').read_text());assert {k:len(v) for k,v in schedule['phases'].items()}=={'assessment':11,'final':11,'controls':18,'callers':10,'calibration':1};arrays=[]
for phase,rows in schedule['phases'].items():
 assert len({r['name'] for r in rows})==len(rows)
 for row in rows:
  path=e/'plans2'/row['analysis'];args=json.loads(path.read_text());assert isinstance(args,list) and all(isinstance(x,str) for x in args)
  if '-wp' in args:assert args[args.index('-wp-par')+1]=='1' and args[args.index('-wp-timeout')+1]=='1' and args[args.index('-wp-model')+1]=='Typed'
  if '-eva' in args:assert args.count('-eva-msg-key')==1 and args[args.index('-eva-msg-key')+1]=='-initial-state' and '-eva-msg-key=-initial-state' not in args
  assert '-load' not in args and '-save' not in args;arrays.append({'phase':phase,'name':row['name'],'file':str(path),'sha256':h(path)})
review={'reviewed':False,'accepted':False,'certified':False,'source_checks':source_checks,'contract_pairs':contract_pairs,'effective_bindings':bindings,'schedule':arrays,'setup_tokens_equal_calibration':True,'profile':json.loads((e/'generation2/profile.json').read_text()),'scope':json.loads((cp/'scope.json').read_text()),'qualifications':['Empty or one-chunk descriptors; full-byte initialized active payload is stronger than actual reached-field reads and does not imply Typed field closure.','Fresh At/GetLength C/H replacements independently attempted, with original helper loops and returned range assertion retained. No initialized-result bridge.','All option bytes<128 excludes ICMP-producing actions. Real unknown skip/discard second At remains; active ancillary separation and missing guarded loop frame explicit.','Native138 target calls/view include131 candidate-domain and7 outside-domain observations. Three actual abort-only ICMP boundary controls and4 separate false-post aborts. No universal effective-type or network-call theorem.','Canonical catalog discovered before overrides; original-body imports retain actual source. Publication is lane-private unreviewed, not shared integrated acceptance.']}
(e/'initial-source-review.json').write_text(json.dumps(review,indent=2)+'\n');pins={}
for directory in list(rp.glob('ipv6-extension-parsing-*'))+[cp,rp/'original-body-adapter-continuous-v3',rp/'original-body-reuse-continuous-v6']:
 for f in directory.rglob('*'):
  if f.is_file() and '__pycache__' not in f.parts:pins[str(f)]=h(f)
for name in ['activation-dedup.json','canonical-discovery.json','baseline1-profile-qualification.json','generation2-plan.json','setup3-plan.json','plans2-plan.json','calibration1-plan.json','initial-source-review.json','generation2/profile.json','generation2/prepared/preparation.json','setup3/effective-bindings.json']:
 pins[str(e/name)]=h(e/name)
for f in (e/'plans2').glob('*.json'):pins[str(f)]=h(f)
manifest={'reviewed':False,'accepted':False,'certified':False,'worker_preflight_reviewed':True,'pins':pins,'primaries':['ipv6/ipv6.c:ipv6SkipExtensionHeaders:1','ipv6/ipv6.c:ipv6ParseOptions:1'],'phase_counts':{'assessment':11,'native':62,'final':11,'controls':18,'callers':10},'source_review_sha256':h(e/'initial-source-review.json'),'qualifications':review['qualifications']};(e/'initial-review-map.json').write_text(json.dumps(manifest,indent=2)+'\n');os.sync();print('SOURCE_PAIRS',len(source_checks),'PINS',len(pins),'ARRAYS',len(arrays),'MAP',h(e/'initial-review-map.json'))
