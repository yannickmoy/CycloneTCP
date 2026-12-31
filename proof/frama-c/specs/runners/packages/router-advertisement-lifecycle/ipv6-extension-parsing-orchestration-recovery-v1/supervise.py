"""Durable phase supervision; analyzer/prover time limits stay in the pinned child recipes."""
from pathlib import Path
import argparse,json,subprocess,datetime,os
p=argparse.ArgumentParser();p.add_argument('--cwd',type=Path,required=True);p.add_argument('--out',type=Path,required=True);p.add_argument('command',nargs=argparse.REMAINDER);a=p.parse_args();a.out.mkdir();cmd=a.command[1:] if a.command[:1]==['--'] else a.command;assert cmd
record={'argv':cmd,'cwd':str(a.cwd.resolve()),'pid':os.getpid(),'process_group':os.getpgrp(),'started_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()};(a.out/'argv.json').write_text(json.dumps(record,indent=2)+'\n');os.sync()
with (a.out/'stdout.log').open('xb') as f:rc=subprocess.run(cmd,cwd=a.cwd,stdout=f,stderr=subprocess.STDOUT).returncode;f.flush();os.fsync(f.fileno())
(a.out/'status.json').write_text(json.dumps({'exit':rc,'closed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()},indent=2)+'\n');os.sync();raise SystemExit(rc)
