"""Finite actual-body lifecycle checks; real libc and no-RTOS helpers with typed observers."""
from pathlib import Path
import argparse,hashlib,json,os,re,shlex,subprocess,time
HERE=Path(__file__).resolve().parent
WRAPS=['netLock','netUnlock','osAcquireMutex','osReleaseMutex']
UNITS=['dns_sd/dns_sd_responder.c','core/net.c','../Common/os_port_none.c']
WARN={}
EXPECT='POSITIVE=78 START=39 STOP=39 LOCK=76 UNLOCK=76 STATE_CHECKS=112 DIRECT_MUTEX=2\n'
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
 p=argparse.ArgumentParser();p.add_argument('--reuse-preparation',type=Path);p.add_argument('--reuse-freeze',type=Path);p.add_argument('--runtime-before',type=Path);p.add_argument('--original',type=Path,required=True);p.add_argument('--candidate',type=Path,required=True);p.add_argument('--baseline-root',type=Path,required=True);p.add_argument('--native-command',type=Path,required=True);p.add_argument('--fixture',type=Path,required=True);p.add_argument('--out',type=Path,required=True);p.add_argument('--prepare-only',action='store_true');p.add_argument('--header-manifest',type=Path);p.add_argument('--warning-manifest',type=Path);p.add_argument('--plan-only',action='store_true');a=p.parse_args();assert a.plan_only or (not a.out.exists() and 'specs' not in a.out.parts)
 old=shlex.split(a.native_command.read_text());common=old[1:old.index('-fsyntax-only')]
 def flags(root,mode):
  out=[]
  for token in common:
   if token.startswith('-I'):
    value=token[2:];path=Path(value) if Path(value).is_absolute() else a.baseline_root/value
    try:out.append('-I'+str(root.parent/path.relative_to(a.baseline_root.parent)))
    except ValueError:out.append(token)
   else:out.append(token)
  out+=['-O1','-g','-fno-omit-frame-pointer','-fno-builtin-memset','-ffunction-sections','-fdata-sections','-Wall','-Wextra','-Werror','-Wno-unused-parameter']
  if mode=='san':out+=['-fsanitize=address,undefined','-fno-sanitize-recover=all','-fno-pie']
  return out
 rows=[];expected_headers=json.loads(a.header_manifest.read_text()) if a.header_manifest else None;expected_warnings=json.loads(a.warning_manifest.read_text()) if a.warning_manifest else None
 def add(name,argv,cwd,role,**extra):rows.append(dict(name=name,argv=argv,cwd=str(cwd),role=role,**extra))
 for version,root in [('original',a.original),('candidate',a.candidate)]:
  for mode in ['plain','san']:
   stem=version+'-'+mode;ff=flags(root,mode);sources=[str(root/x) for x in UNITS]+[str(a.fixture.resolve())];objects=[]
   for i,source in enumerate(sources):
    key=stem+'-'+str(i);unit=UNITS[i] if i<len(UNITS) else 'fixture';allow=['-Wno-error=sign-compare'] if unit in WARN else []
    add('M-before-'+key,['gcc',*ff,'-M','-MT','fixture',source],root,'dependency',key=key)
    if a.prepare_only:
     add('strict-original-'+key,['gcc',*ff,'-fsyntax-only',source],root,'strict-original',key=key,unit=unit)
     if allow:add('strict-allowed-'+key,['gcc',*ff,*allow,'-fsyntax-only',source],root,'strict-allowed',key=key,unit=unit)
     add('preprocess-'+key,['gcc',*ff,'-E','-P',source],root,'preprocess',key=key)
    else:
     obj=a.out/(key+'.o');objects.append(str(obj));add('compile-'+key,['gcc',*ff,*allow,'-c',source,'-o',str(obj)],root,'compile',key=key,unit=unit)
   if not a.prepare_only:
    binary=a.out/stem;ld=['gcc',*ff,*objects,'-Wl,--gc-sections',*[f'-Wl,--wrap={x}' for x in WRAPS],'-o',str(binary)]
    if mode=='san':ld+=['-no-pie']
    add('link-'+stem,ld,root,'link');add('runtime-'+stem,['ldd',str(binary)],root,'runtime');add('symbols-'+stem,['nm','-C',str(binary)],root,'symbols');add('positive-'+stem,[str(binary),'0'],root,'positive')
    if mode=='san':
     for n in range(1,12):
      for target in ([0] if n==10 else [0,1]):add('control-'+stem+'-'+str(n)+'-'+str(target),[str(binary),str(n),str(target)],root,'alias-observation' if n==11 else 'control',control=n,target=target)
   for i,source in enumerate(sources):
    key=stem+'-'+str(i);add('M-after-'+key,['gcc',*ff,'-M','-MT','fixture',source],root,'dependency',key=key)
 if a.plan_only:print(json.dumps(rows,indent=2));return
 reuse={};reuse_records=[]
 if a.reuse_preparation:
  assert a.prepare_only and a.reuse_freeze
  before=json.loads((a.reuse_freeze/'inputs-before.json').read_text());after=json.loads((a.reuse_freeze/'inputs-after.json').read_text());assert before==after and json.loads((a.reuse_freeze/'freeze.json').read_text())['unchanged']
  for name,digest in before.items():assert h(name)==digest,name
  for row in rows:
   old=a.reuse_preparation/(row['name']+'.log');ap=old.with_suffix('.argv.json');sp=old.with_suffix('.status.json')
   if old.exists() and ap.exists() and sp.exists():
    previous=json.loads(ap.read_text());status=json.loads(sp.read_text())
    if previous['argv']==row['argv'] and previous['cwd']==row['cwd'] and status['returncode']==0 and not status['timeout']:
     assert row.get('unit')!='fixture' and row['role'] in ('dependency','strict-original','preprocess')
     assert h(old)==status['log_sha256'];reuse[row['name']]=(old,status)
     reuse_records.append({'name':row['name'],'log':str(old),'log_sha256':h(old),'argv_sha256':h(ap),'status_sha256':h(sp)})
 a.out.mkdir(parents=True);save(a.out/'reused.json',reuse_records);save(a.out/'schedule.json',rows);headers={};warnings={};results=[];env={'ASAN_OPTIONS':'detect_leaks=0:abort_on_error=1:symbolize=1','UBSAN_OPTIONS':'halt_on_error=1:print_stacktrace=1'}
 for row in rows:
  if row['name'] in reuse:path,status=reuse[row['name']]
  else:
   path=a.out/(row['name']+'.log');status=command(row['argv'],Path(row['cwd']),path,env if row['role'] in ('positive','control','alias-observation') else None)
  results.append({'name':row['name'],'reused':row['name'] in reuse,**status});text=path.read_text(errors='replace')
  if row['role']=='strict-original' and row['unit'] in WARN:
   assert status['returncode']==1 and not status['timeout'];assert text.count('error:')==1 and text.count('[-Werror=sign-compare]')==1 and WARN[row['unit']] in text and 'comparison of integer expressions of different signedness' in text,row['name'];warnings[row['key']]=text.replace('error:','warning:').replace('[-Werror=sign-compare]','[-Wsign-compare]').replace('cc1: all warnings being treated as errors\n','');continue
  if row['role']=='alias-observation':
   assert not status['timeout'] and status['returncode'] is not None
   assert (status['returncode']==0 and re.fullmatch(r'ALIAS_RUNNING target='+str(row['target'])+r' value=-?[0-9]+\n',text)) or (status['returncode'] not in (0,99) and ('AddressSanitizer' in text or 'runtime error:' in text)),row['name']
   continue
  if row['role']=='control':
   assert status['returncode'] not in (0,99,None) and not status['timeout'] and 'CONTROL_RETURNED' not in text
   token={6:'FALSE_NULL_SUCCESS',7:'FALSE_RUNNING',8:'FALSE_STATE',9:'FALSE_FRAME',10:'FALSE_MUTEX_MUTATION'}.get(row['control'])
   if token:assert token in text,row['name']
   else:assert 'AddressSanitizer' in text or 'runtime error:' in text,row['name']
  else:
   assert status['returncode']==0 and not status['timeout'],row['name']
   if row['role']=='runtime':
    assert a.runtime_before and a.runtime_before.is_file() and 'not found' not in text;before=json.loads(a.runtime_before.read_text());paths=[Path(x).resolve() for x in re.findall(r'(?:=>[ \t]+|^[ \t]*)(/[^ \t\n]+)',text,re.M)];assert paths
    for dependency in paths:assert str(dependency) in before and h(dependency)==before[str(dependency)],str(dependency)
   if row['role']=='positive':assert text==EXPECT,(row['name'],text)
   if row['role']=='resource':assert re.fullmatch(r'LIMIT=33554432 RETAINED=[1-9][0-9]* SPARSE_PREFIX_FAILURE=1\n',text),text
   if row['role']=='strict-allowed':assert text==warnings[row['key']],row['name']
   if row['role']=='compile':
    expected=(expected_warnings or {}).get(row['key'],'');assert text==expected,row['name']
   if row['role']=='strict-original':assert text=='',row['name']
   if row['role']=='dependency':
    names=shlex.split(text.replace('\\\n',' ').split(':',1)[1]);deps={str((Path(row['cwd'])/x).resolve()):h((Path(row['cwd'])/x).resolve()) for x in names};key=row['key']
    if key in headers:assert headers[key]==deps
    else:headers[key]=deps
    if expected_headers:assert deps==expected_headers[key],key
 save(a.out/'headers.json',headers);save(a.out/'warning-policy.json',warnings);save(a.out/'results.json',results)
 print(json.dumps({'commands':len(rows),'headers':len(headers),'prepare_only':a.prepare_only,'positive_programs':sum(r['role']=='positive' for r in rows),'controls':sum(r['role']=='control' for r in rows),'alias_observations':sum(r['role']=='alias-observation' for r in rows)}))
if __name__=='__main__':main()
