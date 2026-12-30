#!/usr/bin/env python3
from pathlib import Path
import subprocess,hashlib,json,re,os,sys,argparse
p=argparse.ArgumentParser();p.add_argument('--out',required=True,type=Path);x=p.parse_args();F=Path(__file__).resolve().parent;C=F.parents[1];R=C.parent;O=x.out.resolve();O.mkdir(exist_ok=False);H=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def function(s,n):
 m=re.search(r'^(?:error_t|void) '+n+r'\(',s,re.M);assert m;i=s.index('\n/**',m.start()) if '\n/**'in s[m.start():]else len(s);t=s[m.start():i];return t[:t.rfind('}')+1]
# Actual profile include, no global configuration edits.
config=O/'config';config.mkdir();(config/'net_config.h').write_text('#include "'+str(C/'proof/frama-c/codebase/config/net_config.h')+'"\n#undef IPV4_SUPPORT\n#define IPV4_SUPPORT ENABLED\n#undef IPV6_SUPPORT\n#define IPV6_SUPPORT ENABLED\n#undef DHCP_CLIENT_SUPPORT\n#define DHCP_CLIENT_SUPPORT ENABLED\n#undef DHCPV6_CLIENT_SUPPORT\n#define DHCPV6_CLIENT_SUPPORT ENABLED\n#undef DHCPV6_TRACE_LEVEL\n#define DHCPV6_TRACE_LEVEL 5\n')
incs=['-I'+str(config),'-I'+str(C/'proof/frama-c/config'),'-I'+str(C),'-I'+str(R/'Common'),'-I'+str(R/'CycloneCRYPTO'),'-I'+str(R/'CycloneSSL')]
flags=['gcc','-std=c11','-g','-O1','-Wformat=2','-Werror=format','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-fsanitize=address,undefined,bounds-strict','-fno-sanitize-recover=all','-fno-omit-frame-pointer','-no-pie','-U__linux__','-U__FreeBSD__']
status={};inputs={}
def run(name,argv,timeout=30):
 d=O/name;d.mkdir();(d/'argv.json').write_text(json.dumps(list(map(str,argv)),indent=2)+'\n')
 with(d/'command.log').open('w')as f:
  try:q=subprocess.run(list(map(str,argv)),cwd=C,stdout=f,stderr=subprocess.STDOUT,timeout=timeout,env={**os.environ,'ASAN_OPTIONS':'detect_leaks=0:abort_on_error=1'});z={'exit':q.returncode}
  except subprocess.TimeoutExpired:z={'timeout':timeout}
 status[name]=z;return z
for variant in ['original','fixed']:
 base=F/'original'if variant=='original'else R;v=O/variant;v.mkdir();src=(base/'CycloneTCP/dhcpv6/dhcpv6_debug.c').read_text();target=function(src,'dhcpv6DumpOroOption');prefix=src[:src.index('error_t dhcpv6DumpMessage(')];prefix=prefix[:prefix.rfind('/**')];# Exact preamble and global initializers; no other function bodies.
 (v/'direct.c').write_text(prefix+'\n'+target+'\n#endif\n')
 misc=(base/'CycloneTCP/dhcp/dhcp_client_misc.c').read_text();m=re.search(r'context->t2 = context->leaseTime \* 7 / 8;' if variant=='original'else r'context->t2 = \(context->leaseTime / 8\) \* 7 \+\s*\(\(context->leaseTime % 8\) \* 7\) / 8;',misc);assert m
 debug=(base/'Common/debug.c').read_text();dc=re.search(r'\b(uint_t|size_t) i;',function(debug,'debugDisplayArray')).group(0);msg=(base/'CycloneTCP/dhcp/dhcp_debug.c').read_text();mc=re.search(r'\b(uint_t|size_t) i;',function(msg,'dhcpDumpMessage')).group(0)
 (v/'arithmetic.c').write_text('#include <limits.h>\n#include "core/net.h"\nuint32_t testT2(uint32_t lease){struct {uint32_t leaseTime,t2;} c={lease,0},*context=&c;'+m.group(0)+'return c.t2;}\nsize_t testDebugCounter(void){'+dc+'i=UINT_MAX;i++;return i;}\nsize_t testMessageCounter(void){'+mc+'i=UINT_MAX;i++;return i;}\n')
 units=[F/'regression.c',v/'direct.c',v/'arithmetic.c',base/'CycloneTCP/dhcp/dhcp_common.c',base/'CycloneTCP/dhcpv6/dhcpv6_common.c',base/'Common/debug.c',R/'Common/cpu_endian.c',R/'Common/os_port_none.c'];argv=flags+incs+list(map(str,units))+['-o',str(v/'test')];inputs.update({str(f):H(f)for f in units});assert run(variant+'-build',argv)['exit']==0
 for name in ['normal','wrap4','wrap6','wrapsub','null-count','base-limit','oro','t2','counter-width','large-get']:run(variant+'-'+name,[v/'test',name],5 if name=='large-get'else 30)
# Preserve every result before assertions, including unexpected harness failures.
(O/'status.json').write_text(json.dumps(status,indent=2)+'\n');(O/'inputs.json').write_text(json.dumps(inputs,indent=2,sort_keys=True)+'\n');assert all(H(Path(f))==h for f,h in inputs.items())
assert status['original-normal']['exit']==0;assert all(status['fixed-'+n].get('exit')==0 for n in ['normal','wrap4','wrap6','wrapsub','null-count','base-limit','oro','t2','counter-width','large-get'])
assert all(status['original-'+n].get('exit',-1)!=0 for n in ['wrap4','wrap6','wrapsub','null-count','base-limit','oro','t2','counter-width','large-get'])
print(json.dumps(status,indent=2))
