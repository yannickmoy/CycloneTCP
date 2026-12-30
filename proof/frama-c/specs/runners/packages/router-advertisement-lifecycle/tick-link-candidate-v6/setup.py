"""Zero-goal original-body importer/readiness check; no proof verdict."""
import argparse, pathlib, json, shlex, subprocess, os
p=argparse.ArgumentParser();p.add_argument('--baseline',type=pathlib.Path,required=True);p.add_argument('--prepared',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);a=p.parse_args();out=a.out.resolve();out.mkdir();root=pathlib.Path.cwd();here=pathlib.Path(__file__).resolve().parent
raw=shlex.split((a.baseline/'ipv6__ndp_router_adv_misc.c/ndpRouterAdvTick/command.txt').read_text());front=['-no-variadic-translation',raw[raw.index('-machdep')],raw[raw.index('-machdep')+1],next(x for x in raw if x.startswith('-cpp-extra-args='))]
cmd=['python3',str(here.parent/'original-body-adapter-v3/lane_importer.py'),'run','--original-definition','osGetSystemTime:Common/os_port_none.c','--prepared',str(a.prepared.resolve()),'--out',str(out/'imported')]
for x in front:cmd+=['--frontend-arg='+x]
for x in ['CycloneTCP/core/net.c','CycloneTCP/proof/frama-c/codebase/contexts/router-adv-socket-original-globals.c','CycloneTCP/ipv6/ndp_router_adv_misc.c','CycloneTCP/ipv6/ipv6.c','Common/os_port_none.c','CycloneTCP/proof/frama-c/codebase/contexts/router-adv-tick-link-entry.c','CycloneTCP/proof/frama-c/strategies.c','CycloneTCP/proof/frama-c/core/strategies.c']:cmd+=['--source',x]
cmd+=['--','-print','-no-unicode','-ocode','effective.c']
(out/'argv.json').write_text(json.dumps(cmd,indent=2)+'\n')
with (out/'run.log').open('w') as stream: rc=subprocess.run(cmd,cwd=root,stdout=stream,stderr=subprocess.STDOUT).returncode
(out/'status.json').write_text(json.dumps({'exit':rc,'zero_goal_diagnostic':True})+'\n');os.sync();print('Setup',rc);raise SystemExit(rc)
