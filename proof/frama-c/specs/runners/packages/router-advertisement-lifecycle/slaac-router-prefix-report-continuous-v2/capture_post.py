"""Capture exactly enumerated raw evidence plus the complete source/model wrapper."""
import argparse,pathlib,json,hashlib,subprocess,os
p=argparse.ArgumentParser();p.add_argument('--evidence',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('command',nargs=argparse.REMAINDER);a=p.parse_args();e=a.evidence.resolve();out=a.out.resolve();assert not out.exists();out.mkdir();cmd=a.command[1:] if a.command[:1]==['--'] else a.command;assert cmd
# Outputs are fresh sibling directories; no historical raw input is mutated.
roots=[e/x for x in ['assess1','early1','callers1','final2','controls2','callers2','native1','native2','native-updates1','native-updates2','setup1','setup2','setup3','setup4','preflight1','preflight2','preflight3','calibration1','calibration2','calibration3','plans1','plans2']]
paths=set()
for root in roots:
 for f in root.rglob('*'):
  if f.is_file() and (root.name in ['native1','native2','native-updates1','native-updates2'] or f.suffix in {'.json','.csv','.log','.diff','.i','.c','.acsl'}) and not any(x in f.parts for x in ['source-view','session']):paths.add(f)
for d in e.glob('*-full'):
 for n in ['freeze.json','inputs-before.json','inputs-after.json','status.json','capture-scope.json']:
  if (d/n).is_file():paths.add(d/n)
for f in [e/'reader2/reports.json',e/'nativecheck1/native.json',e/'audit2/audit.json',e/'calibration3-equivalence.json',e/'tests1/tests-status.json',e/'tests1/tests-plan.json',e/'reader-tests2/tests-status.json',e/'reader-tests2/tests-plan.json']:
 if f.is_file():paths.add(f)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def snapshot():return {str(p):sha(p) for p in sorted(paths)}
before=snapshot();(out/'raw-inputs-before.json').write_text(json.dumps(before,indent=2)+'\n');(out/'argv.json').write_text(json.dumps(cmd,indent=2)+'\n')
try:
 with (out/'command.log').open('w') as f:rc=subprocess.run(cmd,cwd=pathlib.Path.cwd(),stdout=f,stderr=subprocess.STDOUT).returncode
 (out/'status.json').write_text(json.dumps({'exit':rc})+'\n')
finally:
 after=snapshot();(out/'raw-inputs-after.json').write_text(json.dumps(after,indent=2)+'\n');(out/'freeze.json').write_text(json.dumps({'unchanged':before==after,'count':len(before)})+'\n');os.sync();assert before==after
raise SystemExit(rc)
