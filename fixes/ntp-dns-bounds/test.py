#!/usr/bin/env python3
"""Compile actual project bodies, retain baseline controls and sanitizer evidence."""
from pathlib import Path
import argparse,hashlib,json,os,shlex,subprocess,sys
p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);a=p.parse_args();here=Path(__file__).resolve().parent;root=here.parents[1];out=a.out.resolve();out.mkdir(parents=True,exist_ok=False)
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
def write(n,x):(out/n).write_text(json.dumps(x,indent=2)+'\n')
config=here/'config';flags=['gcc','-std=c11','-U__linux__','-U__FreeBSD__','-I'+str(config),'-I'+str(root/'proof/frama-c/config'),'-I'+str(root),'-I'+str(root/'core'),'-I'+str(root.parent/'Common'),'-I'+str(root.parent/'CycloneCRYPTO'),'-I'+str(root.parent/'CycloneSSL'),'-Wall','-Wextra','-Werror','-Wno-unused-parameter','-O1','-g','-fno-pie','-fsanitize=address,undefined','-fno-sanitize-recover=all','-fno-omit-frame-pointer','-ffunction-sections','-fdata-sections']
units=['ntp/ntp_debug.c','dns/dns_debug.c','dns_sd/dns_sd_responder_misc.c','dns/dns_common.c','mdns/mdns_common.c','ipv4/ipv4.c','ipv6/ipv6.c','netbios/nbns_common.c','../Common/cpu_endian.c','../Common/debug.c','../Common/os_port_none.c'];results={};argvs={};dependencies={}
os.environ['ASAN_OPTIONS']='detect_leaks=1:abort_on_error=1';os.environ['UBSAN_OPTIONS']='halt_on_error=1:abort_on_error=1:print_stacktrace=1'
def run(name,cmd,expected=0):
 argvs[name]=cmd;r=subprocess.run(cmd,cwd=root,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=60);(out/(name+'.log')).write_bytes(r.stdout);results[name]={'returncode':r.returncode,'log_sha256':sha(out/(name+'.log'))};write('results.json',results);write('argv.json',argvs)
 if expected is not None:assert r.returncode==expected,(name,r.returncode,r.stdout[-1500:])
 return r
paths={Path(__file__).resolve(),here/'regression.c'}|set(config.rglob('*'))
for kind in ['before','after']:
 for rel in units+['fixes/ntp-dns-bounds/regression.c']:
  src=here/'before'/rel if kind=='before'and(here/'before'/rel).exists()else root/rel
  name=kind+'-'+Path(rel).stem;r=run('deps-'+name,flags+['-M',str(src)]);ps={Path(x).resolve()for x in shlex.split(r.stdout.decode().replace('\\\n',' ').split(':',1)[1])};dependencies[name]=[str(x)for x in sorted(ps)];paths|=ps
before={str(x):sha(x)for x in paths if x.is_file()};write('inputs-before.json',before);write('dependencies.json',dependencies)
try:
 for kind in ['before','after']:
  objects=[]
  for rel in units+['fixes/ntp-dns-bounds/regression.c']:
   src=here/'before'/rel if kind=='before'and(here/'before'/rel).exists()else root/rel;name=kind+'-'+Path(rel).stem;obj=out/(name+'.o');f=flags[:]
   if kind=='before'and rel=='ntp/ntp_debug.c':
    #Preserve the original strict failure, then demote only its known format errors
    run('strict-'+name,f+['-fsyntax-only',str(src)],expected=1);f+=['-Wno-error=format']
   run('build-'+name,f+['-c',str(src),'-o',str(obj)]);objects.append(str(obj))
  binary=out/kind;run('link-'+kind,['gcc','-no-pie','-fsanitize=address,undefined','-Wl,--gc-sections',*objects,'-o',str(binary)])
  if kind=='before':
   for mode in [1,2,3,4]:
    r=run('control-before-'+str(mode),[str(binary),str(mode)],expected=None);assert r.returncode!=0 and (b'AddressSanitizer'in r.stdout or b'runtime error:'in r.stdout)
  else:
   r=run('regression-after',[str(binary),'0']);assert b'CHECKS=381\n'in r.stdout,r.stdout[-300:]
finally:
 after={str(x):sha(x)for x in paths if x.is_file()};write('inputs-after.json',after);write('freeze.json',{'stable':before==after,'scope':'Actual project/compiler-discovered headers; not exhaustive SDK or formal model capture.'});assert before==after
print('PASS: actual-body sanitizer regressions and four preserved failing baseline controls')
