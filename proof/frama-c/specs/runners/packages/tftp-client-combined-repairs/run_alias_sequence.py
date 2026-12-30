"""Only corrected alias caller: fresh Eva then target-containing WP."""
from pathlib import Path
import argparse,json,subprocess,sys
p=argparse.ArgumentParser();p.add_argument('--run',required=True,type=Path);p.add_argument('--assets',required=True,type=Path);p.add_argument('--imports',required=True,type=Path);p.add_argument('--out',required=True,type=Path);z=p.parse_args();R=Path.cwd();P=Path(__file__).resolve().parent;B=z.run.resolve();A=z.assets.resolve();I=z.imports.resolve();O=z.out.resolve();assert not O.exists();O.mkdir();plans=[];records=[]
for mode in ['eva','wp']:
 name='alias-'+mode;out=O/name;cmd=[sys.executable,'-B',str(P/'run_captured.py'),'--baseline',str(B),'--assets',str(A),'--out',str(out),'--input-root',str(I)]
 if mode=='wp':cmd+=['--input-root',str(O/'alias-eva')]
 cmd+=['--',sys.executable,'-B',str(P/'run_alias_final.py'),'--run',str(B),'--assets',str(A),'--imports',str(I),'--out',str(out),'--phase','final-'+mode]
 if mode=='wp':cmd+=['--eva',str(O/'alias-eva')]
 plans.append({'name':name,'argv':cmd,'out':str(out)})
(O/'plan.json').write_text(json.dumps({'argv':[sys.executable,*sys.argv],'cwd':str(R),'plans':plans,'scope':'Single corrected caller expected value 2. Target/helper contracts and bodies unchanged; no independent/native/helper rerun.'},indent=2)+'\n')
for row in plans:
 with(O/(row['name']+'.stdout')).open('w')as f:rc=subprocess.run(row['argv'],cwd=R,stdout=f,stderr=subprocess.STDOUT).returncode
 records.append(dict(row,exit=rc));(O/'status.json').write_text(json.dumps(records,indent=2)+'\n');print(row['name'],rc,flush=True);assert rc==0
