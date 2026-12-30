"""One original-body phase under complete source/runtime capture, no retries."""
import argparse,pathlib,json,subprocess,hashlib,os
p=argparse.ArgumentParser();p.add_argument('--evidence',type=pathlib.Path,required=True);p.add_argument('--prepared',type=pathlib.Path,required=True);p.add_argument('--contract',type=pathlib.Path,required=True);p.add_argument('--driver',type=pathlib.Path,required=True);p.add_argument('--phase',required=True);p.add_argument('--name',required=True);a=p.parse_args();e=a.evidence.resolve();prepared=a.prepared.resolve();driver=a.driver.resolve();here=pathlib.Path(__file__).resolve().parent;rp=here.parent;base=e/'baseline1/run';root=pathlib.Path.cwd()
assert a.phase in ['setup','assess','refine','final','controls','callers']
assert json.loads((e/'baseline1-full/freeze.json').read_text())['unchanged']
readonly=[prepared,a.contract.resolve(),driver.parent,rp/'original-body-adapter-v5',here]
cmd=['python3',str(rp/'slaac-runtime-v4/full_share_freeze_outputs.py'),'--out',str(e/(a.name+'-full'))]
for x in readonly:cmd+=['--input-root',str(x)]
for x in [base/'ipv6__slaac_misc.c/config/net_config.h',base/'why3.conf']:cmd+=['--config',str(x)]
cmd+=['--','python3',str(driver),'--baseline',str(base),'--prepared',str(prepared),'--phase',a.phase,'--out',str(e/a.name)]
pins={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for x in readonly for p in x.rglob('*') if p.is_file() and '__pycache__' not in p.parts}
plan=e/(a.name+'-plan.json');assert not plan.exists() and not (e/a.name).exists() and not (e/(a.name+'-full')).exists();plan.write_text(json.dumps({'argv':cmd,'source_pins':pins,'phase':a.phase},indent=2)+'\n');os.sync()
with (e/(a.name+'-wrapper.log')).open('x') as stream:rc=subprocess.run(cmd,cwd=root,stdout=stream,stderr=subprocess.STDOUT).returncode
(e/(a.name+'-wrapper-status.json')).write_text(json.dumps({'exit':rc})+'\n');os.sync()
assert json.loads((e/(a.name+'-full/freeze.json')).read_text())['unchanged']
for p,h in pins.items():assert hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()==h,p
print('CLOSED',a.name,rc,flush=True);raise SystemExit(rc)
