"""Focused actual-body regression for host-order Maximum Response Code display."""
import pathlib,subprocess,json,hashlib,re,resource,os
D=pathlib.Path(__file__).resolve().parent;R=D.parents[1];REUSE=D/'run-mld-display';O=D/'run-mld-display2';O.mkdir(exist_ok=False);prior=D/'run-3';H=lambda p:hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
def w(p,o):p.write_text(json.dumps(o,indent=2)+'\n')
def run(n,a):
 if (REUSE/n).is_dir() and (REUSE/n/'status.json').exists():
  d=REUSE/n;assert json.loads((d/'status.json').read_text())['exit']==0;return d
 d=O/n;d.mkdir();w(d/'argv.json',a)
 with (d/'stdout.log').open('w') as f,(d/'stderr.log').open('w') as e:r=subprocess.run(a,cwd=R,stdout=f,stderr=e,timeout=60,preexec_fn=lambda:resource.setrlimit(resource.RLIMIT_CORE,(0,0))).returncode
 w(d/'status.json',{'exit':r});assert r==0,(n,r);return d
# Freeze current dependencies and exact previously compiled objects used for focused linkage.
old=json.loads((prior/'inputs-before.json').read_text());pins={p:H(p) for p in old};pins.update({str(p):H(p) for p in [pathlib.Path(__file__),D/'regression_mld_display.c',D/'intermediate/mld/mld_debug.c']});objects=list(prior.glob('after-*.o'));pins.update({str(p):H(p) for p in objects});pins.update({str(p):H(p) for p in REUSE.rglob('*') if p.is_file()});w(O/'inputs-before.json',pins)
try:
 a=json.loads((prior/'after-pp-mld_mld_debug.c/argv.json').read_text());d=run('pp-after',a);pp=(d/'stdout.log').read_text();oldunit=(prior/'after-mld_mld_debug.c.i').read_text();newunit=oldunit.replace('message->maxRespCode, maxRespDelay / 1000, maxRespDelay % 1000','maxRespCode, maxRespDelay / 1000, maxRespDelay % 1000');assert newunit!=oldunit
 # The selected representation is exactly the old extraction with the sole approved operand change.
 oldpp=(prior/'after-pp-mld_mld_debug.c/stdout.log').read_text();assert pp==oldpp.replace('message->maxRespCode, maxRespDelay / 1000, maxRespDelay % 1000','maxRespCode, maxRespDelay / 1000, maxRespDelay % 1000')
 unit=O/'mld_debug.i';unit.write_text(newunit);obj=REUSE/'mld_debug.o';a=json.loads((prior/'after-compile-mld_mld_debug.c/argv.json').read_text());a[a.index('-c')+1]=str(unit);a[a.index('-o')+1]=str(obj);run('compile-after',a)
 results={}
 for version in ['before-display','after-display']:
  a=json.loads((prior/'after-link/argv.json').read_text());a[a.index(str(D/'regression.c'))]=str(D/'regression_mld_display.c');binary=REUSE/version if version=='before-display' else O/('bin-'+version);a[a.index('-o')+1]=str(binary)
  if version=='after-display':a[a.index(str(prior/'after-mld_mld_debug.c.o'))]=str(obj)
  run('link-'+version,a);d=run(version,[str(binary)]);labels=re.findall(r'CHECK (\d+) (\d+)',(d/'stdout.log').read_text());stderr=(d/'stderr.log').read_text();resp=re.findall(r'Maximum Response Code = (\d+) \((\d+)\.(\d{3})s\)',stderr);qq=re.findall(r'QQIC = (\d+) \((\d+)s\)',stderr);assert len(labels)==len(resp)==len(qq)==25;wrong=[]
  for (r,q),(printed,sec,ms),(qprinted,seconds) in zip(labels,resp,qq):
   r,q=int(r),int(q);delay=r if r<32768 else ((r&4095)|4096)<<(((r>>12)&7)+3);qd=q if q<128 else ((q&15)|16)<<(((q>>4)&7)+3)
   assert int(sec)*1000+int(ms)==delay and int(qprinted)==q and int(seconds)==qd
   if int(printed)!=r:wrong.append([r,int(printed)])
  assert (len(wrong)==15 if version=='before-display' else not wrong),wrong
  results[version]={'calls':25,'response_code_mismatches':wrong,'delay_and_qqic_all_correct':True,'stdout_sha256':H(d/'stdout.log'),'stderr_sha256':H(d/'stderr.log')}
 w(O/'result.json',{'results':results,'source_sha256':H(R/'mld/mld_debug.c'),'intermediate_source_sha256':H(D/'intermediate/mld/mld_debug.c'),'actual_pp_single_operand_change':True,'prior_objects':{str(p):H(p) for p in objects},'no_unaffected_binary_rerun':True});print('PASS MLD asymmetric-byte display25 before/after')
finally:
 after={p:H(p) for p in pins};w(O/'inputs-after.json',after);w(O/'capture.json',{'unchanged':after==pins,'count':len(pins)});assert after==pins
 for p in O.rglob('*'):
  if p.is_file():
   with p.open('rb') as f:os.fsync(f.fileno())
 os.sync()
