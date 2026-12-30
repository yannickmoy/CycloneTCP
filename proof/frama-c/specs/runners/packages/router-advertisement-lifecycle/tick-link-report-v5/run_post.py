"""Sequential source publication, frozen tests/readers/audit, one local seal."""
import argparse,pathlib,json,subprocess,hashlib,os
p=argparse.ArgumentParser();p.add_argument('--evidence',type=pathlib.Path,required=True);a=p.parse_args();e=a.evidence.resolve();here=pathlib.Path(__file__).resolve().parent;rp=here.parent;cp=rp.parents[2]/'contracts/packages/router-advertisement-lifecycle';prepared=e/'candidate3';base=e/'baseline1/run';publication=cp/'publications/tick-link-20261230.json';wrapper=rp/'tick-link-provenance-v2/full_share_freeze_outputs.py';assert json.loads((e/'final3-full/status.json').read_text())['exit']==0;assert json.loads((e/'final3-full/freeze.json').read_text())['unchanged'] is False;assert json.loads((e/'final3-wrapper-status.json').read_text())['exit']==1
roots=[here,wrapper.parent,rp/'original-body-adapter-v3',rp/'tick-link-native-v2',prepared,cp/'tick-link-candidate-v3',rp/'tick-link-fixtures-v2'];configs=[base/'ipv6__ndp_router_adv_misc.c/config/net_config.h',base/'why3.conf']
steps=[('qualification1',['python3',str(here/'qualify_sdk_change.py'),'--evidence',str(e),'--out',str(e/'qualification1')]),('publication1',['python3',str(here/'publish_candidates.py'),'--prepared',str(prepared),'--out',str(publication)]),('tests1',['python3',str(here/'run_tests.py'),'--out',str(e/'tests1')]),('reader1',['python3',str(here/'capture_post.py'),'--evidence',str(e),'--out',str(e/'reader1-raw'),'--','python3',str(here/'read_reports.py'),'--evidence',str(e),'--out',str(e/'reader1')]),('audit1',['python3',str(here/'capture_post.py'),'--evidence',str(e),'--out',str(e/'audit1-raw'),'--','python3',str(here/'audit.py'),'--evidence',str(e),'--out',str(e/'audit1')])]
plans=[]
for name,child in steps:
 cmd=['python3',str(wrapper),'--out',str(e/(name+'-full'))]
 for r in roots:cmd+=['--input-root',str(r)]
 for c in configs:cmd+=['--config',str(c)]
 if name!='qualification1':cmd+=['--config',str(e/'qualification1/qualification.json')]
 cmd+=['--']+child;plans.append({'name':name,'argv':cmd})
seal=['python3',str(here/'finalize.py'),'--evidence',str(e),'--reader',str(e/'reader1/result.json'),'--audit',str(e/'audit1/audit.json')]
plan={'steps':plans,'seal_argv':seal,'source_pins':{str(f):hashlib.sha256(f.read_bytes()).hexdigest() for r in roots if r!=prepared for f in r.rglob('*') if f.is_file() and '__pycache__' not in f.parts},'no_proof_or_native_rerun':True}
assert not (e/'postprocessing-plan.json').exists();(e/'postprocessing-plan.json').write_text(json.dumps(plan,indent=2)+'\n');os.sync()
for row in plans:
 assert not (e/(row['name']+'-full')).exists()
 with (e/(row['name']+'-wrapper.log')).open('x') as stream:rc=subprocess.run(row['argv'],stdout=stream,stderr=subprocess.STDOUT).returncode
 (e/(row['name']+'-wrapper-status.json')).write_text(json.dumps({'exit':rc})+'\n');os.sync();assert rc==0,row['name'];assert json.loads((e/(row['name']+'-full/freeze.json')).read_text())['unchanged']
 for f,h in plan['source_pins'].items():assert hashlib.sha256(pathlib.Path(f).read_bytes()).hexdigest()==h,f
 print('CLOSED',row['name'],flush=True)
with (e/'seal-wrapper.log').open('x') as stream:rc=subprocess.run(seal,stdout=stream,stderr=subprocess.STDOUT).returncode
(e/'seal-wrapper-status.json').write_text(json.dumps({'exit':rc})+'\n');os.sync();assert rc==0
manifest=json.loads((e/'completion-manifest.json').read_text());assert manifest['count']==len(manifest['files'])
for f,h in manifest['files'].items():assert hashlib.sha256(pathlib.Path(f).read_bytes()).hexdigest()==h,f
receipt={'exit':0,'count':manifest['count'],'manifest_sha256':hashlib.sha256((e/'completion-manifest.json').read_bytes()).hexdigest()};(e/'seal-verification.json').write_text(json.dumps(receipt,indent=2)+'\n');os.sync();print(json.dumps(receipt))
