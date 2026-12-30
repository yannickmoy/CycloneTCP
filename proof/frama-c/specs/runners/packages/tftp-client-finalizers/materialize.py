import pathlib,json,hashlib,sys,re,shutil,difflib,argparse
sys.dont_write_bytecode=True
from source_span import function_span
p=argparse.ArgumentParser();p.add_argument('--out',type=pathlib.Path,required=True);z=p.parse_args();R=pathlib.Path.cwd();A=z.out.resolve();assert (R/'proof/frama-c/specs') not in A.parents;A.mkdir();H=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();J=lambda p,x:p.write_text(json.dumps(x,indent=2)+'\n')
source_dir=pathlib.Path(__file__).resolve().parents[3]/'contracts/packages/tftp-client-finalizers'
spec={}
for f in sorted(source_dir.glob('*.acsl.in')):
 name=f.name.removesuffix('.acsl.in');text=f.read_text();prefix='function '+name+':\n  contract:\n';assert text.startswith(prefix);spec[name]='/*@'+text[len(prefix):].rstrip('\n')+'*/'
assert set(spec)=={'tftpClientInit','tftpClientCloseConnection','netGetDefaultContext','osAcquireMutex','osReleaseMutex','tftpClientDeinit','tftpClientCloseFile'}

units={
 'tftp/tftp_client.c':(['tftpClientInit','tftpClientCloseFile','tftpClientDeinit'],'tftpClientInit'),
 'tftp/tftp_client_misc.c':(['tftpClientCloseConnection','tftpClientOpenConnection'],'tftpClientOpenConnection'),
 'core/net.c':(['netLock','netUnlock','netGetDefaultContext'],'netGetDefaultSettings'),
 'core/socket.c':(['socketClose'],'socketInit'),
 'Common/os_port_none.c':(['osAcquireMutex','osReleaseMutex'],'osInitKernel')}
def path(rel):return (R.parent if rel.startswith('Common/')else R)/rel
def contract_span(s,fn):
 m=re.search(r'(?m)^\w[^\n]*\b'+fn+r'\s*\(',s);assert m,fn;i=m.start();l=s.rfind('/*@',0,i);e=s.find('*/',l)+2
 return (l,e)if l>=0 and not s[e:i].strip()else(i,i)
def change(s,fn,annotation):
 a,b=contract_span(s,fn);return s[:a]+annotation+'\n'+s[b:]
files=set(units)|{f[:-2]+'.h'for f in units};files.remove('Common/os_port_none.h');files|={'Common/os_port_none.h'}
for view in ['original','candidate','false']:
 for rel in sorted(files):
  f=A/view/rel;f.parent.mkdir(parents=True,exist_ok=True);s=path(rel).read_text()
  if view!='original':
   for fn,annotation in spec.items():
    if re.search(r'(?m)^\w[^\n]*\b'+fn+r'\s*\(',s):
     ann=annotation
     if view=='false' and fn in ['tftpClientDeinit','tftpClientCloseFile']:ann=ann.replace(' behavior ', ' ensures false_post: \\false;\n behavior ',1)
     s=change(s,fn,ann)
  f.write_text(s)
  if rel.endswith('.c'):
   names,first=units[rel];lines=s.splitlines(keepends=True);lo,_=function_span(s,first);prefix=''.join(lines[:lo-1]);a,b=contract_span(prefix+'\nvoid ZZZ(void);','ZZZ') if False else (0,0)
   # Prefix ends before the first function definition; remove its attached contract.
   first_contract_start,_=contract_span(s,first);prefix=s[:first_contract_start]
   chunks=[]
   for fn in names:
    lo,hi=function_span(s,fn);start=sum(map(len,lines[:lo-1]));end=sum(map(len,lines[:hi]));cs,ce=contract_span(s,fn);chunk=s[cs:end];chunks.append((cs,fn,chunk))
   direct=prefix+'\n'.join(x[2]for x in sorted(chunks))+'\n'
   # Close source feature guard retained in the actual prefix.
   if rel.startswith('tftp/'):direct+='\n#endif\n'
   f.with_name(f.stem+'-unit.c').write_text(direct)
   for fn in names:
    orig=path(rel).read_text();ol,oh=function_span(orig,fn);cl,ch=function_span(s,fn);tok=lambda x:re.sub(r'/\*[\s\S]*?\*/|//[^\n]*','',x)
    assert tok(''.join(orig.splitlines(keepends=True)[ol-1:oh]))==tok(''.join(s.splitlines(keepends=True)[cl-1:ch])),fn
(A/'contracts').mkdir()
for fn,s in spec.items():(A/'contracts'/f'{fn}.acsl').write_text(s+'\n')
J(A/'catalog.json',{'scope':'Lane-local candidates; root canonical integration/invalidation pending; not project-wide reuse.','entries':{fn:{'artifact':f'contracts/{fn}.acsl','sha256':H(A/'contracts'/f'{fn}.acsl'),'consumers':{'netGetDefaultContext':['tftpClientInit'],'osAcquireMutex':['netLock'],'osReleaseMutex':['netUnlock'],'tftpClientInit':['proofInit'],'tftpClientDeinit':['proofDeinitClosed'],'tftpClientCloseFile':['proofFileClosed'],'tftpClientCloseConnection':['tftpClientDeinit','tftpClientCloseFile','tftpClientOpenConnection']}[fn],'status':'candidate','reviewed':False,'accepted':False,'certified':False}for fn in spec}})
J(A/'source-lineage.json',{'files':{f:{'path':str(path(f)),'sha256':H(path(f))}for f in sorted(files)},'units':list(units),'selected':{f:x[0]for f,x in units.items()},'contracts':spec,'targets':['tftpClientDeinit','tftpClientCloseFile'],'limitations':['Open CloseConnection candidate admits backend/lifetime inputs not established by its entry clauses; no full API safety claim.','Actual socketClose body retained, transitive network backends declared but not available in extracted proof view.','Accessor candidate removes unsupported pointed-object validity requirement; exact pointer return dependency checked with actual body/From, no public value guarantee.','Actual static default pointer declaration retained; not externalized.']})
patch=''.join(''.join(difflib.unified_diff((A/'original'/f).read_text().splitlines(True),(A/'candidate'/f).read_text().splitlines(True),fromfile='a/'+f,tofile='b/'+f))for f in sorted(files));(A/'candidate.patch').write_text(patch)
shutil.copy2(pathlib.Path(__file__).parent/'baseline-profile/selection.json',A/'selection.json')

for n in ['callers.c','negative.c','native.c','backends.c']:shutil.copy2(pathlib.Path(__file__).parent/n,A/n)
print(A)
