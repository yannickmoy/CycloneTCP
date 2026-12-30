import argparse,pathlib,json,subprocess,hashlib,os
p=argparse.ArgumentParser();p.add_argument('--evidence',type=pathlib.Path,required=True);a=p.parse_args();e=a.evidence.resolve();root=pathlib.Path.cwd();here=pathlib.Path(__file__).resolve().parent;rp=here.parent;cp=rp.parents[2]/'contracts';contract=cp/'packages/router-advertisement-lifecycle/slaac-link-generator-v3';driver=rp/'slaac-link-generator-v3';adapter=rp/'original-body-adapter-v5';runtime=rp/'slaac-runtime-v4/full_share_freeze_outputs.py';catalog=e/'candidate2/canonical-snapshot/catalog.json'
assert json.loads((e/'baseline1-full/freeze.json').read_text())['unchanged']
cmd=['python3',str(runtime),'--out',str(e/'generation3-full')]
for d in [here,contract,driver,adapter,e/'candidate2/canonical-snapshot']:cmd+=['--input-root',str(d)]
cmd+=['--config',str(catalog),'--','python3',str(adapter/'lane_importer.py'),'prepare','--root',str(root),'--canonical-catalog',str(catalog),'--interfaces',str(contract/'interfaces.json'),'--out',str(e/'candidate3')]
assert not (e/'generation3-plan.json').exists();(e/'generation3-plan.json').write_text(json.dumps({'argv':cmd,'catalog_sha256':hashlib.sha256(catalog.read_bytes()).hexdigest()},indent=2)+'\n');os.sync()
log=e.parent/(e.name+'-generation3.log');assert not log.exists()
with log.open('x') as out:rc=subprocess.run(cmd,cwd=root,stdout=out,stderr=subprocess.STDOUT).returncode
(e/'generation3-status.json').write_text(json.dumps({'exit':rc,'log':str(log)})+'\n');os.sync();print('generation',rc);raise SystemExit(rc)
