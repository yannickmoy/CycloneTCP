"""Portable one-phase replay; source roots and full runtime/SDK captured separately."""
import argparse,pathlib,json,sys,subprocess,os
sys.dont_write_bytecode=True
p=argparse.ArgumentParser();p.add_argument('--run',required=True,type=pathlib.Path);p.add_argument('--assets',required=True,type=pathlib.Path);p.add_argument('--out',required=True,type=pathlib.Path);p.add_argument('--phase',required=True,choices=['setup','import','native','assess-eva','assess-wp','final-eva','final-wp']);p.add_argument('--imports',type=pathlib.Path);p.add_argument('--eva',type=pathlib.Path);z=p.parse_args();R=pathlib.Path.cwd();P=pathlib.Path(__file__).resolve().parent;B=z.run.resolve();A=z.assets.resolve();O=z.out.resolve();S=O.with_name(O.name+'-sdk');T=O.with_name(O.name+'-runtime');assert all(not x.exists() for x in [O,S,T]);assert not O.is_relative_to(R/'proof/frama-c/specs')
C=R/'proof/frama-c/specs/contracts/packages/tftp-client-requests'
roots=[P,C,A,B]
if z.phase=='import':inner=[sys.executable,'-B',str(P/'prepare_import_v2.py'),'--run',str(B),'--assets',str(A),'--out',str(O)]
else:
 script='run_setup_native.py' if z.phase in ['setup','native'] else ('run_imported.py' if z.phase.startswith('assess') else 'run_imported_v3.py');inner=[sys.executable,'-B',str(P/script),'--run',str(B),'--assets',str(A),'--out',str(O),'--phase',z.phase]
 if script in ['run_imported.py','run_imported_v3.py']:
  assert z.imports;inner+=['--imports',str(z.imports.resolve())];roots+=[z.imports.resolve()]
 if z.eva:inner+=['--eva',str(z.eva.resolve())];roots+=[z.eva.resolve()]
sdk=[sys.executable,'-B',str(P/'capture.py'),'--baseline',str(B),'--assets',str(A),'--child-out',str(O),'--out',str(S),'--',*inner]
cmd=[sys.executable,'-B',str(P/'full_share_freeze_outputs_v4.py'),'--out',str(T)]
for root in roots:cmd+=['--input-root',str(root)]
cmd+=['--config',str(B/'why3.conf'),'--',*sdk]
plan=O.with_name(O.name+'-launch.json');assert not plan.exists();plan.write_text(json.dumps({'argv':[sys.executable,*sys.argv],'cwd':str(R),'full_runtime_command':cmd,'sdk_command':sdk,'inner_command':inner},indent=2)+'\n')
print(json.dumps({'phase':z.phase,'inner_command':inner}),flush=True);code=subprocess.run(cmd,cwd=R).returncode
if code==0:
 J=lambda f:json.loads(f.read_text());assert J(T/'freeze.json')['unchanged'] and J(T/'status.json')['exit']==0;assert J(S/'status.json')['inputs_unchanged'] and J(S/'status.json')['child_exit']==0;assert J(O/'status.json')['inputs_unchanged']
for tree in [T,S,O]:
 if tree.exists():
  for f in tree.rglob('*'):
   if f.is_file():
    with f.open('rb') as stream:os.fsync(stream.fileno())
raise SystemExit(code)
