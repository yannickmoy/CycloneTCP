#!/usr/bin/env python3
"""Record actual postprocessing argv and immutable before/after inputs."""
import argparse,pathlib,json,sys,os,subprocess,hashlib
sys.dont_write_bytecode=True
p=argparse.ArgumentParser();p.add_argument('--assets',required=True,type=pathlib.Path);p.add_argument('--out',required=True,type=pathlib.Path);p.add_argument('--extra-root',action='append',default=[],type=pathlib.Path);p.add_argument('command',nargs=argparse.REMAINDER);args=p.parse_args();a=args.assets.resolve();out=args.out.resolve();assert not out.exists();out.mkdir();cmd=args.command[1:]if args.command[0]=='--'else args.command
r=pathlib.Path.cwd();sys.path.insert(0,str(r/'proof/frama-c/codebase'));import verify_response_body as v
# Child output must be outside this record and is excluded explicitly before execution.
child=pathlib.Path(cmd[cmd.index('--out')+1]).resolve();assert not child.exists()and child!=out
roots=[a,*[p.resolve()for p in args.extra_root]];fixed={p for root in roots for p in root.rglob('*')if p.is_file()and out not in p.parents and child not in p.parents}
def installed():return {p for root in ['/opt/frama-c/share/frama-c','/opt/frama-c/share/why3','/home/moy/.opam/default/share/why3']for p in pathlib.Path(root).rglob('*')if p.is_file()}
models=installed();assert len(models)==751;fixed|=models|{pathlib.Path(__file__).resolve(),pathlib.Path(sys.executable).resolve()};fixed|={pathlib.Path(x).resolve()for x in cmd if '/'in x and not x.startswith('-')and pathlib.Path(x).is_file()};before=v.inputs(fixed);v.write_json(out/'installed-before.json',{str(p):before[str(p)]for p in sorted(models)})
v.write_json(out/'argv.json',cmd);v.write_json(out/'inputs-before.json',before);v.write_json(out/'invocation.json',{'argv':[sys.executable,*sys.argv],'cwd':str(r),'child_output':str(child)})
env=dict(os.environ);env['PYTHONDONTWRITEBYTECODE']='1'
with(out/'command.log').open('w')as stream:code=subprocess.run(cmd,cwd=r,env=env,stdout=stream,stderr=subprocess.STDOUT).returncode
after=v.inputs(fixed);models_after=installed();v.write_json(out/'installed-after.json',{str(p):v.digest(p)for p in sorted(models_after)});v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'exit':code,'inputs_unchanged':before==after,'installed_paths_unchanged':models==models_after,'installed_files':len(models),'reviewed':False,'accepted':False,'certified':False})
for base in [out,child]:
 if base.exists():
  for f in base.rglob('*'):
   if f.is_file():
    with f.open('rb')as q:os.fsync(q.fileno())
  fd=os.open(base,os.O_RDONLY);os.fsync(fd);os.close(fd)
raise SystemExit(0 if code==0 and before==after and models==models_after else 1)
