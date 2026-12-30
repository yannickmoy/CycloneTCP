"""Compile selected actual function bodies, preserve full PP and dependencies, compare old/new.
No network, hardware callback, allocator or logger substitutes. Requires GCC and UBSan.
"""
import argparse,pathlib,subprocess,hashlib,json,re,os,resource,sys
p=argparse.ArgumentParser();p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--reuse',type=pathlib.Path,required=True);a=p.parse_args();D=pathlib.Path(__file__).resolve().parent;R=D.parents[1];out=a.out.resolve();out.mkdir(parents=True,exist_ok=False)
reuse=a.reuse.resolve();reused={}
h=lambda p:hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
selection={
 'igmp/igmp_snooping.c':['igmpSnoopingGetDefaultSettings','igmpSnoopingInit'],
 'igmp/igmp_snooping_misc.c':['igmpSnoopingUpdateStaticFdbEntry','igmpSnoopingGetFloodPorts','igmpSnoopingGetRouterPorts'],
 'igmp/igmp_debug.c':['igmpDumpMembershipQueryV3','igmpGetParamName'],
 'mld/mld_debug.c':['mldDumpQueryV2','mldGetParamName'],
 'igmp/igmp_common.c':['igmpDecodeFloatingPointValue'],
 'mld/mld_common.c':['mldDecodeFloatingPointValue8','mldDecodeFloatingPointValue16'],
 'core/net.c':['netLock','netUnlock'],
 'core/ethernet.c':['macAddrToString'],
 'ipv4/ipv4_multicast.c':['ipv4MapMulticastAddrToMac'],
 'ipv4/ipv4.c':['ipv4AddrToString'],
 'ipv6/ipv6.c':['ipv6AddrToString'],
 '../Common/os_port_none.c':['osAcquireMutex','osReleaseMutex','osSuspendAllTasks','osResumeAllTasks'],
 '../Common/cpu_endian.c':['swapInt16','swapInt32']}
def write(p,obj):p.write_text(json.dumps(obj,indent=2)+'\n')
def run(name,args):
 if (reuse/name/'status.json').exists():
  d=reuse/name;rc=json.loads((d/'status.json').read_text())['exit'];reused[name]={'directory':str(d),'actual_argv':json.loads((d/'argv.json').read_text()),'requested_not_executed':args,'hashes':{str(x):h(x) for x in d.iterdir() if x.is_file()}};return rc,d
 d=out/name;d.mkdir();write(d/'argv.json',args)
 with (d/'stdout.log').open('w') as f,(d/'stderr.log').open('w') as e:
  try:rc=subprocess.run(args,cwd=R,stdout=f,stderr=e,timeout=60,preexec_fn=lambda:resource.setrlimit(resource.RLIMIT_CORE,(0,0))).returncode
  except subprocess.TimeoutExpired:rc='timeout'
 write(d/'status.json',{'exit':rc});return rc,d
pattern=r'(?m)^[A-Za-z_][^\n;{}]*\bNAME\s*\([^;{}]*\)\s*\{'
def region(text,fn):
 ms=list(re.finditer(pattern.replace('NAME',re.escape(fn)),text));assert len(ms)==1,(fn,len(ms));m=ms[0];brace=m.end()-1;depth=0
 for t in re.finditer(r'"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'|/\*[\s\S]*?\*/|//[^\n]*|[{}]',text[brace:]):
  if t.group()=='{':depth+=1
  elif t.group()=='}':
   depth-=1
   if depth==0:return m.start(),brace+t.end(),text[m.start():brace+t.end()]
 raise AssertionError(fn)
inputs={str(p.resolve()):h(p) for p in list(D.rglob('*.c'))+list(D.rglob('*.h'))+[pathlib.Path(__file__)] if p.is_file() and out not in p.parents}
for p,digest in json.loads((reuse/'inputs-after.json').read_text()).items():assert h(p)==digest,p
for p in reuse.rglob('*'):
 if p.is_file():inputs[str(p)]=h(p)
for f in selection:inputs[str((R/f).resolve())]=h(R/f)
write(out/'inputs-before.json',inputs)
base=['gcc','-std=c11','-U__linux__','-U__FreeBSD__','-I'+str(D/'config'),'-I'+str(R.parent/'Common'),'-I'+str(R),'-I'+str(R/'proof/frama-c/config'),'-I'+str(R/'config'),'-I'+str(R.parent/'CycloneCRYPTO'),'-I'+str(R.parent/'CycloneCRYPTO/config'),'-I'+str(R.parent/'CycloneSSL'),'-I'+str(R.parent/'CycloneSSL/config')]
flags=['-Wall','-Wextra','-Werror','-Wno-unused-parameter','-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=undefined','-fno-sanitize-recover=all']
ident={};observations={};whole={}
try:
 for variant in ['before','after']:
  include=['-I'+str(D/'before')] if variant=='before' else []
  cmd=base[:3]+include+base[3:];objects=[]
  for f,fns in selection.items():
   src=D/'before'/f if variant=='before' and (D/'before'/f).exists() else R/f
   stem=f.replace('../','').replace('/','_');rc,d=run(variant+'-deps-'+stem,cmd+['-M','-MT','proof_inputs',str(src)]);assert rc==0,(f,rc)
   deps=(d/'stdout.log').read_text().replace('\\\n',' ').split(':',1)[1].split()
   for dep in deps:
    q=pathlib.Path(dep);q=q if q.is_absolute() else R/q;inputs[str(q.resolve())]=h(q)
   write(out/'inputs-before.json',inputs)
   rc,d=run(variant+'-pp-'+stem,cmd+['-E','-P',str(src)]);assert rc==0,(f,rc);pp=(d/'stdout.log').read_text()
   first=re.search(r'(?m)^[A-Za-z_][A-Za-z_0-9 *]*\b([A-Za-z_][A-Za-z_0-9]*)\s*\([^;{}]*\)\s*\{',src.read_text());assert first,f
   end=region(pp,first.group(1))[0];pieces=[region(pp,fn) for fn in fns];selected=pp[:end]+'\n'+'\n\n'.join(x[2] for x in sorted(pieces))+'\n';unit=out/(variant+'-'+stem+'.i');unit.write_text(selected)
   ident[variant+'/'+f]={'source':str(src.resolve()),'source_sha256':h(src),'full_pp_sha256':h(d/'stdout.log'),'prefix_sha256':hashlib.sha256(pp[:end].encode()).hexdigest(),'selected_sha256':h(unit),'definitions':{fn:hashlib.sha256(region(pp,fn)[2].encode()).hexdigest() for fn in fns}}
   rc,d=run(variant+'-whole-tu-'+stem,cmd+flags[:4]+['-fsyntax-only',str(src)]);whole[variant+'/'+f]=rc
   obj=unit.with_suffix('.o');extra=['-Wno-unused-variable'] if f=='core/net.c' else []
   rc,d=run(variant+'-compile-'+stem,cmd+flags+extra+['-c',str(unit),'-o',str(obj)]);assert rc==0,(f,rc);objects.append(str(obj))
  binary=(reuse if variant=='before' else out)/(variant+'-test');rc,d=run(variant+'-link',cmd+flags+objects+[str(D/'regression.c'),'-Wl,--gc-sections','-o',str(binary)]);assert rc==0,rc
  for mode in ['ports','names','qqic','router-high','fdb-high']:
   rc,d=run(variant+'-'+mode,[str(binary),mode]);stdout=(d/'stdout.log').read_text();stderr=(d/'stderr.log').read_text();observations[variant+'/'+mode]={'exit':rc,'stdout_sha256':h(d/'stdout.log'),'stderr_sha256':h(d/'stderr.log')}
   if variant=='after':
    assert rc==0 and 'runtime error:' not in stderr,(mode,rc,stderr)
    if mode=='ports':assert stderr.splitlines()==['Initializing IGMP snooping switch...']*8
    elif mode!='qqic':assert not stderr
   if mode=='names':assert rc==0 and '8 PASS' in stdout
   if mode=='qqic':
    labels=re.findall(r'CHECK (IGMP|MLD) (\d+) (\d+)',stdout);values=re.findall(r'QQIC = (\d+) \((\d+)s\)',stderr);assert len(labels)==len(values)==1536,(len(labels),len(values));rows=[x+y for x,y in zip(labels,values)];wrong=[]
    for fam,code,resp,printed,delay in rows:
     n=int(code);expected=n if n<128 else ((n&15)|16)<<(((n>>4)&7)+3)
     if int(printed)!=n or int(delay)!=expected:wrong.append([fam,n,int(resp),int(delay),expected])
    observations[variant+'/'+mode]['mismatches']=wrong
    assert bool(wrong)==(variant=='before'),len(wrong)
   if variant=='before' and mode=='ports':assert rc==-6 and 'ERROR_INVALID_PARAMETER' in stderr
   if variant=='before' and mode in ['router-high','fdb-high']:assert rc!=0 and 'shift exponent 32' in stderr
 for fam in ['igmp','mld']:
  s=(R/f'{fam}/{fam}_debug.c').read_text();body=region(s,fam+'GetParamName')[2];assert '   size_t i;' in body and '   uint_t i;' not in body
 write(out/'reused-stages.json',reused)
 write(out/'result.json',{'observations':observations,'identities':ident,'whole_TU_strict_status':whole,'selected_definition_count':sum(map(len,selection.values())),'scope':'Finite actual-body UBSan tests with real libc and no-RTOS. DEBUG enabled. Before port controls reject/trigger UB; after checks require no stderr. Name index type source check plus finite behavior only; no huge-list runtime proof. No source-bound historical proof reused.'})
 print('PASS actual before/after regressions',flush=True)
finally:
 after={p:h(p) for p in inputs};write(out/'inputs-after.json',after);write(out/'capture.json',{'unchanged':after==inputs,'count':len(inputs)});assert after==inputs
 for p in out.rglob('*'):
  if p.is_file():
   with p.open('rb') as f:os.fsync(f.fileno())
 os.sync()
