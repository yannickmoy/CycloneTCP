"""Prospective full source/runtime freeze. Outputs must be outside input trees."""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
import argparse,hashlib,json,os,subprocess,time
from runtime_inputs import discover,files_under,default_why3_configuration
p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);p.add_argument('--out',type=Path,required=True);p.add_argument('--input-root',type=Path,action='append',default=[]);p.add_argument('--config',type=Path,action='append',default=[]);p.add_argument('command',nargs=argparse.REMAINDER);a=p.parse_args();root=a.root.resolve();out=a.out.resolve();out.mkdir(exist_ok=False);cmd=a.command[1:] if a.command[:1]==['--'] else a.command;assert cmd
inputs=[root.parent/n for n in ['CycloneTCP','Common','CycloneCRYPTO','CycloneSSL'] if (root.parent/n).is_dir()]+[Path(__file__).parent.resolve(),*[x.resolve() for x in a.input_root]]
assert all(not out.is_relative_to(x) for x in inputs)
env=dict(os.environ);env['PYTHONDONTWRITEBYTECODE']='1';env['GIT_OPTIONAL_LOCKS']='0';env['PATH']=str(root.parent/'.proof-tools/bin')+':/home/moy/.opam/default/bin:'+env['PATH'];configs=[x.resolve() for x in a.config];assert all(x.is_file() for x in configs)
def write(name,value):
 p=out/name;p.write_text(json.dumps(value,indent=2)+'\n')
 with p.open('rb') as f:os.fsync(f.fileno())
def snapshot():
 why=[p for p in configs if p.name=='why3.conf']
 default=default_why3_configuration(env)
 if default['exists']:
  default_path=Path(default['resolved'])
  if default_path not in why:why.append(default_path)
 census=discover(configurations=why or None,input_roots=inputs,python_sources=[Path(__file__)],extra_tools=['git'],env=env)
 census.metadata['outer_default_config_superset']=default
 hashes=census.hashes()
 for p in configs:hashes[str(p)]=hashlib.sha256(p.read_bytes()).hexdigest()
 return hashes,census.metadata
before,scope=snapshot();write('inputs-before.json',before);write('capture-scope.json',scope);write('argv.json',{'argv':cmd,'cwd':str(root),'env_delta':{k:env[k] for k in ['PATH','PYTHONDONTWRITEBYTECODE','GIT_OPTIONAL_LOCKS']}})
started=time.time();rc=None
try:
 with (out/'command.log').open('x') as log:rc=subprocess.run(cmd,cwd=root,env=env,stdout=log,stderr=subprocess.STDOUT).returncode
finally:
 after,after_scope=snapshot();write('inputs-after.json',after);write('capture-scope-after.json',after_scope);write('status.json',{'exit':rc,'seconds':time.time()-started});write('freeze.json',{'unchanged':before==after,'before_count':len(before),'after_count':len(after),'files_added':sorted(set(after)-set(before)),'files_removed':sorted(set(before)-set(after)),'files_changed':[x for x in before.keys()&after.keys() if before[x]!=after[x]]});os.sync()
assert before==after,'Frozen input changed'
print('CLOSED',out.name,rc,len(before),flush=True);raise SystemExit(rc)
