"""Fixed remaining phases. Stop on failure; no retry or proof-result substitution."""
import argparse,pathlib,json,hashlib,subprocess,os
p=argparse.ArgumentParser();p.add_argument('--evidence',type=pathlib.Path,required=True);a=p.parse_args();e=a.evidence.resolve();here=pathlib.Path(__file__).resolve().parent;rp=here.parent;cp=rp.parents[2]/'contracts/packages/router-advertisement-lifecycle';prepared=e/'candidate3';report=rp/'slaac-link-generator-report-v2';runtime=rp/'slaac-runtime-v4/full_share_freeze_outputs.py';root=pathlib.Path.cwd();base=e/'baseline1/run';sha=lambda p:hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
assert json.loads((e/'assess1-full/freeze.json').read_text())['unchanged'] and json.loads((e/'assess1-wrapper-status.json').read_text())['exit']==0
source_roots=[here,report,rp/'slaac-link-generator-plan-v3',rp/'slaac-link-generator-native-v1',rp/'slaac-link-generator-preflight-v3',rp/'slaac-link-generator-v3',rp/'slaac-link-generator-ordinary-v1',rp/'slaac-runtime-v4',rp/'original-body-adapter-v5',cp/'slaac-link-generator-v3']
pins={str(p):sha(p) for d in source_roots for p in d.rglob('*') if p.is_file() and '__pycache__' not in p.parts};plan=e/'tail1-plan.json';assert not plan.exists();plan.write_text(json.dumps({'source_pins':pins,'sequence':['setup3','preflight3','refine1','final1','controls1','callers1','ordinary1','native1','tests1','reader1','audit1','publication','finalize'],'no_retries':True},indent=2)+'\n');os.sync()
def checkpins():
 for p,h in pins.items():assert sha(p)==h,p
def invoke(name,cmd):
 checkpins();(e/(name+'-delivery-argv.json')).write_text(json.dumps(cmd,indent=2)+'\n')
 with (e/(name+'-delivery.log')).open('x') as out:rc=subprocess.run(cmd,cwd=root,stdout=out,stderr=subprocess.STDOUT).returncode
 (e/(name+'-delivery-status.json')).write_text(json.dumps({'exit':rc})+'\n');os.sync();checkpins();assert rc==0,(name,rc);print('CLOSED',name,flush=True)
invoke('setup3',['python3',str(rp/'slaac-link-generator-plan-v3/run_stage.py'),'--evidence',str(e),'--prepared',str(prepared),'--contract',str(cp/'slaac-link-generator-v3'),'--driver',str(rp/'slaac-link-generator-v3/phase.py'),'--phase','setup','--name','setup3'])
invoke('preflight3',['python3',str(rp/'slaac-link-generator-plan-v3/run_aux.py'),'--evidence',str(e),'--kind','preflight','--name','preflight3'])
for phase in ['refine','final','controls','callers']:
 invoke(phase+'1',['python3',str(rp/'slaac-link-generator-plan-v3/run_stage.py'),'--evidence',str(e),'--prepared',str(prepared),'--contract',str(cp/'slaac-link-generator-v3'),'--driver',str(rp/'slaac-link-generator-v3/phase.py'),'--phase',phase,'--name',phase+'1'])
invoke('ordinary1',['python3',str(rp/'slaac-link-generator-ordinary-v1/run_stage.py'),'--evidence',str(e),'--prepared',str(prepared),'--contract',str(cp/'slaac-link-generator-v3'),'--driver',str(rp/'slaac-link-generator-ordinary-v1/phase.py'),'--phase','ordinary','--name','ordinary1'])
invoke('native1',['python3',str(rp/'slaac-link-generator-plan-v3/run_aux.py'),'--evidence',str(e),'--kind','native','--name','native1'])
for name,child in [('tests1',['python3',str(report/'run_tests.py'),'--out',str(e/'tests1')]),('reader1',['python3',str(report/'capture_post.py'),'--evidence',str(e),'--out',str(e/'reader1-raw'),'--','python3',str(report/'read_reports.py'),'--evidence',str(e),'--out',str(e/'reader1')]),('audit1',['python3',str(report/'capture_post.py'),'--evidence',str(e),'--out',str(e/'audit1-raw'),'--','python3',str(report/'audit.py'),'--evidence',str(e),'--out',str(e/'audit1')])]:
 assert not (e/(name+'-full')).exists();cmd=['python3',str(runtime),'--out',str(e/(name+'-full'))]
 for d in source_roots+[prepared]:cmd+=['--input-root',str(d)]
 for f in [base/'ipv6__slaac_misc.c/config/net_config.h',base/'why3.conf']:cmd+=['--config',str(f)]
 cmd+=['--']+child;invoke(name,cmd)
 assert json.loads((e/(name+'-full/freeze.json')).read_text())['unchanged']
 if name!='tests1':assert json.loads((e/(name+'-raw/freeze.json')).read_text())['unchanged']
invoke('publication',['python3',str(report/'publish_candidates.py'),'--prepared',str(prepared),'--out',str(cp/'publications/slaac-link-generator-20261230.json')])
checkpins();(e/'tail1-closed-source-pins.json').write_text(json.dumps({'unchanged':True,'source_pins':pins},indent=2)+'\n');os.sync()
# Finalizer writes manifest last. Do not write delivery logs into the sealed tree afterward.
cmd=['python3',str(report/'finalize.py'),'--evidence',str(e)];(e/'finalize-plan.json').write_text(json.dumps({'argv':cmd,'source_pins':pins},indent=2)+'\n');os.sync();outside=e.parent/(e.name+'-finalize.log');assert not outside.exists()
with outside.open('x') as out:rc=subprocess.run(cmd,cwd=root,stdout=out,stderr=subprocess.STDOUT).returncode
assert rc==0,('finalize',rc,str(outside));checkpins();manifest=json.loads((e/'completion-manifest.json').read_text())
for f,h in manifest['files'].items():assert sha(f)==h,f
os.sync();print('SEALED',len(manifest['files']),sha(e/'completion-manifest.json'),flush=True)
