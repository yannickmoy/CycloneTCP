#!/usr/bin/env python3
"""Finite real-body callback/lock/clock checks, with explicit abort-only exclusions."""
from pathlib import Path
import argparse,hashlib,json,os,re,shlex,subprocess,time
HERE=Path(__file__).resolve().parent
WRAPS=['netLock','netUnlock','osGetSystemTime','dnsSdResponderChangeInstanceName','dnsSdResponderSendProbe','dnsSdResponderSendAnnouncement','netGenerateRandRange']
UNITS=['dns_sd/dns_sd_responder_misc.c','dns_sd/dns_sd_responder.c','core/net.c','../Common/os_port_none.c']
EXPECT='POSITIVE 35; MATRIX 32; READONLY 1; SERVICE_FREE 1; TICK_TIE_BREAK 1\n'
def h(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def save(p,x):
 with p.open('x') as f:json.dump(x,f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
def command(argv,cwd,out,env=None):
 save(out.with_suffix('.argv.json'),{'argv':argv,'cwd':str(cwd),'environment_overrides':env or {}});t=time.monotonic()
 with out.open('xb') as f:
  try:r=subprocess.run(argv,cwd=cwd,stdout=f,stderr=subprocess.STDOUT,env={**os.environ,**(env or {})},timeout=90);s={'returncode':r.returncode,'timeout':False}
  except subprocess.TimeoutExpired:s={'returncode':None,'timeout':True}
 s.update(elapsed=time.monotonic()-t,log_sha256=h(out));save(out.with_suffix('.status.json'),s);return s

def main():
 p=argparse.ArgumentParser();p.add_argument('--original',type=Path,required=True);p.add_argument('--candidate',type=Path,required=True);p.add_argument('--baseline-root',type=Path,required=True);p.add_argument('--native-command',type=Path,required=True);p.add_argument('--fixture',type=Path,default=HERE/'native.c');p.add_argument('--out',type=Path,required=True);p.add_argument('--prepare-only',action='store_true');p.add_argument('--header-manifest',type=Path);p.add_argument('--plan-only',action='store_true');a=p.parse_args()
 assert a.plan_only or (not a.out.exists() and 'specs' not in a.out.parts)
 old=shlex.split(a.native_command.read_text());common=old[1:old.index('-fsyntax-only')]
 def flags(root,mode):
  out=[]
  for token in common:
   if token.startswith('-I'):
    value=token[2:];path=Path(value) if Path(value).is_absolute() else a.baseline_root/value
    try:out.append('-I'+str(root.parent/path.relative_to(a.baseline_root.parent)))
    except ValueError:out.append(token)
   else:out.append(token)
  out+=['-O1','-g','-fno-omit-frame-pointer','-ffunction-sections','-fdata-sections','-Wall','-Wextra','-Werror','-Wno-unused-parameter']
  if mode=='san':out+=['-fsanitize=address,undefined','-fno-sanitize-recover=all','-fno-pie']
  return out
 rows=[];sets={};expected_headers=json.loads(a.header_manifest.read_text()) if a.header_manifest else None
 def add(name,argv,cwd,role,**extra):rows.append(dict(name=name,argv=argv,cwd=str(cwd),role=role,**extra))
 for version,root in [('original',a.original),('candidate',a.candidate)]:
  for mode in ['plain','san']:
   stem=version+'-'+mode;ff=flags(root,mode);sources=[str((root/x).resolve()) for x in UNITS]+[str(a.fixture.resolve())];objects=[]
   for i,source in enumerate(sources):
    key=stem+'-'+str(i);sets[key]=source
    add('M-before-'+key,['gcc',*ff,'-M','-MT','fixture',source],root,'dependency',key=key)
    if a.prepare_only:
     add('strict-'+key,['gcc',*ff,'-fsyntax-only',source],root,'strict')
     add('preprocess-'+key,['gcc',*ff,'-E','-P',source],root,'preprocess',key=key)
    else:
     obj=a.out/(key+'.o');objects.append(str(obj));add('compile-'+key,['gcc',*ff,'-c',source,'-o',str(obj)],root,'compile')
   if not a.prepare_only:
    binary=a.out/stem;ld=['gcc',*ff,*objects,'-Wl,--gc-sections',*[f'-Wl,--wrap={x}' for x in WRAPS],'-o',str(binary)]
    if mode=='san':ld+=['-no-pie']
    add('link-'+stem,ld,root,'link');add('symbols-'+stem,['nm','-C',str(binary)],root,'symbols');add('positive-'+stem,[str(binary),'0'],root,'positive')
    if mode=='san':
     for n in range(1,14):add('control-'+stem+'-'+str(n),[str(binary),str(n)],root,'control',control=n)
   for i,source in enumerate(sources):
    key=stem+'-'+str(i);add('M-after-'+key,['gcc',*ff,'-M','-MT','fixture',source],root,'dependency',key=key)
 if a.plan_only:print(json.dumps(rows,indent=2));return
 a.out.mkdir(parents=True);save(a.out/'schedule.json',rows);headers={};results=[];env={'ASAN_OPTIONS':'detect_leaks=0:abort_on_error=1:symbolize=1','UBSAN_OPTIONS':'halt_on_error=1:print_stacktrace=1'}
 for row in rows:
  path=a.out/(row['name']+'.log');status=command(row['argv'],Path(row['cwd']),path,env if row['role'] in ('positive','control') else None);results.append({'name':row['name'],**status})
  if row['role']=='control':
   text=path.read_text(errors='replace');n=row['control'];assert status['returncode'] not in (0,99,None) and not status['timeout'] and 'CONTROL_RETURNED' not in text
   token={6:'Assertion',7:'EXCLUDED_PROBE',8:'EXCLUDED_PROBE',9:'EXCLUDED_ANNOUNCEMENT',10:'EXCLUDED_CHANGE_NAME',11:'EXCLUDED_RANDOM_CALL'}.get(n)
   if token:assert token.lower() in text.lower(),row['name']
   else:assert 'AddressSanitizer' in text or 'runtime error:' in text,row['name']
  else:
   assert status['returncode']==0 and not status['timeout'],row['name']
   if row['role']=='positive':assert path.read_text()==EXPECT,row['name']
   if row['role']=='dependency':
    names=shlex.split(path.read_text().replace('\\\n',' ').split(':',1)[1]);deps={str((Path(row['cwd'])/x).resolve()):h((Path(row['cwd'])/x).resolve()) for x in names};key=row['key']
    if key in headers:assert headers[key]==deps
    else:headers[key]=deps
    if expected_headers:assert deps==expected_headers[key],key
 save(a.out/'headers.json',headers);save(a.out/'results.json',results)
 print(json.dumps({'commands':len(rows),'headers':len(headers),'prepare_only':a.prepare_only,'positive_programs':sum(r['role']=='positive' for r in rows),'controls':sum(r['role']=='control' for r in rows)}))
if __name__=='__main__':main()
