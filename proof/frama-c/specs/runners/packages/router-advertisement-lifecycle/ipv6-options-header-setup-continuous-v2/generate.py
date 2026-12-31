"""Measured native profile, published candidate, original-body preparation only."""
from pathlib import Path
import argparse,json,shlex,subprocess,hashlib,os
p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);p.add_argument('--baseline',type=Path,required=True);p.add_argument('--contracts',type=Path,required=True);p.add_argument('--canonical-catalog',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();a.out.mkdir();here=Path(__file__).resolve().parent;rp=here.parent
raw=shlex.split((a.baseline/'ipv6__ipv6.c/native-command.txt').read_text());native=[x for x in raw[:-1] if x!='-fsyntax-only'];stages=[]
def run(name,cmd,stdout=None):
 (a.out/(name+'-argv.json')).write_text(json.dumps({'argv':cmd,'cwd':str(a.root)},indent=2)+'\n')
 with (a.out/(name+'.log')).open('xb') as log:
  x=subprocess.run(cmd,cwd=a.root,stdout=log,stderr=subprocess.STDOUT)
 stages.append({'name':name,'exit':x.returncode});(a.out/'stages.json').write_text(json.dumps(stages,indent=2)+'\n');assert x.returncode==0,(name,x.returncode)
run('profile-build',native+['-Wall','-Wextra','-Werror','-Wno-unused-parameter',str(rp/'ipv6-options-header-preparation-continuous-v4/profile.c'),'-o',str(a.out/'profile')])
run('profile-measure',[str(a.out/'profile')]);profile=json.loads((a.out/'profile-measure.log').read_text());(a.out/'profile.json').write_text(json.dumps(profile,indent=2)+'\n')
prep=rp/'ipv6-options-header-preparation-continuous-v4'
run('contracts',['python3','-B',str(prep/'prepare.py'),'--profile',str(a.out/'profile.json'),'--out',str(a.contracts),'--entry',str(prep/'entry.c')])
run('materialize',['python3','-B',str(rp/'original-body-adapter-continuous-v4/lane_importer.py'),'prepare','--root',str(a.root),'--canonical-catalog',str(a.canonical_catalog.resolve()),'--interfaces',str(a.contracts/'interfaces.json'),'--out',str(a.out/'prepared')])
os.sync();print('GENERATION CLOSED',json.dumps(profile))
