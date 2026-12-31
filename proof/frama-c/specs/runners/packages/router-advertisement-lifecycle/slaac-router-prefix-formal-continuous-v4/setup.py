from pathlib import Path
import argparse,json,shlex,subprocess,os,importlib.util,hashlib
p=argparse.ArgumentParser();p.add_argument('--baseline',type=Path,required=True);p.add_argument('--prepared',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();a.out.mkdir();root=Path.cwd();rp=Path(__file__).resolve().parent.parent;adapter=rp/'original-body-adapter-continuous-v3/lane_importer.py'
raw=shlex.split((a.baseline/'ipv6__slaac_misc.c/slaacParseRouterAdv/command.txt').read_text());front=['-no-variadic-translation','-machdep',raw[raw.index('-machdep')+1],next(x for x in raw if x.startswith('-cpp-extra-args='))]
assert '-D__linux__=1' in front[-1] and '-U__linux__' not in front[-1]
cmd=['python3','-B',str(adapter),'run','--original-definition','osGetSystemTime:Common/os_port_none.c','--original-definition','swapInt16:Common/cpu_endian.c','--original-definition','swapInt32:Common/cpu_endian.c','--prepared',str(a.prepared.resolve()),'--out',str(a.out/'parse')]
for x in front:cmd+=['--frontend-arg='+x]
for x in ['CycloneTCP/ipv6/slaac_misc.c','CycloneTCP/ipv6/ipv6.c','CycloneTCP/ipv6/ipv6_misc.c','CycloneTCP/ipv6/ndp_misc.c','CycloneTCP/core/nic.c','Common/os_port_none.c','Common/cpu_endian.c','CycloneTCP/proof/frama-c/codebase/contexts/slaac-router-prefix-entry.c','CycloneTCP/proof/frama-c/codebase/contexts/slaac-router-prefix-controls.c','CycloneTCP/proof/frama-c/strategies.c','CycloneTCP/proof/frama-c/core/strategies.c']:cmd+=['--source',x]
cmd+=['--','-print','-no-unicode','-ocode','effective.c'];(a.out/'argv.json').write_text(json.dumps(cmd,indent=2)+'\n')
with (a.out/'wrapper.log').open('xb') as f:rc=subprocess.run(cmd,cwd=root,stdout=f,stderr=subprocess.STDOUT).returncode
(a.out/'status.json').write_text(json.dumps({'exit':rc})+'\n');assert rc==0,rc
spec=importlib.util.spec_from_file_location('lane',adapter);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);u=m.upstream();text=(a.out/'parse/effective.c').read_text();rows=u.extract(text);bindings={}
for name,marker in [('osGetSystemTime','terminates'),('ipv6GetLinkLocalAddrState','null_result'),('ipv6CompPrefix','ten_bit_result'),('slaacParseRouterAdv','active_options'),('slaacParsePrefixInfoOption','full_option_after_length')]:
 hits=[x for x in rows if x['function']==name];assert len(hits)==1 and hits[0]['definition'],name;assert marker in hits[0]['body'],name;bindings[name]={'contract':hits[0]['body'],'raw_sha256':hashlib.sha256(hits[0]['raw'].encode()).hexdigest()}
assert 'gettimeofday' in text and 'slaacParseRouterAdv' in text
for name in ['slaacParsePrefixInfoOption','slaacParseRouterAdv']:
 assert 'terminates \\true' not in bindings[name]['contract'], name
 assert 'exits' in bindings[name]['contract'] and 'old' in bindings[name]['contract'], name
for name in ['falsePrefixPost','falseRouterPost','falseGetterPost','falseComparePost']:
 hits=[x for x in rows if x['function']==name];assert len(hits)==1 and hits[0]['definition'] and 'false_control' in hits[0]['body'],name

(a.out/'effective-bindings.json').write_text(json.dumps(bindings,indent=2)+'\n')
nraw=shlex.split((a.baseline/'ipv6__slaac_misc.c/native-command.txt').read_text());native=[x for x in nraw[:-1] if x!='-fsyntax-only'];results=[]
for name,file,extra in [('entry',rp/'slaac-router-prefix-preparation-continuous-v5/entry.c',['-Wno-unused-variable','-Wno-unused-but-set-variable'])]:
 cmd=native+['-Wall','-Wextra','-Werror','-Wno-unused-parameter',*extra,'-fsyntax-only',str(file)];(a.out/(name+'-argv.json')).write_text(json.dumps(cmd,indent=2)+'\n')
 with (a.out/(name+'.log')).open('xb') as f:rc=subprocess.run(cmd,cwd=root,stdout=f,stderr=subprocess.STDOUT).returncode
 results.append({'name':name,'exit':rc,'exceptions':extra});assert rc==0,(name,rc)
(a.out/'strict-status.json').write_text(json.dumps(results,indent=2)+'\n');os.sync();print('SETUP passed')
