"""Fresh original assessment and explicit repaired final snapshot. Evidence outside specs."""
import argparse,pathlib,json,sys,subprocess,hashlib
p=argparse.ArgumentParser();p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);z=p.parse_args();R=pathlib.Path.cwd();T=pathlib.Path(__file__).resolve().parent;B=z.run.resolve();O=z.out.resolve();assert not O.is_relative_to(R/'proof/frama-c/specs');O.mkdir();records=[];J=lambda p:json.loads(p.read_text())
def run(n,cmd):
 (O/(n+'-argv.json')).write_text(json.dumps(cmd,indent=2)+'\n')
 with(O/(n+'.log')).open('w')as s:q=subprocess.run(cmd,cwd=R,stdout=s,stderr=subprocess.STDOUT)
 records.append({'name':n,'argv':cmd,'exit':q.returncode});(O/'replay-status.json').write_text(json.dumps(records,indent=2)+'\n');assert q.returncode==0,(n,q.returncode)
def phase(n,mode,A,I=None,E=None):
 out=O/n;cmd=[sys.executable,'-B',str(T/'run_phase_v7.py'),'--run',str(B),'--assets',str(A),'--out',str(out),'--phase',mode]
 if I:cmd+=['--imports',str(I)]
 if E:cmd+=['--eva',str(E)]
 run(n,cmd);st=J(out/'status.json');assert st['inputs_unchanged']
 if mode in ['setup','import']or mode.endswith('eva'):assert not st.get('failed_commands',[]),(n,st)
 if mode=='native':assert st['failed_commands']==['open-null','open-readonly','file-invalid','file-readonly','open-socket','file-socket','open-network','file-name','false-open','false-file'],(n,st)
 return out
# The source override pins the original historical body even if main has integrated the repair.
A=O/'assets-original';run('materialize-original',[sys.executable,'-B',str(T/'materialize_v2.py'),'--source-overrides',str(T/'original-source-overrides.json'),'--out',str(A)])
phase('setup-original','setup',A);I=phase('import-original','import',A);phase('native-original','native',A);E=phase('assess-eva','assess-eva',A,I);phase('assess-wp','assess-wp',A,I,E)
F=O/'assets-repaired';run('materialize-repaired',[sys.executable,'-B',str(T/'materialize_v2.py'),'--source-overrides',str(T/'source-overrides.json'),'--fixtures',str(T/'final-inputs'),'--out',str(F)])
phase('setup-repaired','setup',F);I=phase('import-repaired','import',F);phase('native-repaired','native',F);E=phase('final-eva','final-eva',F,I);phase('final-wp','final-wp',F,I,E)
print('Fresh phases captured. Target/helper/domain/model gaps still require semantic review; no proof acceptance.')
