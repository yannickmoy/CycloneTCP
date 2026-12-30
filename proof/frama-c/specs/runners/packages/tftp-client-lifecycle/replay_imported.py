"""Fresh source-bound materialization/import, two final modes and native checks.
Run from CycloneTCP; all generated assets/evidence must be outside specs.
"""
import argparse,pathlib,json,subprocess,sys
p=argparse.ArgumentParser();p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);z=p.parse_args();B=z.run.resolve();O=z.out.resolve();T=pathlib.Path(__file__).resolve().parent;specs=pathlib.Path.cwd()/'proof/frama-c/specs';assert O!=specs and specs not in O.parents;O.mkdir();A=O/'assets';records=[]
def run(name,cmd):
 (O/(name+'-argv.json')).write_text(json.dumps(cmd,indent=2)+'\n')
 with(O/(name+'.log')).open('w')as stream:q=subprocess.run(cmd,cwd=pathlib.Path.cwd(),stdout=stream,stderr=subprocess.STDOUT)
 records.append({'name':name,'argv':cmd,'exit':q.returncode});(O/'replay-status.json').write_text(json.dumps(records,indent=2)+'\n');assert q.returncode==0,(name,q.returncode)
run('materialize',[sys.executable,'-B',str(T/'materialize_v2.py'),'--out',str(A)])
def phase(name,driver,args):
 d=O/name;s=O/(name+'-sdk');cmd=[sys.executable,'-B',str(T/'capture.py'),'--baseline',str(B),'--assets',str(A),'--child-out',str(d),'--out',str(s),'--',sys.executable,'-B',str(T/driver),'--run',str(B),'--assets',str(A),'--out',str(d),*args];run(name,cmd);st=json.loads((s/'status.json').read_text());assert st['child_exit']==0 and st['inputs_unchanged']
# Native/profile diagnostics come before analysis. No successful backend replacement.
phase('setup','run_inline_historical.py',['--phase','setup']);assert not json.loads((O/'setup/status.json').read_text())['failed_commands']
phase('import-setup','prepare_import_v2.py',[])
for name in ['final-eva','final-wp']:
 args=['--phase',name,'--imports',str(O/'import-setup')]
 if name=='final-wp':args+=['--eva',str(O/'final-eva')]
 phase(name,'run_imported.py',args)
phase('native','run_inline_historical.py',['--phase','native'])
print('All scheduled phases recorded; proof results still require read-only validation and scope review.')
