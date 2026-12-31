from pathlib import Path
import argparse,json,shlex,subprocess,os
p=argparse.ArgumentParser();p.add_argument('--baseline',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();a.out.mkdir();rp=Path(__file__).resolve().parent.parent;raw=shlex.split((a.baseline/'ipv6__slaac_misc.c/native-command.txt').read_text());native=[x for x in raw[:-1] if x!='-fsyntax-only'];stages=[]
for name,source in [('native',rp/'slaac-router-prefix-native-continuous-v2/native.c'),('controls',rp/'slaac-router-prefix-control-preparation-continuous-v1/controls.c')]:
 cmd=native+['-Wall','-Wextra','-Werror','-Wno-unused-parameter','-fsyntax-only',str(source)];(a.out/(name+'-argv.json')).write_text(json.dumps({'argv':cmd,'cwd':str(Path.cwd())},indent=2)+'\n')
 with (a.out/(name+'.log')).open('x') as f:rc=subprocess.run(cmd,stdout=f,stderr=subprocess.STDOUT).returncode
 stages.append({'name':name,'exit':rc});(a.out/'stages.json').write_text(json.dumps(stages,indent=2)+'\n');assert rc==0,(name,rc)
os.sync()
