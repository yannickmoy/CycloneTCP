import pathlib,json,subprocess,sys,os,argparse,shutil
sys.dont_write_bytecode=True
p=argparse.ArgumentParser();p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--assets',type=pathlib.Path,default=pathlib.Path(__file__).resolve().parent);args=p.parse_args();r=pathlib.Path.cwd();a=args.assets.resolve();sys.path.insert(0,str(r/'proof/frama-c/codebase'));import verify_response_body as v
out=args.out.resolve();meta=out.with_name(out.name+'-audit');meta.mkdir(exist_ok=False)
extra={pathlib.Path(__file__).resolve(),a/'selection.json',r/'proof/frama-c/codebase/targets.json'}
for directory,dirs,names in os.walk(r/'proof/frama-c'):
 dirs[:]=[n for n in dirs if not n.startswith('out-')and n not in('.git','__pycache__','.frama-c')]
 extra|={pathlib.Path(directory)/n for n in names if pathlib.Path(n).suffix in('.json','.yaml','.yml','.toml','.conf')}
for base in ['/opt/frama-c/share/frama-c','/opt/frama-c/share/why3','/home/moy/.opam/default/share/why3']:
 extra|={p for p in pathlib.Path(base).rglob('*') if p.is_file()}
env=dict(os.environ);env['PATH']=str(r.parent/'.proof-tools/bin')+':/home/moy/.opam/default/bin:'+env['PATH'];extra|={pathlib.Path(shutil.which(x,path=env['PATH'])).resolve() for x in ['frama-c','gcc','why3','alt-ergo','z3','cvc5']};before=v.inputs(extra);v.write_json(meta/'inputs-before.json',before)
cmd=['python3','proof/frama-c/codebase/verify_codebase.py','--all-codebase','--individual','--selection-file',str(a/'selection.json'),'--out',str(out),'--jobs','1','--prover-jobs','1','--timeout','1','--wall-timeout','15','--eva-timeout','15','--context-wp-timeout','15','--contract-interfaces','--context-after-proved','--continue-on-model-warnings','--string-model','local-no-non-escaping','--eva-before-wp'];v.write_json(meta/'argv.json',cmd);env=dict(os.environ);env['PATH']=str(r.parent/'.proof-tools/bin')+':/home/moy/.opam/default/bin:'+env['PATH']
with (meta/'runner.log').open('w') as stream:code=subprocess.run(cmd,cwd=r,env=env,stdout=stream,stderr=subprocess.STDOUT).returncode
after=v.inputs(extra);v.write_json(meta/'inputs-after.json',after);v.write_json(meta/'status.json',{'exit':code,'inputs_unchanged':before==after});print(code,before==after)

for root in [out,meta]:
 if root.exists():
  for f in root.rglob('*'):
   if f.is_file():
    with f.open('rb')as q:os.fsync(q.fileno())
  fd=os.open(root,os.O_RDONLY);os.fsync(fd);os.close(fd)
