#!/usr/bin/env python3
from pathlib import Path
import argparse,hashlib,json,os,shlex,subprocess
p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);a=p.parse_args();here=Path(__file__).resolve().parent;root=here.parents[1];out=a.out.resolve();out.mkdir(parents=True,exist_ok=False)
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
def write(n,x):(out/n).write_text(json.dumps(x,indent=2)+'\n')
flags=['gcc','-std=c11','-U__linux__','-U__FreeBSD__','-I'+str(root/'fixes/ntp-dns-bounds/config'),'-I'+str(root/'proof/frama-c/config'),'-I'+str(root),'-I'+str(root/'core'),'-I'+str(root.parent/'Common'),'-I'+str(root.parent/'CycloneCRYPTO'),'-I'+str(root.parent/'CycloneSSL'),'-Wall','-Wextra','-Werror','-Wno-unused-parameter','-O1','-g','-fno-pie','-fsanitize=address,undefined','-fno-sanitize-recover=all','-fno-omit-frame-pointer','-ffunction-sections','-fdata-sections']
os.environ['ASAN_OPTIONS']='detect_leaks=1:abort_on_error=1';os.environ['UBSAN_OPTIONS']='halt_on_error=1:abort_on_error=1:print_stacktrace=1'
units=['mdns/mdns_responder_misc.c','dns_sd/dns_sd_responder_misc.c','fixes/mdns-name-conflicts/regression.c'];results={};argvs={};plans=[];paths={Path(__file__).resolve()}
def run(name,cmd,expected=0):
 r=subprocess.run(cmd,cwd=root,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=60);(out/(name+'.log')).write_bytes(r.stdout);results[name]={'returncode':r.returncode,'log_sha256':sha(out/(name+'.log'))};argvs[name]=cmd;write('results.json',results);write('argv.json',argvs)
 if expected is not None:assert r.returncode==expected,(name,r.returncode,r.stdout[-1500:])
 return r
for maximum in [1,2,3,4,8,32,63]:
 for kind in (['before','after']if maximum in [8,32] else ['after']):
  f=flags+['-DMDNS_RESPONDER_MAX_HOSTNAME_LEN='+str(maximum),'-DDNS_SD_MAX_INSTANCE_NAME_LEN='+str(maximum)]
  objects=[]
  for rel in units:
   src=here/'before'/rel if kind=='before'and(here/'before'/rel).exists()else root/rel;name=f'{kind}-{maximum}-'+Path(rel).stem;r=run('deps-'+name,f+['-M',str(src)]);paths|={Path(x).resolve()for x in shlex.split(r.stdout.decode().replace('\\\n',' ').split(':',1)[1])};obj=out/(name+'.o');plans.append(('build-'+name,f+['-c',str(src),'-o',str(obj)],0));objects.append(str(obj))
  binary=out/f'{kind}-{maximum}';plans.append((f'link-{kind}-{maximum}',['gcc','-no-pie','-fsanitize=address,undefined','-Wl,--gc-sections',*objects,'-o',str(binary)],0))
  for mode in ([5]if kind=='before'and maximum==8 else[1,2,3,4]if kind=='before'else[0]):plans.append((f'run-{kind}-{maximum}-{mode}',[str(binary),str(mode)],None if kind=='before'else 0))
before={str(x):sha(x)for x in paths};write('inputs-before.json',before)
try:
 for name,cmd,expected in plans:
  r=run(name,cmd,expected)
  if name.startswith('run-before'):assert r.returncode!=0 and b'Assertion'in r.stdout,(name,r.stdout[-500:])
finally:
 after={str(x):sha(x)for x in paths};write('inputs-after.json',after);write('freeze.json',{'stable':before==after,'scope':'Actual source and GCC-M dependencies; finite native profiles.'});assert before==after
print('PASS: seven configured capacities, repeated conflicts, suffix arithmetic, frame and five baseline controls')
