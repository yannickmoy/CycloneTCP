"""One fixed subprocess under existing full runtime and native SDK wrappers."""
import argparse,pathlib,subprocess,json,sys,os
p=argparse.ArgumentParser();p.add_argument('--baseline',required=True,type=pathlib.Path);p.add_argument('--assets',required=True,type=pathlib.Path);p.add_argument('--out',required=True,type=pathlib.Path);p.add_argument('--input-root',type=pathlib.Path,action='append',default=[]);p.add_argument('command',nargs=argparse.REMAINDER);z=p.parse_args();R=pathlib.Path.cwd();P=pathlib.Path(__file__).resolve().parent;Q=R/'proof/frama-c/specs/runners/packages/tftp-client-io';O=z.out.resolve();S=O.with_name(O.name+'-sdk');T=O.with_name(O.name+'-runtime');assert all(not x.exists()for x in[O,S,T]);cmd=z.command[1:]if z.command and z.command[0]=='--'else z.command;assert cmd
sdk=[sys.executable,'-B',str(Q/'capture.py'),'--baseline',str(z.baseline.resolve()),'--assets',str(z.assets.resolve()),'--child-out',str(O),'--out',str(S),'--',*cmd];full=[sys.executable,'-B',str(Q/'full_share_freeze_outputs_v4.py'),'--out',str(T)]
for r in[P,Q,z.assets.resolve(),z.baseline.resolve(),*z.input_root]:full+=['--input-root',str(r.resolve())]
full+=['--config',str(z.baseline.resolve()/'why3.conf'),'--',*sdk];launch=O.with_name(O.name+'-launch.json');assert not launch.exists();launch.write_text(json.dumps({'argv':[sys.executable,*sys.argv],'cwd':str(R),'full_runtime_command':full,'sdk_command':sdk,'inner_command':cmd},indent=2)+'\n');rc=subprocess.run(full,cwd=R).returncode
if rc==0:
 J=lambda f:json.loads(f.read_text());assert J(T/'freeze.json')['unchanged']and J(S/'status.json')['inputs_unchanged']and J(S/'status.json')['child_exit']==0
for d in[O,S,T]:
 if d.exists():
  for f in d.rglob('*'):
   if f.is_file():
    with f.open('rb')as q:os.fsync(q.fileno())
raise SystemExit(rc)
