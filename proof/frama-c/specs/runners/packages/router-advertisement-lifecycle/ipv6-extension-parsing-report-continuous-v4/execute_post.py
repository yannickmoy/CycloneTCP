"""One fixed read-only reporting phase; never rerun analyzers or repair raw reports."""
from pathlib import Path
import argparse,json,subprocess,os
p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);p.add_argument('--evidence',type=Path,required=True);p.add_argument('--steps',required=True);a=p.parse_args();root=a.root.resolve();e=a.evidence.resolve();here=Path(__file__).resolve().parent;rp=here.parent
for name in ['assess2','final1','callers1','controls2','native1','setup4','runtime-recovery1','runtime-binding1']:
 d=e/(name+'-full');assert json.loads((d/'freeze.json').read_text())['unchanged'] and json.loads((d/'status.json').read_text())['exit']==0,name
plan=json.loads((e/'final-report-plan4.json').read_text())
import hashlib
for name,digest in plan['tools'].items():assert hashlib.sha256(Path(name).read_bytes()).hexdigest()==digest,name
for step in a.steps.split(','):
 assert not (e/'assess1-full/freeze.json').exists()
 assert step in ['tests1','reader1','nativecheck1','audit1']
 script={'tests1':'run_tests.py','reader1':'read_reports.py','nativecheck1':'check_native.py','audit1':'audit.py'}[step];inner=['python3','-B',str(here/script),'--out',str(e/step)]
 if step!='tests1':inner+=['--evidence',str(e)];inner=['python3','-B',str(here/'capture_post.py'),'--evidence',str(e),'--out',str(e/(step+'-raw')),'--',*inner]
 cmd=['python3','-B',str(rp/'continuous-runtime-v3/capture.py'),'--root',str(root),'--out',str(e/(step+'-full'))]
 for path in [here,rp/'original-body-adapter-continuous-v3',rp/'ipv6-extension-parsing-native-continuous-v1',e/'generation2/prepared',rp.parents[2]/'contracts/packages/router-advertisement-lifecycle/ipv6-extension-parsing-continuous-v2',e/'baseline1/run',e/'recovery-inspection2',e/'setup4',e/'runtime-recovery1',e/'runtime-binding1',rp/'ipv6-extension-parsing-run-continuous-v4']:
  cmd+=['--input-root',str(path)]
 for path in [e/'baseline1-profile-qualification.json',e/'setup4-binding-review.json',e/'sqlite-runtime-observation.json',e/'initial-review-map.json',e/'initial-source-review.json',e/'final-report-plan4.json',root.parent/'SOURCE_SNAPSHOT.json',e/'baseline1/run/why3.conf',e/'baseline1/run/ipv6__ipv6.c/config/net_config.h']:
  cmd+=['--config',str(path)]
 cmd+=['--',*inner]
 plan=e/(step+'-plan.json');assert not plan.exists() and not(e/(step+'-full')).exists();plan.write_text(json.dumps({'argv':cmd,'cwd':str(root)},indent=2)+'\n');os.sync()
 with (e/(step+'-wrapper.log')).open('x') as log:rc=subprocess.run(cmd,cwd=root,stdout=log,stderr=subprocess.STDOUT).returncode
 (e/(step+'-wrapper-status.json')).write_text(json.dumps({'exit':rc})+'\n');os.sync();assert rc==0,(step,rc);assert json.loads((e/(step+'-full/freeze.json')).read_text())['unchanged'];print('CLOSED',step,flush=True)
