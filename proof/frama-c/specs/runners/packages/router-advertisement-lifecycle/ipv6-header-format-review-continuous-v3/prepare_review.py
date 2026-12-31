"""Read-only initial source/binding/argv review; no proof or native execution."""
from pathlib import Path
import argparse,json,hashlib,importlib.util,os
p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);a=p.parse_args();e=a.evidence.resolve();rp=Path(__file__).resolve().parent.parent;cp=rp.parents[2]/'contracts/packages/router-advertisement-lifecycle/ipv6-header-format-continuous-v1';h=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
spec=importlib.util.spec_from_file_location('lane',rp/'original-body-adapter-continuous-v3/lane_importer.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);u=m.upstream()
for stage in ['baseline-qualification1','generation1','setup1','calibration3']:
 assert json.loads((e/(stage+'-full/freeze.json')).read_text())['unchanged'],stage
 assert json.loads((e/(stage+'-full/status.json')).read_text())['exit']==0,stage
assert json.loads((e/'checks1-full/freeze.json').read_text())['unchanged']
assert json.loads((e/'checks1/stages.json').read_text())==[{'name':'plans','exit':0},{'name':'native-syntax','exit':0},{'name':'calibration','exit':1}]
assert not (e/'calibration1/parse/analysis.status.json').exists()
assert not (e/'calibration2/parse/analysis.status.json').exists()
assert json.loads((e/'calibration2-full/freeze.json').read_text())['unchanged']
assert json.loads((e/'plans2-full/freeze.json').read_text())['unchanged']
assert json.loads((e/'plans2/correction.json').read_text())['changed_arrays']==24
cal=e/'calibration3/parse';assert json.loads((cal/'analysis.status.json').read_text())=={'returncode':0}
assert json.loads((cal/'reuse-inputs-before.json').read_text())==json.loads((cal/'reuse-inputs-after.json').read_text())
cmd=json.loads((cal/'analysis.argv.json').read_text())['argv'];assert cmd.count('-eva-msg-key=-initial-state')==1 and '-eva-msg-key' not in cmd
assert u.c_tokens((e/'setup1/parse/effective.c').read_text())==u.c_tokens((cal/'effective.c').read_text())
prepared=e/'generation1/prepared';record=json.loads((prepared/'preparation.json').read_text());source_checks=[]
for rel,row in record['copied_sources'].items():
 src=Path(row['source']);dst=prepared/'project'/rel;assert h(src)==row['sha256']
 exact=src.read_bytes()==dst.read_bytes()
 if not exact:assert u.c_tokens(src.read_text())==u.c_tokens(dst.read_text()),rel
 source_checks.append({'path':rel,'original_sha256':h(src),'candidate_sha256':h(dst),'comparison':'exact_bytes' if exact else 'strict_utf8_executable_tokens'})
interfaces=json.loads((cp/'interfaces.json').read_text());contract_pairs=[]
for row in interfaces['interfaces']:
 expected=(cp/row['template']).read_text().split('  contract:\n',1)[1];bodies=[]
 for rel,operation in row['sites'].items():
  assert operation=='replace';text=(prepared/'project'/rel).read_text();hits=[x for x in u.extract(text) if x['function']==row['function']];assert len(hits)==1,(row['function'],rel,len(hits))
  assert ' '.join(hits[0]['body'].split())==' '.join(expected.split()),(row['function'],rel)
  bodies.append({'source':rel,'raw_contract_sha256':hashlib.sha256(hits[0]['raw'].encode()).hexdigest(),'body_sha256':hashlib.sha256(hits[0]['body'].encode()).hexdigest()})
 assert len(bodies)==2;contract_pairs.append({'function':row['function'],'template_sha256':h(cp/row['template']),'matched_sites':bodies})
bindings=json.loads((e/'setup1/effective-bindings.json').read_text());assert len(bindings)==8
calrows=u.extract((cal/'effective.c').read_text())
for fn,b in bindings.items():
 hits=[x for x in calrows if x['function']==fn];assert len(hits)==1 and hits[0]['definition'];assert hits[0]['body']==b['contract'],fn
assert (e/'plans1/schedule.json').read_bytes()==(e/'plans2/schedule.json').read_bytes()
old_schedule=json.loads((e/'plans2/schedule.json').read_text());old_schedule['phases']['callers'][-1]={'name':'ordinary-ipv6SendPacket','analysis':'callers-ordinary-ipv6SendPacket.json'}
assert old_schedule==json.loads((e/'plans3/schedule.json').read_text())
assert json.loads((e/'plans3-full/freeze.json').read_text())['unchanged']
assert any(x['function']=='ipv6SendPacket' and x['definition'] for x in calrows)
schedule=json.loads((e/'plans3/schedule.json').read_text());assert {k:len(v) for k,v in schedule['phases'].items()}=={'assessment':10,'final':10,'controls':13,'callers':8,'calibration':1};arrays=[]
for phase,rows in schedule['phases'].items():
 assert len({r['name'] for r in rows})==len(rows)
 for row in rows:
  path=e/'plans3'/row['analysis'];args=json.loads(path.read_text());assert isinstance(args,list) and all(isinstance(x,str) for x in args)
  if '-wp' in args:
   assert args[args.index('-wp-par')+1]=='1' and args[args.index('-wp-timeout')+1]=='1' and args[args.index('-wp-model')+1]=='Typed'
  if '-eva' in args:assert args.count('-eva-msg-key')==1 and args[args.index('-eva-msg-key')+1]=='-initial-state' and '-eva-msg-key=-initial-state' not in args
  assert '-load' not in args and '-save' not in args
  arrays.append({'phase':phase,'name':row['name'],'file':str(path),'sha256':h(path)})
review={'reviewed':False,'accepted':False,'certified':False,'source_checks':source_checks,'contract_pairs':contract_pairs,'effective_bindings':bindings,'schedule':arrays,'setup_tokens_equal_calibration':True,'profile':json.loads((e/'generation1/profile.json').read_text()),'history':'Failed checks1 calibration rejected missing before-manifest plan file; calibration2 then rejected equals spelling in adapter input JSON. Neither reached analysis. Plans2 changes only24 input spellings to the required split pair; unchanged adapter emits the intended single equals-form actual argv. Fresh calibration3; no source/contract/model/helper/selection change and no completed analysis/native syntax rerun.','qualifications':['First-chunk At is a fresh restricted helper replacing broader clauses; independent proof required. Original loop/range assertion and all executable bodies retained.','Early target domain admits readonly offset and NULL unused inputs. Active first-chunk storage/separation is narrower than general later-chunk/alias API calls.','Formal active malloc NULL branches remain; NetBuffer1 casts in controls are captured ABI/model observations, not universal effective-type proofs.','Direct actual SendPacket is a separate modular caller diagnostic; earlier unexecuted SendDatagram selection was indirect; no successful network/buffer provider. Native180 targets/view include12 broader;69 direct helper observations include excluded domains.']}
(e/'initial-source-review.json').write_text(json.dumps(review,indent=2)+'\n')
pins={}
for directory in list(rp.glob('ipv6-header-format-*'))+[cp,rp/'original-body-adapter-continuous-v3',rp/'original-body-reuse-continuous-v6']:
 for f in directory.rglob('*'):
  if f.is_file() and '__pycache__' not in f.parts:pins[str(f)]=h(f)
for name in ['activation-dedup.json','baseline1-profile-qualification.json','generation1-plan.json','setup1-plan.json','checks1-plan.json','calibration2-plan.json','plans2-plan.json','plans2/correction.json','calibration3-plan.json','plans3-plan.json','plans3/direct-caller-correction.json','calibration1/parse-wrapper.log','calibration2/parse-wrapper.log','initial-source-review.json','generation1/profile.json','generation1/prepared/preparation.json','setup1/effective-bindings.json']:
 pins[str(e/name)]=h(e/name)
for f in (e/'plans3').glob('*.json'):pins[str(f)]=h(f)
manifest={'reviewed':False,'accepted':False,'certified':False,'worker_preflight_reviewed':True,'pins':pins,'primaries':['ipv6/ipv6.c:ipv6FormatHopByHopOptHeader:1','ipv6/ipv6.c:ipv6FormatFragmentHeader:1'],'phase_counts':{'assessment':10,'native':52,'final':10,'controls':13,'callers':8},'source_review_sha256':h(e/'initial-source-review.json'),'qualifications':review['qualifications']}
(e/'initial-review-map.json').write_text(json.dumps(manifest,indent=2)+'\n');os.sync();print('SOURCE_PAIRS',len(source_checks),'PINS',len(pins),'ARRAYS',len(arrays),'MAP',h(e/'initial-review-map.json'))
