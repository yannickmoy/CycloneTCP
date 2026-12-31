from pathlib import Path
import argparse,json,subprocess,os
p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);a=p.parse_args();e=a.evidence.resolve();rp=Path(__file__).resolve().parent.parent
cmd=['python3','-B',str(rp/'ipv6-options-header-formal-continuous-v1/phase.py'),'--setup',str(e/'setup2'),'--plans',str(e/'plans1'),'--capture',str(e/'calibration2-full'),'--out',str(e/'calibration2'),'--phase','calibration']
rc=subprocess.run(cmd).returncode;assert rc==0,rc
old=json.loads((e/'setup2/native-argv.json').read_text());new=list(old);assert new[-1]==str(rp/'ipv6-options-header-native-continuous-v1/native.c');new[-1]=str(rp/'ipv6-options-header-native-continuous-v2/native.c')
(e/'calibration2/native-v2-argv.json').write_text(json.dumps(new,indent=2)+'\n')
with (e/'calibration2/native-v2.log').open('xb') as f:rc=subprocess.run(new,stdout=f,stderr=subprocess.STDOUT).returncode
(e/'calibration2/native-v2-status.json').write_text(json.dumps({'exit':rc})+'\n');os.sync();assert rc==0,rc
print('CALIBRATION_AND_STRICT_NATIVE_V2 passed',flush=True)
