"""One fixed read-only reporting phase; never rerun analyzers or repair raw reports."""
from pathlib import Path
import argparse,json,subprocess,os
p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);p.add_argument('--evidence',type=Path,required=True);p.add_argument('--steps',required=True);a=p.parse_args();root=a.root.resolve();e=a.evidence.resolve();here=Path(__file__).resolve().parent;rp=here.parent
for name in ['assess1','final1','callers1','controls1','native1']:
 d=e/(name+'-full');assert json.loads((d/'freeze.json').read_text())['unchanged'] and json.loads((d/'status.json').read_text())['exit']==0,name
for step in a.steps.split(','):
 assert step in ['tests1','reader1','nativecheck1','audit1']
 script={'tests1':'run_tests.py','reader1':'read_reports.py','nativecheck1':'check_native.py','audit1':'audit.py'}[step];inner=['python3','-B',str(here/script),'--out',str(e/step)]
 if step!='tests1':inner+=['--evidence',str(e)];inner=['python3','-B',str(here/'capture_post.py'),'--evidence',str(e),'--out',str(e/(step+'-raw')),'--',*inner]
 cmd=['python3','-B',str(rp/'continuous-runtime-v3/capture.py'),'--root',str(root),'--out',str(e/(step+'-full')),'--input-root',str(here),'--input-root',str(rp/'original-body-adapter-continuous-v3'),'--input-root',str(rp/'icmpv6-error-dump-native-continuous-v1'),'--input-root',str(e/'generation1/prepared'),'--input-root',str(rp.parents[2]/'contracts/packages/router-advertisement-lifecycle/icmpv6-error-dump-continuous-v1'),'--input-root',str(e/'baseline1/run'),'--config',str(e/'baseline1-profile-qualification.json'),'--config',str(e/'initial-review-map.json'),'--config',str(e/'controller-capture-supplement.json'),'--config',str(e/'CALLER_MODEL_QUALIFICATION.json'),'--config',str(root.parent/'SOURCE_SNAPSHOT.json'),'--config',str(e/'baseline1/run/why3.conf'),'--config',str(e/'baseline1/run/ipv6__icmpv6.c/config/net_config.h'),'--',*inner]
 plan=e/(step+'-plan.json');assert not plan.exists() and not(e/(step+'-full')).exists();plan.write_text(json.dumps({'argv':cmd,'cwd':str(root)},indent=2)+'\n');os.sync()
 with (e/(step+'-wrapper.log')).open('x') as log:rc=subprocess.run(cmd,cwd=root,stdout=log,stderr=subprocess.STDOUT).returncode
 (e/(step+'-wrapper-status.json')).write_text(json.dumps({'exit':rc})+'\n');os.sync();assert rc==0,(step,rc);assert json.loads((e/(step+'-full/freeze.json')).read_text())['unchanged'];print('CLOSED',step,flush=True)
