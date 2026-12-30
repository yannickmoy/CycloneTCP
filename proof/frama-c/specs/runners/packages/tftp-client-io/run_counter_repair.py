"""Actual-source native alias witness and local-counter repair regression; no providers."""
from pathlib import Path
import argparse,json,hashlib,shlex,subprocess,os,time,signal,sys
p=argparse.ArgumentParser();p.add_argument('--run',type=Path,required=True);p.add_argument('--assets',type=Path,required=True);p.add_argument('--repair',type=Path,required=True);p.add_argument('--out',type=Path,required=True);z=p.parse_args();R=Path.cwd();A=z.assets.resolve();B=z.run.resolve();S=z.repair.resolve();O=z.out.resolve();assert not O.exists();O.mkdir();J=lambda p:json.loads(p.read_text());H=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();P=Path(__file__).resolve().parent;sys.path.insert(0,str(R/'proof/frama-c/codebase'));import verify_response_body as v
m=J(A/'source-lineage.json');pr=J(S/'preparation.json');assert all(H(S/k)==h for k,h in pr['files'].items());prof=B/'tftp__tftp_client.c';base=shlex.split((prof/'native-command.txt').read_text());gcc=base[:base.index('-fsyntax-only')];ng=[gcc[0],'-include',str(prof/'config/net_config.h'),'-iquote',str(A/'original'),'-I'+str(A/'original'),'-I'+str(A/'original/Common'),*gcc[1:]];units=[str(A/'original'/f.replace('.c','-unit.c'))for f in m['units']];target=str(A/'original/tftp/tftp_client-unit.c');assert units.count(target)==1
extra={f for d in [A,B,S,P]for f in d.rglob('*')if f.is_file()}|{f for root in ['/opt/frama-c/share/frama-c','/opt/frama-c/share/why3','/home/moy/.opam/default/share/why3']for f in Path(root).rglob('*')if f.is_file()};before=v.inputs(extra);v.write_json(O/'inputs-before.json',before);v.write_json(O/'invocation.json',{'argv':[sys.executable,*sys.argv],'cwd':str(R)});env=dict(os.environ);env.update(ASAN_OPTIONS='detect_leaks=0:abort_on_error=1',UBSAN_OPTIONS='halt_on_error=1:print_stacktrace=1',PYTHONDONTWRITEBYTECODE='1');cmds=[]
def run(name,cmd):
 d=O/name;d.mkdir();v.write_json(d/'argv.json',cmd);(d/'command.txt').write_text(shlex.join(cmd)+'\n');start=time.time();timed=False
 with(d/'command.log').open('w')as f:
  q=subprocess.Popen(cmd,cwd=R,env=env,stdout=f,stderr=subprocess.STDOUT,start_new_session=True)
  try:rc=q.wait(timeout=120)
  except subprocess.TimeoutExpired:timed=True;os.killpg(q.pid,signal.SIGKILL);rc=q.wait()
 rec={'name':name,'argv':cmd,'exit':rc,'timeout':timed,'seconds':time.time()-start};cmds.append(rec);v.write_json(d/'status.json',rec);v.write_json(O/'commands.json',cmds);print(name,rc,flush=True);return rc
flags=['-Wformat=2','-Werror=format','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-O1','-g','-fno-omit-frame-pointer','-fsanitize=address,undefined','-fno-pie','-no-pie','-ffunction-sections','-fdata-sections']
def build(name,fixture,fixed):
 u=[str(S/('repaired-unit.c'if fixed else'original-unit.c'))if x==target else x for x in units];binary=O/name;cmd=ng+flags+[str(S/fixture),str(A/'backends.c'),str(A/'profile_guard.c'),*u,'-Wl,--gc-sections','-o',str(binary)];assert run(name+'-build',cmd)==0;assert run(name+'-nm',['nm',str(binary)])==0;assert run(name+'-ldd',['ldd',str(binary)])==0;return binary
try:
 for fixed in [False,True]:
  name='repaired'if fixed else'original';assert run(name+'-full-syntax',ng+flags+['-fsyntax-only',str(S/(name+'.c'))])==0
  assert run(name+'-full-pp',ng+['-E','-P',str(S/(name+'.c'))])==0
  assert run(name+'-unit-pp',ng+['-E','-P',str(S/(name+'-unit.c'))])==0
  binary=build(name+'-witness','counter-alias-witness.c',fixed);rc=run(name+'-witness-run',[str(binary)])
  if fixed:assert rc==0
  else:
   raw=(O/(name+'-witness-run')/'command.log').read_text();assert rc!=0 and 'stack-buffer-overflow'in raw and 'WRITE of size 1'in raw and 'tftpClientReadFile'in raw
 for name,fixture in [('repaired-alias','counter-alias-regression.c'),('repaired-matrix','repaired-matrix.c')]:
  binary=build(name,fixture,True);assert run(name+'-run',[str(binary)])==0
finally:
 after=v.inputs(extra);v.write_json(O/'inputs-after.json',after);v.write_json(O/'status.json',{'inputs_unchanged':before==after,'commands':len(cmds),'failed_commands':[x['name']for x in cmds if x['exit']!=0],'reviewed':False,'accepted':False,'certified':False});assert before==after
 for f in O.rglob('*'):
  if f.is_file():
   with f.open('rb')as q:os.fsync(q.fileno())
print('Native observations complete; source-bound finite tests, no proof certificate.')
