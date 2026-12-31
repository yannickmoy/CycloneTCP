from pathlib import Path
import argparse,json,subprocess,os
p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);a=p.parse_args();e=a.evidence.resolve();rp=Path(__file__).resolve().parent.parent;tool=rp/'slaac-dump-native-continuous-v3';checks=e/'native2-source-checks';checks.mkdir();prepared=e/'generation2/prepared'
commands=[['python3','-B',str(tool/'test_source_guard.py'),str(prepared)],['python3','-B',str(tool/'native_replay.py'),'--baseline',str(e/'baseline1/run'),'--prepared',str(prepared),'--profile',str(e/'generation1/profile.json'),'--capture',str(e/'native2-full'),'--original',str(e/'native1'),'--out',str(e/'native2')]]
(checks/'argv.json').write_text(json.dumps(commands,indent=2)+'\n')
for i,cmd in enumerate(commands):
 with (checks/(str(i)+'.log')).open('x') as f:rc=subprocess.run(cmd,stdout=f,stderr=subprocess.STDOUT).returncode;f.flush();os.fsync(f.fileno())
 (checks/(str(i)+'-status.json')).write_text(json.dumps({'exit':rc})+'\n');assert rc==0,(i,rc)
assert len(json.loads((e/'native2/stages.json').read_text()))==34
os.sync();print('Native candidate-only recovery complete')
