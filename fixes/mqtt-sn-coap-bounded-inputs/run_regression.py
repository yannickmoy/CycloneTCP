"""Actual-source selected function tests with real logger/libc/no-RTOS, ASan and UBSan."""
import argparse,pathlib,json,subprocess,re,hashlib,os,resource
p=argparse.ArgumentParser();p.add_argument('--out',type=pathlib.Path,required=True);a=p.parse_args();D=pathlib.Path(__file__).resolve().parent;R=D.parents[1];O=a.out.resolve();O.mkdir(exist_ok=False);H=lambda p:hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
def w(p,o):p.write_text(json.dumps(o,indent=2)+'\n')
def run(n,a):
 d=O/n;d.mkdir();w(d/'argv.json',a)
 with (d/'stdout.log').open('w') as f,(d/'stderr.log').open('w') as e:
  try:rc=subprocess.run(a,cwd=R,stdout=f,stderr=e,timeout=60,preexec_fn=lambda:resource.setrlimit(resource.RLIMIT_CORE,(0,0))).returncode
  except subprocess.TimeoutExpired:rc='timeout'
 w(d/'status.json',{'exit':rc});return rc,d
selection={'mqtt_sn/mqtt_sn_debug.c':['mqttSnDumpPingReq'],'coap/coap_server_observe.c':['coapServerCreateObserver'],'../Common/os_port_none.c':['osSuspendAllTasks','osResumeAllTasks','osGetSystemTime']}
def region(t,n):
 ms=list(re.finditer(r'(?m)^[A-Za-z_][^\n;{}]*\b'+n+r'\s*\([^;{}]*\)\s*\{',t));assert len(ms)==1,(n,len(ms));m=ms[0];b=m.end()-1;depth=0
 for q in re.finditer(r'"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'|/\*[\s\S]*?\*/|//[^\n]*|[{}]',t[b:]):
  if q.group()=='{':depth+=1
  elif q.group()=='}':
   depth-=1
   if not depth:return m.start(),t[m.start():b+q.end()]
 raise AssertionError(n)
base=['gcc','-std=c11','-U__linux__','-U__FreeBSD__','-I'+str(D/'config'),'-I'+str(R.parent/'Common'),'-I'+str(R),'-I'+str(R/'proof/frama-c/config'),'-I'+str(R/'config'),'-I'+str(R.parent/'CycloneCRYPTO'),'-I'+str(R.parent/'CycloneCRYPTO/config'),'-I'+str(R.parent/'CycloneSSL'),'-I'+str(R.parent/'CycloneSSL/config')]
flags=['-Wall','-Wextra','-Werror','-Wno-unused-parameter','-O1','-g','-fno-pie','-no-pie','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all']
pins={str(p):H(p) for p in list(D.rglob('*.c'))+list(D.rglob('*.h'))+[pathlib.Path(__file__).resolve()] if p.is_file()};pins.update({str((R/f).resolve()):H(R/f) for f in selection});w(O/'inputs-before.json',pins);ids={};results={};whole={}
try:
 for variant in ['before','after']:
  cmd=base[:3]+(['-I'+str(D/'before')] if variant=='before' else [])+base[3:];objects=[]
  for f,names in selection.items():
   src=D/'before'/f if variant=='before' and (D/'before'/f).exists() else R/f;stem=f.replace('../','').replace('/','_');rc,d=run(variant+'-deps-'+stem,cmd+['-M','-MT','proof_inputs',str(src)]);assert rc==0
   for item in (d/'stdout.log').read_text().replace('\\\n',' ').split(':',1)[1].split():
    p=pathlib.Path(item);p=p if p.is_absolute() else R/p;pins[str(p.resolve())]=H(p)
   w(O/'inputs-before.json',pins);rc,d=run(variant+'-pp-'+stem,cmd+['-E','-P',str(src)]);assert rc==0;pp=(d/'stdout.log').read_text();first=re.search(r'(?m)^[A-Za-z_][A-Za-z_0-9 *]*\b([A-Za-z_][A-Za-z_0-9]*)\s*\([^;{}]*\)\s*\{',src.read_text());assert first;end=region(pp,first.group(1))[0];pieces=[region(pp,n) for n in names];unit=O/(variant+'-'+stem+'.i');unit.write_text(pp[:end]+'\n'+'\n\n'.join(x[1] for x in sorted(pieces))+'\n');ids[variant+'/'+f]={'source_sha256':H(src),'pp_sha256':H(d/'stdout.log'),'prefix_sha256':hashlib.sha256(pp[:end].encode()).hexdigest(),'extracted_sha256':H(unit),'functions':{n:hashlib.sha256(region(pp,n)[1].encode()).hexdigest() for n in names}}
   rc,d=run(variant+'-whole-tu-'+stem,cmd+flags[:4]+['-fsyntax-only',str(src)]);whole[variant+'/'+f]=rc
   obj=unit.with_suffix('.o');rc,d=run(variant+'-compile-'+stem,cmd+flags+['-c',str(unit),'-o',str(obj)]);assert rc==0;objects.append(str(obj))
  binary=O/(variant+'-binary');rc,d=run(variant+'-link',cmd+flags+objects+[str(D/'regression.c'),'-Wl,--gc-sections','-o',str(binary)]);assert rc==0
  modes=['ping','coap-normal','no-slot','oversized','zero-null'] if variant=='before' else ['ping','ping-normal','coap-normal','no-slot','oversized','zero-null','invalid']
  for mode in modes:
   rc,d=run(variant+'-'+mode,[str(binary),mode]);stdout=(d/'stdout.log').read_text();stderr=(d/'stderr.log').read_text();results[variant+'/'+mode]={'exit':rc,'stdout_sha256':H(d/'stdout.log'),'stderr_sha256':H(d/'stderr.log'),'diagnostic':stderr if rc else ''}
   if variant=='before' and mode in ['ping','oversized']:
    assert rc!=0 and 'AddressSanitizer: heap-buffer-overflow' in stderr,(mode,rc,stderr)
   elif variant=='before' and mode=='zero-null':
    assert rc!=0 and 'null pointer passed as argument 2' in stderr,(mode,rc,stderr)
   else:
    assert rc==0 and 'runtime error:' not in stderr and 'AddressSanitizer' not in stderr,(mode,rc,stderr)
    if mode=='ping':assert stderr=='  ClientId = abc\n'
    elif mode=='ping-normal':assert stderr=='  ClientId = \n  ClientId = \n  ClientId = abc\n  ClientId = a\n  ClientId = \n'
    else:assert not stderr
 w(O/'result.json',{'selected_definitions':5,'identities':ids,'observations':results,'strict_whole_TU_status':whole,'notes':['Actual volatile no-RTOS clock body preserved; real printf/memcpy/memset.','CoAP oversize/nullpositive inputs are outside ordinary parser token<=8 domain; no-slot ignores unused tokens.','PINGREQ exact3-byte non-NUL payload is length-valid. ZeroNULL now avoids memcpy entirely.','Large ping length with first byteNUL tests precision conversion/clamping, not a fully backed huge packet.']});print('PASS bounded PINGREQ and CoAP actual-body regressions')
finally:
 after={p:H(p) for p in pins};w(O/'inputs-after.json',after);w(O/'capture.json',{'count':len(pins),'unchanged':after==pins});assert after==pins
 for p in O.rglob('*'):
  if p.is_file():
   with p.open('rb') as f:os.fsync(f.fileno())
 os.sync()
