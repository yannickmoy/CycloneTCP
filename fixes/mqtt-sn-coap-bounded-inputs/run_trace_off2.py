import pathlib,json,subprocess,re,hashlib,os,resource
D=pathlib.Path(__file__).resolve().parent;R=D.parents[1];OLD=D/'trace-off-run';O=D/'trace-off-run2';O.mkdir(exist_ok=False);H=lambda p:hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
def w(p,o):p.write_text(json.dumps(o,indent=2)+'\n')
def run(n,a):
 if (OLD/n/'status.json').is_file():
  assert json.loads((OLD/n/'status.json').read_text())['exit']==0;return OLD/n
 d=O/n;d.mkdir();w(d/'argv.json',a)
 with (d/'stdout.log').open('w') as f,(d/'stderr.log').open('w') as e:rc=subprocess.run(a,cwd=R,stdout=f,stderr=e,timeout=60,preexec_fn=lambda:resource.setrlimit(resource.RLIMIT_CORE,(0,0))).returncode
 w(d/'status.json',{'exit':rc});assert rc==0,(n,rc);return d
pins={str(p):H(p) for p in [pathlib.Path(__file__),D/'regression_trace_off.c',D/'trace-off/net_config.h',D/'config/net_config.h',D/'before/mqtt_sn/mqtt_sn_debug.c',R/'mqtt_sn/mqtt_sn_debug.c']};pins.update({str(p):H(p) for p in OLD.rglob('*') if p.is_file()});w(O/'inputs-before.json',pins);ids={}
try:
 for variant in ['before','after']:
  old= D/'run-1'/(variant+'-pp-mqtt_sn_mqtt_sn_debug.c')/'argv.json';args=json.loads(old.read_text());args=[x.replace('-I'+str(D/'config'),'-I'+str(D/'trace-off')) for x in args];dep=args[:-3]+['-M','-MT','proof_inputs',args[-1]];d=run(variant+'-deps',dep)
  for item in (d/'stdout.log').read_text().replace('\\\n',' ').split(':',1)[1].split():
   p=pathlib.Path(item);p=p if p.is_absolute() else R/p;pins[str(p.resolve())]=H(p)
  w(O/'inputs-before.json',pins);d=run(variant+'-pp',args);pp=(d/'stdout.log').read_text();signature=r'(?m)^error_t mqttSnDumpPingReq\([^;{}]*\)\s*\{[^{}]*\}';m=re.search(signature,pp);assert m and 'return NO_ERROR;' in m.group();first=re.search(r'(?m)^error_t mqttSnDumpMessage\([^;{}]*\)\s*\{',pp);assert first;unit=O/(variant+'.i');unit.write_text(pp[:first.start()]+'\n'+m.group()+'\n');ids[variant]={'pp_sha256':H(d/'stdout.log'),'function_sha256':hashlib.sha256(m.group().encode()).hexdigest(),'source_sha256':H(args[-1])}
  binary=O/(variant+'-binary');cmd=args[:-3]+['-Wall','-Wextra','-Werror','-Wno-unused-parameter','-O1','-g','-fno-pie','-no-pie','-fsanitize=address,undefined','-fno-sanitize-recover=all',str(unit),str(D/'regression_trace_off.c'),'-o',str(binary)];run(variant+'-build',cmd);d=run(variant+'-execute',[str(binary)]);assert (d/'stderr.log').read_bytes()==b'' and (d/'stdout.log').read_text()=='TRACE_OFF unused_pointer2 PASS\n'
 w(O/'result.json',{'identity':ids,'trace_off_calls_per_variant':2,'null_with_zero_and_SIZE_MAX_preserved':True});print('PASS trace-off actual before/after unused pointers')
finally:
 after={p:H(p) for p in pins};w(O/'inputs-after.json',after);w(O/'capture.json',{'count':len(pins),'unchanged':after==pins});assert after==pins
 for p in O.rglob('*'):
  if p.is_file():
   with p.open('rb') as f:os.fsync(f.fileno())
 os.sync()
