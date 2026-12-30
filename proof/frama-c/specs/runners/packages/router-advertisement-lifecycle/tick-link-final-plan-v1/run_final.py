"""Final frozen-source pass and fixed controls/native; resume only unstarted stages."""
import argparse,pathlib,json,subprocess,hashlib,os
p=argparse.ArgumentParser();p.add_argument('--evidence',type=pathlib.Path,required=True);p.add_argument('--baseline',type=pathlib.Path,required=True);p.add_argument('--prepared',type=pathlib.Path,required=True);p.add_argument('--start',choices=['setup','preflight','final','controls','callers','native'],default='setup');p.add_argument('--stop',choices=['setup','preflight','final','controls','callers','native'],default='native');a=p.parse_args();e=a.evidence.resolve();base=a.baseline.resolve();prepared=a.prepared.resolve();here=pathlib.Path(__file__).resolve().parent;rp=here.parent;specs=rp.parents[2];contract=specs/'contracts/packages/router-advertisement-lifecycle/tick-link-candidate-v4';proof=rp/'tick-link-proof-v2';fixture=rp/'tick-link-fixtures-v2';adapter=rp/'original-body-adapter-v3';globals=rp/'tick-link-global-bindings-v1';native=rp/'tick-link-native-v2';setup=rp/'tick-link-candidate-v6';root=pathlib.Path.cwd()
# Root from specs/runners/packages/router-advertisement-lifecycle: parents[2]=specs.
assert contract.is_dir(),contract
steps=[('setup','setup6',[str(setup/'setup.py'),'--baseline',str(base),'--prepared',str(prepared),'--out',str(e/'setup6')]),('preflight','preflight2',[str(proof/'preflight.py'),'--baseline',str(base),'--setup',str(e/'setup6'),'--prepared',str(prepared),'--out',str(e/'preflight2')])]
for phase in ['final','controls','callers']:steps.append((phase,phase+'1',[str(proof/'phase.py'),'--baseline',str(base),'--prepared',str(prepared),'--phase',phase,'--out',str(e/(phase+'1'))]))
steps.append(('native','native1',[str(native/'native_replay.py'),'--baseline',str(base),'--prepared',str(prepared),'--out',str(e/'native1')]))
names=[s[0] for s in steps];i0=names.index(a.start);i1=names.index(a.stop);assert i0<=i1
for index,(phase,name,child) in enumerate(steps):
 if index<i0 or index>i1:continue
 if index:
  prior=steps[index-1][1];status=json.loads((e/(prior+'-full/status.json')).read_text());freeze=json.loads((e/(prior+'-full/freeze.json')).read_text());assert status['exit']==0 and freeze['unchanged']
 out=e/name;capture=e/(name+'-full');assert not out.exists() and not capture.exists()
 readonly=[adapter,contract,fixture,globals,prepared,here,proof,setup,native,pathlib.Path('/opt/frama-c/lib/frama-c-acsl-importer'),pathlib.Path('/opt/frama-c/lib/frama-c/plugins/acsl-importer')]
 cmd=['python3',str(proof/'full_share_freeze_outputs.py'),'--out',str(capture)]
 for x in readonly:cmd+=['--input-root',str(x)]
 for x in [base/'ipv6__ndp_router_adv_misc.c/config/net_config.h',base/'why3.conf']:cmd+=['--config',str(x)]
 cmd+=['--','python3']+child
 pins={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for x in readonly if x!=prepared for p in x.rglob('*') if p.is_file() and '__pycache__' not in p.parts}
 plan={'argv':cmd,'source_pins':pins,'phase':phase,'one_analyzer':True,'one_prover_job':True,'limits_unchanged':True}
 (e/(name+'-plan.json')).write_text(json.dumps(plan,indent=2)+'\n')
 with (e/(name+'-wrapper.log')).open('x') as stream:rc=subprocess.run(cmd,cwd=root,stdout=stream,stderr=subprocess.STDOUT).returncode
 (e/(name+'-wrapper-status.json')).write_text(json.dumps({'exit':rc})+'\n');os.sync()
 assert rc==0,(phase,rc)
 assert json.loads((capture/'freeze.json').read_text())['unchanged']
 for p,h in pins.items():assert hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()==h,p
 print('CLOSED',phase,name,flush=True)
