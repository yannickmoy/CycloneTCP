#!/usr/bin/env python3
"""Original diagnostics and repaired equality against an independent label decoder."""
from pathlib import Path
import argparse,hashlib,json,os,re,shlex,subprocess
p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);a=p.parse_args();here=Path(__file__).resolve().parent;root=here.parents[1];out=a.out.resolve();out.mkdir(parents=True,exist_ok=False)
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
def write(n,x):(out/n).write_text(json.dumps(x,indent=2)+'\n')
flags=['gcc','-std=c11','-U__linux__','-U__FreeBSD__','-I'+str(root/'fixes/ntp-dns-bounds/config'),'-I'+str(root/'proof/frama-c/config'),'-I'+str(root),'-I'+str(root/'core'),'-I'+str(root.parent/'Common'),'-I'+str(root.parent/'CycloneCRYPTO'),'-I'+str(root.parent/'CycloneSSL'),'-Wall','-Wextra','-Werror','-Wno-unused-parameter','-O1','-g','-fno-inline','-fno-pie','-fsanitize=address,undefined','-fno-sanitize-recover=all','-fno-omit-frame-pointer','-ffunction-sections','-fdata-sections'];results={};argvs={};paths={Path(__file__).resolve(),here/'fixture-lineage.json'};plans=[]
os.environ['ASAN_OPTIONS']='detect_leaks=1:abort_on_error=1';os.environ['UBSAN_OPTIONS']='halt_on_error=1:abort_on_error=1:print_stacktrace=1'
def run(name,cmd):
 r=subprocess.run(cmd,cwd=root,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=90);(out/(name+'.log')).write_bytes(r.stdout);results[name]={'returncode':r.returncode,'log_sha256':sha(out/(name+'.log'))};argvs[name]=cmd;write('results.json',results);write('argv.json',argvs);assert r.returncode==0,(name,r.returncode,r.stdout[-1800:]);return r
for kind in ['before','after']:
 sources=[here/'before/dns/dns_common.c'if kind=='before'else root/'dns/dns_common.c',here/('original-regression.c'if kind=='before'else'regression.c')];objects=[]
 for i,src in enumerate(sources):
  name=kind+'-'+str(i);r=run('deps-'+name,flags+['-M',str(src)]);paths|={Path(x).resolve()for x in shlex.split(r.stdout.decode().replace('\\\n',' ').split(':',1)[1])};obj=out/(name+'.o');plans.append(('build-'+name,flags+['-c',str(src),'-o',str(obj)]));objects.append(str(obj))
 binary=out/kind;plans.append(('link-'+kind,['gcc','-no-pie','-fsanitize=address,undefined','-Wl,--gc-sections',*objects,'-o',str(binary)]));plans.append(('run-'+kind,[str(binary)]))
before={str(p):sha(p)for p in paths};write('inputs-before.json',before)
try:
 for name,cmd in plans:run(name,cmd)
 prior={k:int(v)for k,v in re.findall(r'(\w+)=(\d+)',(out/'run-before.log').read_text())};fixed={k:int(v)for k,v in re.findall(r'(\w+)=(\d+)',(out/'run-after.log').read_text())}
 assert prior=={'calls':2441738,'valid_prefix_calls':135570,'compression_mismatches':1158,'root_mismatches':396,'tail_mismatches':762,'backward_root_mismatches':6,'nul_different_equal':65228,'plain_matches':16129},prior
 assert fixed=={'calls':2441738,'valid_prefix_calls':135570,'compression_comparisons':1158,'root_comparisons':396,'tail_comparisons':762,'backward_root_comparisons':6,'nul_different_compared':65228,'plain_matches':16129},fixed
 write('comparison.json',{'before':prior,'after':fixed,'scope':'Same independent iterative decoder and finite inputs; after fixture asserts equality/order instead of the original defect outcomes. All repaired checks pass. No general theorem or network reachability claim.'})
finally:
 after={str(p):sha(p)for p in paths};write('inputs-after.json',after);write('freeze.json',{'stable':before==after,'scope':'Actual source and GCC-M dependencies, not exhaustive SDK/installed models.'});assert before==after
print('PASS:2441738 repaired calls and same-size original diagnostic matrix')
