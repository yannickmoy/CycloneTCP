#!/usr/bin/env python3
from pathlib import Path
import argparse,subprocess,re,json,hashlib,os,shlex
p=argparse.ArgumentParser();p.add_argument('--out',required=True,type=Path);x=p.parse_args();F=Path(__file__).resolve().parent;C=F.parents[1];R=C.parent;O=x.out.resolve();O.mkdir(exist_ok=False);H=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def fn(s,name):
 m=re.search(r'^(?:error_t|void \*)\s*'+name+r'\(',s,re.M);assert m,name;a=m.start();b=s.index('\n/**',a)if'\n/**'in s[a:]else len(s);t=s[a:b];return t[:t.rfind('}')+1]
config=O/'config';config.mkdir();(config/'net_config.h').write_text('#include "'+str(C/'proof/frama-c/codebase/config/net_config.h')+'"\n#undef MODBUS_CLIENT_SUPPORT\n#define MODBUS_CLIENT_SUPPORT ENABLED\n#undef MODBUS_TRACE_LEVEL\n#define MODBUS_TRACE_LEVEL 0\n')
incs=['-I'+str(config),'-I'+str(C/'proof/frama-c/config'),'-I'+str(C),'-I'+str(R/'Common'),'-I'+str(R/'CycloneCRYPTO'),'-I'+str(R/'CycloneSSL')];base=['gcc','-std=c11','-g','-O1','-Wformat=2','-Werror=format','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-U__linux__','-U__FreeBSD__']+incs;san=['-fsanitize=address,undefined','-fno-sanitize-recover=all','-fno-omit-frame-pointer','-no-pie'];status={};caps={};misc=C/'modbus/modbus_client_misc.c';helper=fn(misc.read_text(encoding='latin-1'),'modbusClientGetResponsePdu');pre='#include "modbus/modbus_client.h"\n#include "modbus/modbus_client_pdu.h"\n#include "modbus/modbus_client_misc.h"\n'
def run(name,argv):
 d=O/name;d.mkdir();(d/'argv.json').write_text(json.dumps(list(map(str,argv)),indent=2)+'\n')
 with(d/'command.log').open('w')as f:q=subprocess.run(list(map(str,argv)),cwd=C,stdout=f,stderr=subprocess.STDOUT,timeout=30,env={**os.environ,'ASAN_OPTIONS':'detect_leaks=0:abort_on_error=1'})
 status[name]={'exit':q.returncode};return q.returncode
for variant in ['original','fixed']:
 source=F/'original/modbus/modbus_client_pdu.c'if variant=='original'else C/'modbus/modbus_client_pdu.c';s=source.read_text(encoding='latin-1');v=O/variant;v.mkdir();(v/'actual.c').write_text(pre+helper+'\n'+'\n'.join(fn(s,n)for n in ['modbusClientParseReadCoilsResp','modbusClientParseReadDiscreteInputsResp']));units=[F/'regression.c',v/'actual.c'];deps={source,misc,Path(__file__)}
 for index,u in enumerate(units):
  argv=base+['-M','-MT','UNIT',str(u)];d=v/('deps-'+str(index));d.mkdir();(d/'argv.json').write_text(json.dumps(argv,indent=2)+'\n');q=subprocess.run(argv,cwd=C,capture_output=True,text=True);(d/'command.log').write_text(q.stdout+q.stderr);assert q.returncode==0;t=shlex.split(q.stdout.replace('\\\n',' '));assert t.pop(0)=='UNIT:';deps.update(Path(z)if Path(z).is_absolute()else C/z for z in t)
 before={str(p.resolve()):H(p)for p in deps};(v/'inputs-before.json').write_text(json.dumps(before,indent=2,sort_keys=True)+'\n');assert run(variant+'-build',base+san+list(map(str,units))+['-o',str(v/'test')])==0
 for mode in ['ordinary','top7','zero']:run(variant+'-'+mode,[v/'test',mode])
 after={f:H(Path(f))for f in before};(v/'inputs-after.json').write_text(json.dumps(after,indent=2,sort_keys=True)+'\n');assert before==after;caps[variant]={'files':len(before),'stable':True}
(O/'status.json').write_text(json.dumps({'commands':status,'captures':caps},indent=2)+'\n');assert status['original-top7']['exit']!=0;assert all(status[v+'-'+x]['exit']==0for v in ['original','fixed']for x in ['ordinary','zero']);assert status['fixed-top7']['exit']==0;print(json.dumps(status,indent=2))
