#!/usr/bin/env python3
from pathlib import Path
import argparse,hashlib,json,os,shlex,subprocess
p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);a=p.parse_args();here=Path(__file__).resolve().parent;root=here.parents[1];out=a.out.resolve();out.mkdir(parents=True,exist_ok=False)
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
def write(n,x):(out/n).write_text(json.dumps(x,indent=2)+'\n')
flags=['gcc','-std=c11','-U__linux__','-U__FreeBSD__','-I'+str(root/'proof/frama-c/config'),'-I'+str(root),'-I'+str(root/'core'),'-I'+str(root.parent/'Common'),'-I'+str(root.parent/'CycloneCRYPTO'),'-I'+str(root.parent/'CycloneSSL'),'-Wall','-Wextra','-Werror','-Wno-unused-parameter','-O1','-g','-fno-pie','-ffunction-sections','-fdata-sections'];san=['-fsanitize=address,undefined','-fno-sanitize-recover=all','-fno-omit-frame-pointer']
os.environ['ASAN_OPTIONS']='detect_leaks=1:abort_on_error=1';os.environ['UBSAN_OPTIONS']='halt_on_error=1:abort_on_error=1:print_stacktrace=1'
units=['core/udp.c','core/ip.c','core/ethernet.c','ppp/ppp.c','core/net_mem.c','../Common/os_port_none.c','../Common/cpu_endian.c','fixes/udp-ip-link-allocation/regression.c'];results={};argvs={};plans=[];paths={Path(__file__).resolve()};deps={}
def run(name,cmd,expected=0):
 r=subprocess.run(cmd,cwd=root,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=60);(out/(name+'.log')).write_bytes(r.stdout);results[name]={'returncode':r.returncode,'log_sha256':sha(out/(name+'.log'))};argvs[name]=cmd;write('results.json',results);write('argv.json',argvs)
 if expected is not None:assert r.returncode==expected,(name,r.returncode,r.stdout[-1800:])
 return r
for profile in ['eth6','eth4','ppp6','none6']:
 for kind,build in [('before','sanitized'),('after','sanitized'),('after','plain')]:
  f=flags[:1]+['-I'+str(here/('config-'+profile))]+flags[1:]+(san if build=='sanitized'else[]);objects=[]
  for rel in units:
   src=here/'before'/rel if kind=='before'and(here/'before'/rel).exists()else root/rel;name=f'{kind}-{build}-{profile}-'+Path(rel).stem;r=run('deps-'+name,f+['-M',str(src)]);ps={Path(x).resolve()for x in shlex.split(r.stdout.decode().replace('\\\n',' ').split(':',1)[1])};paths|=ps;deps[name]=[str(x)for x in sorted(ps)];obj=out/(name+'.o');plans.append(('build-'+name,f+['-c',str(src),'-o',str(obj)],0));objects.append(str(obj))
  binary=out/f'{kind}-{build}-{profile}';plans.append((f'link-{kind}-{build}-{profile}',['gcc','-no-pie',*(san if build=='sanitized'else[]),'-Wl,--gc-sections','-Wl,--wrap=osAllocMem','-Wl,--wrap=osFreeMem',*objects,'-o',str(binary)],0))
  for mode in ([1]if kind=='before'else[0,100]if build=='plain'else[0]):plans.append((f'run-{kind}-{build}-{profile}-{mode}',[str(binary),str(mode)],None if kind=='before'else 0))
before={str(x):sha(x)for x in paths};write('inputs-before.json',before);write('dependencies.json',deps)
try:
 for name,cmd,expected in plans:
  r=run(name,cmd,expected)
  if name.startswith('run-before'):assert r.returncode!=0 and b'Assertion'in r.stdout and b'b == NULL'in r.stdout,(name,r.stdout[-500:])
finally:
 after={str(x):sha(x)for x in paths};write('inputs-after.json',after);write('freeze.json',{'stable':before==after,'scope':'Actual source and GCC-M dependencies; finite native profiles.'});assert before==after
print('PASS: four actual allocation profiles, boundary/cleanup checks, original wrap controls, real resource failures')
