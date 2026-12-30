#!/usr/bin/env python3
"""Run repository tooling tests with a scoped contemporaneous input audit."""
from pathlib import Path
import argparse,hashlib,json,os,re,subprocess
p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);a=p.parse_args();here=Path(__file__).resolve().parent;root=here.parents[1];out=a.out.resolve();out.mkdir(parents=True,exist_ok=False)
files={Path(__file__).resolve()}|set((root/'proof/frama-c').glob('*.py'))|set((root/'proof/frama-c/codebase').glob('*.py'))|set((root/'proof/frama-c/models').rglob('*.h'))
files|={root/n for n in ['ntp/ntp_debug.c','dns/dns_debug.c','dns_sd/dns_sd_responder_misc.c','mdns/mdns_responder_misc.c','dns/dns_common.c','dns/dns_common.h','core/udp.c','core/ip.c','core/ethernet.c','ppp/ppp.c','http/http_client.c']}
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
results={}
for name,folder,pattern,count in [('policy','proof/frama-c','test_proof_policy.py',31),('features','proof/frama-c/codebase','test_features.py',15)]:
 before={str(p):sha(p)for p in files};cmd=['python3','-B','-m','unittest','discover','-s',folder,'-p',pattern];r=subprocess.run(cmd,cwd=root,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=90,env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1'));(out/(name+'.log')).write_bytes(r.stdout);after={str(p):sha(p)for p in files};s=r.stdout.decode();record={'argv':cmd,'returncode':r.returncode,'observed_count':re.findall(r'Ran (\d+) tests?',s),'expected_count':count,'ok':bool(re.search(r'^OK$',s,re.M)),'inputs_before':before,'inputs_after':after,'stable':before==after,'log_sha256':sha(out/(name+'.log')),'capture_scope':'Changed source files, relevant project Python modules and local model headers; not all dynamically loaded stdlib/config/runtime files or installed share roots.'};(out/(name+'.json')).write_text(json.dumps(record,indent=2)+'\n');results[name]=record;assert r.returncode==0 and record['observed_count']==[str(count)]and record['ok']and record['stable'],s
(out/'results.json').write_text(json.dumps(results,indent=2)+'\n');print('PASS31 policy +15 feature tests; scoped input capture stable')
