"""Read-only syntax plus exact void-exit recognizer controls; no analyzer execution."""
from pathlib import Path
import argparse,json,subprocess,sys,hashlib
p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);a=p.parse_args();assert not a.out.exists();a.out.mkdir(parents=True);here=Path(__file__).resolve().parent;files={}
for f in sorted(here.glob('*.py')):
 compile(f.read_bytes(),str(f),'exec');files[str(f)]=hashlib.sha256(f.read_bytes()).hexdigest()
argv=[sys.executable,'-B',str(here/'exit_controls.py'),'--out',str(a.out/'controls.json')];(a.out/'argv.json').write_text(json.dumps({'argv':argv,'cwd':str(Path.cwd())},indent=2)+'\n')
with(a.out/'command.log').open('xb')as stream:r=subprocess.run(argv,stdout=stream,stderr=subprocess.STDOUT)
(a.out/'status.json').write_text(json.dumps({'returncode':r.returncode})+'\n');assert r.returncode==0
(a.out/'result.json').write_text(json.dumps({'syntax_files':files,'synthetic_exit_controls':json.loads((a.out/'controls.json').read_text()),'scope':'Reader implementation checks only; no target or solver proof.'},indent=2)+'\n')
