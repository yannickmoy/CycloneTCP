#!/usr/bin/env python3
from pathlib import Path
import argparse,subprocess,re,json,hashlib,os,shlex
p=argparse.ArgumentParser();p.add_argument('--out',required=True,type=Path);x=p.parse_args();F=Path(__file__).resolve().parent;C=F.parents[1];R=C.parent;O=x.out.resolve();O.mkdir(exist_ok=False);H=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
config=O/'config';config.mkdir();(config/'net_config.h').write_text('#include "'+str(C/'proof/frama-c/codebase/config/net_config.h')+'"\n#undef IPV6_SUPPORT\n#define IPV6_SUPPORT ENABLED\n#undef DHCPV6_CLIENT_SUPPORT\n#define DHCPV6_CLIENT_SUPPORT ENABLED\n#undef DHCPV6_TRACE_LEVEL\n#define DHCPV6_TRACE_LEVEL 5\n#undef IPV6_DNS_SERVER_LIST_SIZE\n#define IPV6_DNS_SERVER_LIST_SIZE 3\n')
incs=['-I'+str(config),'-I'+str(C/'proof/frama-c/config'),'-I'+str(C),'-I'+str(R/'Common'),'-I'+str(R/'CycloneCRYPTO'),'-I'+str(R/'CycloneSSL')];base=['gcc','-std=c11','-g','-O1','-Wformat=2','-Werror=format','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-U__linux__','-U__FreeBSD__']+incs;san=['-fsanitize=address,undefined,bounds-strict','-fno-sanitize-recover=all','-fno-omit-frame-pointer','-no-pie'];status={};inputs={}
def getfn(s,head):
 a=s.index(head);b=s.index('\n/**',a)if'\n/**'in s[a:]else len(s);t=s[a:b];return t[:t.rfind('}')+1]
def run(name,argv):
 d=O/name;d.mkdir();(d/'argv.json').write_text(json.dumps(list(map(str,argv)),indent=2)+'\n')
 with(d/'command.log').open('w')as f:q=subprocess.run(list(map(str,argv)),cwd=C,stdout=f,stderr=subprocess.STDOUT,timeout=30,env={**os.environ,'ASAN_OPTIONS':'detect_leaks=0:abort_on_error=1'})
 status[name]={'exit':q.returncode};return q.returncode
for variant in ['original','fixed']:
 B=F/'original'if variant=='original'else R;V=O/variant;V.mkdir();source=B/'CycloneTCP/dhcpv6/dhcpv6_debug.c';s=source.read_text();preamble=s[:s.index('error_t dhcpv6DumpMessage(')];preamble=preamble[:preamble.rfind('/**')];formatter=R/'CycloneTCP/ipv6/ipv6.c';(V/'direct.c').write_text(preamble+'\n'+getfn(s,'error_t dhcpv6DumpDnsServersOption(')+'\n#endif\n'+getfn(formatter.read_text(),'char_t *ipv6AddrToString(')+'\n')
 client=B/'CycloneTCP/dhcpv6/dhcpv6_client_misc.c';s=getfn(client.read_text(),'void dhcpv6ClientParseReply(');a=s.index('   //Automatic DNS server configuration?');b=s.index('   //Reply message received in response to a Confirm message?',a);block=s[a:b];(V/'client-block.c').write_text('#include "core/net.h"\n#include "dhcpv6/dhcpv6_client.h"\n#include "dhcpv6/dhcpv6_common.h"\nvoid testDnsBlock(Dhcpv6ClientContext *context,NetInterface *interface,const Dhcpv6Message *message,size_t length){uint_t i,n;Dhcpv6Option *option;\n'+block+'}\n')
 units=[F/'regression.c',V/'direct.c',V/'client-block.c',C/'dhcpv6/dhcpv6_common.c',R/'Common/cpu_endian.c',R/'Common/os_port_none.c'];deps={source,client,formatter,Path(__file__)}
 for index,u in enumerate(units):
  argv=base+['-M','-MT','UNIT',str(u)];d=V/('deps-'+str(index));d.mkdir();(d/'argv.json').write_text(json.dumps(argv,indent=2)+'\n');q=subprocess.run(argv,cwd=C,capture_output=True,text=True);(d/'command.log').write_text(q.stdout+q.stderr);assert q.returncode==0;tokens=shlex.split(q.stdout.replace('\\\n',' '));assert tokens.pop(0)=='UNIT:';deps.update(Path(z)if Path(z).is_absolute()else C/z for z in tokens)
 capture={str(z.resolve()):H(z)for z in deps};(V/'inputs-before.json').write_text(json.dumps(capture,indent=2,sort_keys=True)+'\n');assert run(variant+'-build',base+san+list(map(str,units))+['-o',str(V/'test')])==0
 for mode in ['guarded','client','dump']:run(variant+'-'+mode,[V/'test',mode])
 after={f:H(Path(f))for f in capture};(V/'inputs-after.json').write_text(json.dumps(after,indent=2,sort_keys=True)+'\n');assert after==capture;inputs[variant]={'files':len(capture),'stable':True}
(O/'status.json').write_text(json.dumps({'commands':status,'inputs':inputs},indent=2)+'\n');assert status['original-client']['exit']!=0;assert all(status['fixed-'+x]['exit']==0for x in ['guarded','client','dump']);assert status['original-guarded']['exit']==0;print(json.dumps(status,indent=2))
