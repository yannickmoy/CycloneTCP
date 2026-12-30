import argparse,pathlib,json,subprocess,hashlib,os
p=argparse.ArgumentParser();p.add_argument('--evidence',type=pathlib.Path,required=True);p.add_argument('--kind',choices=['preflight','native'],required=True);p.add_argument('--name',required=True);a=p.parse_args();e=a.evidence.resolve();here=pathlib.Path(__file__).resolve().parent;rp=here.parent;base=e/'baseline1/run';prepared=e/'candidate1'
roots=[here,rp/'original-body-adapter-v5',rp/'slaac-link-generator-native-v1',rp/'slaac-link-generator-preflight-v1',rp/'slaac-link-generator-v1',prepared]
if a.kind=='preflight':roots.append(e/'setup1');child=['python3',str(rp/'slaac-link-generator-preflight-v1/preflight.py'),'--baseline',str(base),'--setup',str(e/'setup1'),'--prepared',str(prepared),'--out',str(e/a.name)]
else:child=['python3',str(rp/'slaac-link-generator-native-v1/native_replay.py'),'--baseline',str(base),'--prepared',str(prepared),'--out',str(e/a.name),'--capture',str(e/(a.name+'-full'))]
configs=[base/'ipv6__slaac_misc.c/config/net_config.h',base/'why3.conf'];assert all(x.is_file() for x in configs);assert all(x.is_dir() for x in roots)
assert not (e/a.name).exists() and not (e/(a.name+'-full')).exists()
cmd=['python3',str(rp/'slaac-runtime-v4/full_share_freeze_outputs.py'),'--out',str(e/(a.name+'-full'))]
for x in roots:cmd+=['--input-root',str(x)]
for x in configs:cmd+=['--config',str(x)]
cmd+=['--']+child
pins={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for r in roots for p in r.rglob('*') if p.is_file() and '__pycache__' not in p.parts}
plan=e/(a.name+'-plan.json');assert not plan.exists();plan.write_text(json.dumps({'argv':cmd,'source_pins':pins},indent=2)+'\n');os.sync()
with (e/(a.name+'-wrapper.log')).open('x') as out:rc=subprocess.run(cmd,stdout=out,stderr=subprocess.STDOUT).returncode
(e/(a.name+'-wrapper-status.json')).write_text(json.dumps({'exit':rc})+'\n');os.sync()
assert json.loads((e/(a.name+'-full/freeze.json')).read_text())['unchanged']
for f,h in pins.items():assert hashlib.sha256(pathlib.Path(f).read_bytes()).hexdigest()==h,f
print('CLOSED',a.name,rc,flush=True);raise SystemExit(rc)
