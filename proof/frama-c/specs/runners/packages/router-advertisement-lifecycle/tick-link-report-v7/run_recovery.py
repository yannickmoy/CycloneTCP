"""Resume only the failed read-only audit in fresh paths, then local seal."""
import argparse,pathlib,json,subprocess,hashlib,os
p=argparse.ArgumentParser();p.add_argument('--evidence',type=pathlib.Path,required=True);a=p.parse_args();e=a.evidence.resolve();here=pathlib.Path(__file__).resolve().parent;rp=here.parent;cp=rp.parents[2]/'contracts/packages/router-advertisement-lifecycle';base=e/'baseline1/run';wrapper=rp/'tick-link-provenance-v2/full_share_freeze_outputs.py'
for name,expected in [('qualification1',0),('publication1',0),('tests1',0),('reader1',0),('audit1',1),('audit2',1)]:
 assert json.loads((e/(name+'-full/freeze.json')).read_text())['unchanged'];assert json.loads((e/(name+'-full/status.json')).read_text())['exit']==expected
roots=[here,rp/'tick-link-report-v5',wrapper.parent,rp/'original-body-adapter-v3',rp/'tick-link-native-v2',e/'candidate3',cp/'tick-link-candidate-v3',rp/'tick-link-fixtures-v2'];cmd=['python3',str(wrapper),'--out',str(e/'audit3-full')]
for x in roots:cmd+=['--input-root',str(x)]
for x in [base/'ipv6__ndp_router_adv_misc.c/config/net_config.h',base/'why3.conf',e/'qualification1/qualification.json',e/'reader1/result.json']:cmd+=['--config',str(x)]
cmd+=['--','python3',str(here/'capture_post.py'),'--evidence',str(e),'--out',str(e/'audit3-raw'),'--','python3',str(here/'audit.py'),'--evidence',str(e),'--out',str(e/'audit3')]
seal=['python3',str(here/'finalize.py'),'--evidence',str(e),'--reader',str(e/'reader1/result.json'),'--audit',str(e/'audit3/audit.json')]
assert not (e/'audit3-full').exists() and not (e/'audit3-plan.json').exists();(e/'audit3-plan.json').write_text(json.dumps({'argv':cmd,'seal_argv':seal,'reason':'Read-only advertised-directory metadata assumption correction; all prior runs and inputs preserved','no_analysis_native_test_reader_rerun':True,'pins':{str(f):hashlib.sha256(f.read_bytes()).hexdigest() for r in roots if r!=e/'candidate3' for f in r.rglob('*') if f.is_file() and '__pycache__' not in f.parts}},indent=2)+'\n');os.sync()
with (e/'audit3-wrapper.log').open('x') as stream:rc=subprocess.run(cmd,stdout=stream,stderr=subprocess.STDOUT).returncode
(e/'audit3-wrapper-status.json').write_text(json.dumps({'exit':rc})+'\n');os.sync();assert rc==0;assert json.loads((e/'audit3-full/freeze.json').read_text())['unchanged']
with (e/'seal-wrapper.log').open('x') as stream:rc=subprocess.run(seal,stdout=stream,stderr=subprocess.STDOUT).returncode
(e/'seal-wrapper-status.json').write_text(json.dumps({'exit':rc})+'\n');os.sync();assert rc==0
manifest=json.loads((e/'completion-manifest.json').read_text());assert manifest['count']==len(manifest['files'])
for f,h in manifest['files'].items():assert hashlib.sha256(pathlib.Path(f).read_bytes()).hexdigest()==h,f
receipt={'exit':0,'count':manifest['count'],'manifest_sha256':hashlib.sha256((e/'completion-manifest.json').read_bytes()).hexdigest()};(e/'seal-verification.json').write_text(json.dumps(receipt,indent=2)+'\n');os.sync();print(json.dumps(receipt))
