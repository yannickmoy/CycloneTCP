"""Read-only initial source/contract/argv review; no proof acceptance."""
from pathlib import Path
import argparse,hashlib,importlib.util,json,os
p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);a=p.parse_args()
e=a.evidence.resolve();rp=Path(__file__).resolve().parent.parent
cp=rp.parents[2]/'contracts/packages/router-advertisement-lifecycle/ipv6-options-header-continuous-v2'
h=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
adapter=rp/'original-body-adapter-continuous-v4/lane_importer.py'
spec=importlib.util.spec_from_file_location('lane',adapter)
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);u=m.upstream()
for stage in ['frontend1','baseline-qualification1','generation2','setup2','plans1','calibration2']:
 assert json.loads((e/(stage+'-full/freeze.json')).read_text())['unchanged'],stage
 assert json.loads((e/(stage+'-full/status.json')).read_text())['exit']==0,stage
assert json.loads((e/'calibration1-full/freeze.json').read_text())['unchanged']
assert json.loads((e/'calibration1-full/status.json').read_text())['exit']==1
assert 'Outer capture omitted setup input' in (e/'calibration1/parse-wrapper.log').read_text()
assert not (e/'calibration1/parse/analysis.argv.json').exists()
assert json.loads((e/'calibration2/native-v2-status.json').read_text())=={'exit':0}
native1=rp/'ipv6-options-header-native-continuous-v1';native2=rp/'ipv6-options-header-native-continuous-v2'
old_native=(native1/'native.c').read_text()
active_start=old_native.index('static void active(void)');alias_start=old_native.index('static void aliases(void)');helper_start=old_native.index('static void helpers(void)')
active=old_native[active_start:alias_start];alias=old_native[alias_start:helper_start]
assert active.count('calloc(64,1)')==1 and alias.count('bytes[64]')==1
new_native=old_native[:active_start]+active.replace('calloc(64,1)','calloc(128,1)')+alias.replace('bytes[64]','bytes[128]')+old_native[helper_start:]
assert (native2/'native.c').read_text()==new_native and new_native!=old_native
import difflib
for name in ['native.c','native_replay.py']:
 expected=''.join(difflib.unified_diff((native1/name).read_text().splitlines(True),(native2/name).read_text().splitlines(True),fromfile=str(native1/name),tofile=str(native2/name)))
 assert (native2/({'native.c':'native.c.diff','native_replay.py':'native_replay.diff'}[name])).read_text()==expected,name
old_argv=json.loads((e/'setup2/native-argv.json').read_text());new_argv=json.loads((e/'calibration2/native-v2-argv.json').read_text())
assert old_argv[:-1]==new_argv[:-1] and old_argv[-1]==str(native1/'native.c') and new_argv[-1]==str(native2/'native.c')

assert json.loads((e/'review1-full/freeze.json').read_text())['unchanged']
assert json.loads((e/'review1-full/status.json').read_text())['exit']==1
assert "assert (native2/'native.c').read_text()==new_native" in (e/'review1-full/command.log').read_text()
assert json.loads((e/'review2-full/freeze.json').read_text())['unchanged']
assert json.loads((e/'review2-full/status.json').read_text())['exit']==1
assert 'native_replay.py.diff' in (e/'review2-full/command.log').read_text()
assert json.loads((e/'review3-full/freeze.json').read_text())['unchanged']
assert json.loads((e/'review3-full/status.json').read_text())['exit']==1
assert 'UnicodeDecodeError' in (e/'review3-full/command.log').read_text()
prepared=e/'generation2/prepared';record=json.loads((prepared/'preparation.json').read_text())
root=Path(record['original_root']);snapshot=json.loads((root.parent/'SOURCE_SNAPSHOT.json').read_text())
raw_root=Path(snapshot['raw_snapshot']).parent
raw_manifest=json.loads(Path(snapshot['raw_snapshot']).read_text())
for rel,row in raw_manifest['files'].items():assert h(raw_root/rel)==row['sha256'],rel
for rel,row in snapshot['files'].items():assert h(root.parent/rel)==row['sha256'],rel
front=json.loads((e/'frontend1/result.json').read_text())
assert front['sources_count']==975 and front['raw_source_after_unchanged']
assert len(json.loads((e/'frontend1-catalog/catalog.json').read_text())['entries'])==975
checks=[]
for rel,row in record['copied_sources'].items():
 src=Path(row['source']);dst=prepared/'project'/rel
 assert h(src)==row['sha256'];exact=src.read_bytes()==dst.read_bytes()
 if not exact:assert u.c_tokens(src.read_text())==u.c_tokens(dst.read_text()),rel
 raw=raw_root/rel
 assert raw.is_file() and (raw.read_bytes()==src.read_bytes() or u.c_tokens(raw.read_text())==u.c_tokens(src.read_text())),rel
 checks.append({'path':rel,'raw_production_sha256':h(raw),'frontend_sha256':h(src),
  'candidate_sha256':h(dst),'candidate_comparison':'exact_bytes' if exact else 'strict_executable_tokens',
  'raw_to_frontend_tokens_equal':True})
interfaces=json.loads((cp/'interfaces.json').read_text());assert interfaces['annotation_edits']==[]
assert json.loads((e/'setup1-full/freeze.json').read_text())['unchanged']
assert json.loads((e/'setup1-full/status.json').read_text())['exit']==1
assert 'assert len(definitions) == 1' in (e/'setup1/wrapper.log').read_text()
old_cp=cp.parent/'ipv6-options-header-continuous-v1'
for old in old_cp.glob('*.acsl.in'):assert old.read_bytes()==(cp/old.name).read_bytes(),old.name
old_interfaces=json.loads((old_cp/'interfaces.json').read_text())
assert interfaces['interfaces'][:3]==old_interfaces['interfaces']
assert [x['function'] for x in interfaces['interfaces'][3:]]==['osSuspendAllTasks','osResumeAllTasks']
assert json.loads((e/'generation1/profile.json').read_text())==json.loads((e/'generation2/profile.json').read_text())
old_project=e/'generation1/prepared/project';changed=[]
for old in old_project.rglob('*'):
 if old.is_file():
  rel=old.relative_to(old_project);new=prepared/'project'/rel;assert new.is_file()
  if old.read_bytes()!=new.read_bytes():changed.append(str(rel))
assert sorted(changed)==['Common/os_port_none.c','Common/os_port_none.h'],changed
for name in ['entry.c','profile.c']:
 assert (rp/'ipv6-options-header-preparation-continuous-v3'/name).read_bytes()==(rp/'ipv6-options-header-preparation-continuous-v4'/name).read_bytes()
pairs=[];expected_files={}
for row in interfaces['interfaces']:
 expected=(cp/row['template']).read_text().split('  contract:\n',1)[1]
 contract='/*@\n'+expected.rstrip()+'\n*/';sites=[]
 for rel,operation in row['sites'].items():
  assert operation=='replace'
  if rel not in expected_files:expected_files[rel]=(root.parent/rel).read_text()
  expected_files[rel]=m.replace_contract(u,expected_files[rel],row['function'],contract)
  text=(prepared/'project'/rel).read_text();hits=[x for x in u.extract(text) if x['function']==row['function']]
  assert len(hits)==1 and ' '.join(hits[0]['body'].split())==' '.join(expected.split()),(row['function'],rel)
  sites.append({'source':rel,'raw_contract_sha256':hashlib.sha256(hits[0]['raw'].encode()).hexdigest()})
 assert len(sites)==2
 pairs.append({'function':row['function'],'template_sha256':h(cp/row['template']),'sites':sites})
assert len(pairs)==5 and len(expected_files)==6
for rel,text in expected_files.items():assert (prepared/'project'/rel).read_text()==text,rel
assert {x['path'] for x in checks if x['candidate_comparison']!='exact_bytes'}==set(expected_files)
bindings=json.loads((e/'setup2/effective-bindings.json').read_text());assert len(bindings)==10
cal=e/'calibration2/parse'
assert json.loads((cal/'analysis.status.json').read_text())=={'returncode':0}
assert json.loads((cal/'reuse-inputs-before.json').read_text())==json.loads((cal/'reuse-inputs-after.json').read_text())
actual=json.loads((cal/'analysis.argv.json').read_text())['argv']
assert actual.count('-eva-msg-key=-initial-state')==1 and '-eva-msg-key' not in actual
assert u.c_tokens((e/'setup2/parse/effective.c').read_text())==u.c_tokens((cal/'effective.c').read_text())
text=(e/'setup2/parse/effective.c').read_text();rows=u.extract(text)
for fn,b in bindings.items():
 hits=[x for x in rows if x['function']==fn];assert len(hits)==1 and hits[0]['definition']
 assert hits[0]['body']==b['contract'] and hashlib.sha256(hits[0]['raw'].encode()).hexdigest()==b['raw_sha256'],fn
for fn in ['ipv6ProcessPacket','ipv6ParseOptions','icmpv6SendErrorMessage']:
 assert any(x['function']==fn and x['definition'] for x in rows),fn
assert 'returned_chunk_range' in text and 'netBufferContainsRange' in text
schedule=json.loads((e/'plans1/schedule.json').read_text());counts={k:len(v) for k,v in schedule['phases'].items()}
assert counts=={'assessment':10,'final':10,'controls':12,'callers':9,'calibration':1},counts
arrays=[]
for phase,stages in schedule['phases'].items():
 assert len({x['name'] for x in stages})==len(stages)
 for row in stages:
  path=e/'plans1'/row['analysis'];args=json.loads(path.read_text());assert isinstance(args,list) and all(isinstance(x,str) for x in args)
  if '-wp' in args:
   for option,value in [('-wp-par','1'),('-wp-timeout','1'),('-wp-model','Typed')]:assert args[args.index(option)+1]==value
  if '-eva' in args:assert args.count('-eva-msg-key')==1 and args[args.index('-eva-msg-key')+1]=='-initial-state'
  assert '-load' not in args and '-save' not in args
  arrays.append({'phase':phase,'name':row['name'],'file':str(path),'sha256':h(path)})
review={'reviewed':False,'accepted':False,'certified':False,'source_checks':checks,'contract_pairs':pairs,
 'effective_bindings':bindings,'schedule':arrays,'profile':json.loads((e/'generation2/profile.json').read_text()),
 'scope':json.loads((cp/'scope.json').read_text()),'raw_schema2_snapshot':str(raw_root/'SOURCE_SNAPSHOT.json'),
 'raw_schema2_snapshot_sha256':h(raw_root/'SOURCE_SNAPSHOT.json'),'frontend_binding_sha256':h(e/'frontend1/result.json'),
 'setup_correction':{'failed_setup1':'Original-definition guard rejected missing actual noRTOS C contracts before any substantive analysis; stable capture preserved.','new_helpers':['osSuspendAllTasks','osResumeAllTasks'],'changed_project_files':changed,'primary_At_templates_unchanged':True,'independent_helpers_required':True},
 'native_fixture_qualification':'Original64 backing fixture preserved unexecuted; nativev2 active/alias backing128 with logical64 is narrower finite GCC/ABI evidence, not64-byte safety. Source-level pointer-arithmetic fix candidate remains unapplied.',
 'calibration_recovery':'calibration1 omitted adapter and was rejected before analysis; calibration2 adds exact five omitted setup files. Initial redundant per-file launch was rejected by OS E2BIG before any child or capture.',
 'qualification':'Only exact function-contract replacements in disposable frontend; original bodies/body annotations unchanged. Raw schema2 production-to-frontend sidecars/tokens checked. No prior helper closure, no logger/back-end success or initialization bridge.'}
(e/'initial-source-review.json').write_text(json.dumps(review,indent=2)+'\n')
discovery={'canonical_snapshot':record['canonical_snapshot'],'canonical_differences':record['canonical_differences'],
 'canonical_identical_sources':record['canonical_identical_sources'],'raw_schema2_catalog':snapshot['canonical_catalog'],
 'raw_schema2_catalog_sha256':snapshot['canonical_catalog_sha256'],'compatibility_catalog':snapshot['compatibility_catalog'],
 'compatibility_catalog_sha256':snapshot['compatibility_catalog_sha256'],'candidate_is_not_integrated_reuse':True}
(e/'canonical-discovery.json').write_text(json.dumps(discovery,indent=2)+'\n')
pins={}
for directory in list(rp.glob('ipv6-options-header-*'))+[cp,rp/'original-body-adapter-continuous-v4',rp/'original-body-reuse-continuous-v6',rp/'sidecar-frontend-continuous-v1']:
 for f in directory.rglob('*'):
  if f.is_file() and '__pycache__' not in f.parts:pins[str(f)]=h(f)
for name in ['activation-dedup.json','canonical-discovery.json','baseline1-profile-qualification.json','frontend1-plan.json','frontend1/result.json','generation2-plan.json','setup2-plan.json','plans1-plan.json','calibration1-plan.json','calibration2-plan.json','calibration2-launch-plan.json','calibration2/native-v2-argv.json','calibration2/native-v2-status.json','initial-source-review.json','generation2/profile.json','generation2/prepared/preparation.json','setup2/effective-bindings.json']:
 pins[str(e/name)]=h(e/name)
for f in (e/'plans1').glob('*.json'):pins[str(f)]=h(f)
manifest={'reviewed':False,'accepted':False,'certified':False,'worker_preflight_reviewed':True,'pins':pins,
 'primaries':['ipv6/ipv6.c:ipv6ParseHopByHopOptHeader:1','ipv6/ipv6.c:ipv6ParseDestOptHeader:1'],
 'phase_counts':dict(counts,native=68),'source_review_sha256':h(e/'initial-source-review.json')}
(e/'initial-review-map.json').write_text(json.dumps(manifest,indent=2)+'\n');os.sync()
print('SOURCE_PAIRS',len(checks),'PINS',len(pins),'ARRAYS',len(arrays),'MAP',h(e/'initial-review-map.json'))
