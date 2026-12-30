"""One-shot sequential continuation after a named formal capture closes successfully."""
from pathlib import Path
import argparse,hashlib,json,os,subprocess,time
p=argparse.ArgumentParser();p.add_argument('--formal-capture',type=Path,required=True);p.add_argument('--map',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();assert not a.out.exists();a.out.mkdir();start=time.monotonic()
def save(name,x):
 with (a.out/name).open('x')as f:json.dump(x,f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
h=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
save('pending.json',{'formal_capture':str(a.formal_capture),'map':str(a.map),'map_sha256':h(a.map),'continuation_sha256':h(Path(__file__)),'scope':'No duplicate analysis or runtime program; wait for stable successful formal wrapper, then one mapped native invocation.'})
while not (a.formal_capture/'freeze.json').exists():
 assert time.monotonic()-start<7200,'Formal closure absent; no native launch'
 time.sleep(5)
argv=['python3','-B',str(Path(__file__).with_name('execute_mapped.py')),'--map',str(a.map),'--require-closed',str(a.formal_capture),'--out',str(a.out/'launch')]
save('argv.json',argv);rc=subprocess.run(argv).returncode;save('status.json',{'returncode':rc});raise SystemExit(rc)
