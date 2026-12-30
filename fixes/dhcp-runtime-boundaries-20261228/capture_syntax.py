#!/usr/bin/env python3
from pathlib import Path
import subprocess,hashlib,json,shlex,os,argparse
p=argparse.ArgumentParser();p.add_argument('--out',required=True,type=Path);x=p.parse_args();F=Path(__file__).resolve().parent;C=F.parents[1];R=C.parent;O=x.out.resolve();O.mkdir(exist_ok=False);H=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
config=O/'config';config.mkdir();(config/'net_config.h').write_text('#include "'+str(C/'proof/frama-c/codebase/config/net_config.h')+'"\n#undef IPV4_SUPPORT\n#define IPV4_SUPPORT ENABLED\n#undef IPV6_SUPPORT\n#define IPV6_SUPPORT ENABLED\n#undef DHCP_CLIENT_SUPPORT\n#define DHCP_CLIENT_SUPPORT ENABLED\n#undef DHCPV6_CLIENT_SUPPORT\n#define DHCPV6_CLIENT_SUPPORT ENABLED\n#undef DHCP_TRACE_LEVEL\n#define DHCP_TRACE_LEVEL 5\n#undef DHCPV6_TRACE_LEVEL\n#define DHCPV6_TRACE_LEVEL 5\n')
incs=['-I'+str(config),'-I'+str(C/'proof/frama-c/config'),'-I'+str(C),'-I'+str(R/'Common'),'-I'+str(R/'CycloneCRYPTO'),'-I'+str(R/'CycloneSSL')];base=['gcc','-std=c11','-Wformat=2','-Werror=format','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-U__linux__','-U__FreeBSD__']+incs
files=json.loads((F/'source-manifest.json').read_text())['files'];deps=set();commands={}
for rel in files:
 for variant in ['original','fixed']:
  source=(F/'original'/rel)if variant=='original'else R/rel;name=variant+'-'+rel.replace('/','_');d=O/name;d.mkdir();argv=base+['-M','-MT','UNIT',str(source)];(d/'deps-argv.json').write_text(json.dumps(argv,indent=2)+'\n');q=subprocess.run(argv,cwd=C,capture_output=True,text=True);(d/'deps.log').write_text(q.stdout);(d/'deps-errors.log').write_text(q.stderr);assert q.returncode==0
  paths=shlex.split(q.stdout.replace('\\\n',' '));assert paths.pop(0)=='UNIT:';deps.update(Path(z).resolve()if Path(z).is_absolute()else(C/z).resolve()for z in paths);commands[name]=base+['-fsyntax-only',str(source)]
inputs={str(p):H(p)for p in sorted(deps|{Path(__file__),F/'source-manifest.json'})};(O/'inputs-before.json').write_text(json.dumps(inputs,indent=2,sort_keys=True)+'\n');status={}
for name,argv in commands.items():
 d=O/name;(d/'argv.json').write_text(json.dumps(argv,indent=2)+'\n');q=subprocess.run(argv,cwd=C,capture_output=True,text=True);(d/'command.log').write_text(q.stdout+q.stderr);status[name]={'exit':q.returncode,'format_error_lines':[s for s in q.stderr.splitlines()if'error:'in s]}
after={str(p):H(p)for p in sorted(deps|{Path(__file__),F/'source-manifest.json'})};(O/'inputs-after.json').write_text(json.dumps(after,indent=2,sort_keys=True)+'\n');assert inputs==after
status['inputs_unchanged']=True;status['captured_dependencies']=len(inputs);(O/'status.json').write_text(json.dumps(status,indent=2,sort_keys=True)+'\n');print(json.dumps(status,indent=2))
