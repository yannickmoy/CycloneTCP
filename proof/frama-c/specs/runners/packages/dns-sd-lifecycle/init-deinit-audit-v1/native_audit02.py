"""Read-only actual native argv/control/runtime audit; no inferred fault widths."""
from pathlib import Path
import argparse,hashlib,json,re
DELEGATES=['netLock','netUnlock','osAcquireMutex','osReleaseMutex']
def h(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def main():
 p=argparse.ArgumentParser();p.add_argument('--native',type=Path,required=True);p.add_argument('--prepare',type=Path,required=True);p.add_argument('--map',type=Path,required=True);p.add_argument('--freeze',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();assert not a.out.exists();plan=json.loads((a.native/'schedule.json').read_text());assert plan==json.loads(a.map.read_text())['plan'] and len(plan)==88
 results={r['name']:r for r in json.loads((a.native/'results.json').read_text())};assert len(results)==88;b=json.loads((a.freeze/'inputs-before.json').read_text());assert b==json.loads((a.freeze/'inputs-after.json').read_text())and json.loads((a.freeze/'freeze.json').read_text())['unchanged'];headers=json.loads((a.native/'headers.json').read_text());assert headers==json.loads((a.prepare/'headers.json').read_text())and len(headers)==16
 positives=[];controls=[];aliases=[];symbols=[];runtime=[]
 for row in plan:
  path=a.native/(row['name']+'.log');status=json.loads(path.with_suffix('.status.json').read_text());assert status=={k:v for k,v in results[row['name']].items()if k not in ['name','reused']};assert results[row['name']]['reused']is False;cmd=json.loads(path.with_suffix('.argv.json').read_text());assert cmd['argv']==row['argv']and cmd['cwd']==row['cwd'];assert h(path)==status['log_sha256']and not status['timeout'];log=path.read_text();role=row['role']
  if role in ['control','alias-observation']:
   record={'name':row['name'],'mode':row['control'],'role':role,'status':status,'log_sha256':h(path)}
   if role=='alias-observation'and status['returncode']==0:
    assert log=='ALIAS_COMPLETED\n';record.update(category='captured ABI overlapping-object execution completed',portable_claim=False);aliases.append(record);continue
   assert status['returncode']not in [0,99,None]and 'CONTROL_RETURNED'not in log
   token={3:'FALSE_EARLY_SUCCESS',9:'FALSE_INIT_RUNNING',10:'FALSE_DEINIT_RETURN',11:'FALSE_MUTEX_MUTATION',12:'UNEXPECTED_CALLBACK'}.get(row['control'])
   if token:
    assert token in log;record.update(category='direct abort callback'if row['control']==12 else 'deliberately false functional assertion',token=token)
   else:
    assert 'AddressSanitizer'in log or 'runtime error:'in log
    diagnostics=[x for x in log.splitlines()if re.search(r'ERROR: AddressSanitizer|runtime error:|READ of size|WRITE of size|The signal is caused|located.*region|freed by|allocated by',x)]
    frames=[]
    for match in re.finditer(r'^\s*#(\d+)\s+.*?\bin (\S+) (.+?):(\d+)(?::\d+)?(?:\s|$)',log,re.M):
     index,fn,file,line=match.groups();source=Path(file);source=source if source.is_absolute()else Path(row['cwd'])/source;line=int(line);item={'index':int(index),'function':fn,'recorded_file':file,'line':line,'file_exists':source.is_file()}
     if source.is_file():
      digest=h(source);resolved=source.resolve();assert str(resolved)in b and b[str(resolved)]==digest,(source,'not captured');item.update(source=str(source),source_sha256=digest,source_line=source.read_text(errors='replace').splitlines()[line-1])
     else:item['scope']='Runtime/sanitizer source location unavailable; no fabricated source hash.'
     frames.append(item)
    trace_start=re.search(r'^\s*#0 ',log,re.M);assert trace_start;trace=log[trace_start.start():].split('\n\n',1)[0];record['first_fault_trace_lines']=trace.splitlines();record['first_fault_frame']=trace.splitlines()[0].strip()
    if row['control']==1:
     access=re.search(r'READ of size (\d+) at (0x[0-9a-f]+)',log);region=re.search(r'(0x[0-9a-f]+) is located 0 bytes after 1-byte region \[(0x[0-9a-f]+),(0x[0-9a-f]+)\)',log);assert access and region
     width=int(access[1]);address=int(access[2],16);reported,base,end=map(lambda x:int(x,16),region.groups());assert width==8 and address==base and end==base+1 and reported==end
     record['numerical_geometry']={'access_offset':0,'access_bytes':8,'allocation_bytes':1,'first_invalid_offset':1,'bytes_outside_allocation':7,'reported_invalid_address':region[1],'access_start':access[2],'qualification':'The reported invalid byte is one past the region; the eight-byte READ starts at offset zero and straddles the boundary.'}
    if row['control']==4:
     binary=re.search(r'\((/[^()\s]+)\+(0x[0-9a-f]+)\)',record['first_fault_frame']);assert binary and 'WRITE memory access' in log;pathlib=Path(binary[1]).resolve();assert str(pathlib) in b and h(pathlib)==b[str(pathlib)]
     record['first_fault_runtime']={'path':str(pathlib),'sha256':b[str(pathlib)],'offset':binary[2],'operation':'WRITE signal','width':'not reported; not inferred','source_line':'not supplied for the libc frame; caller and observer source frames are bound separately'}
    widths=[{'operation':x[0],'bytes':int(x[1])}for x in re.findall(r'\b(READ|WRITE) of size (\d+)',log)];record.update(diagnostics=diagnostics,frames=frames,reported_widths=widths,geometry='Raw allocation-relative diagnostic retained; postprocessing interpretation must quote it exactly. No width inferred for null-member or signal-only faults.',domain='Explicit invalid-memory/helper/separation controls. Mode8 incompatible overlapping types is a separate captured ABI observation; no portable effective-type/lifetime theorem.');assert frames or 'runtime error:'in log
   (aliases if role=='alias-observation'else controls).append(record)
  else:
   assert status['returncode']==0,row['name']
   if role=='compile':assert not log,'No warning exceptions in this profile'
   if role=='positive':assert log=='POSITIVE=34 INIT_CALLS=32 DEINIT_CALLS=28 HELPER_CALLS=2\n';positives.append({'name':row['name'],'cases':34,'init_calls':32,'deinit_calls':28,'direct_mutex_calls':2,'log_sha256':h(path)})
   if role=='runtime':
    assert 'not found'not in log;deps=[Path(x).resolve()for x in re.findall(r'(?:=>[ \t]+|^[ \t]*)(/[^ \t\n]+)',log,re.M)];assert deps
    for dep in deps:assert str(dep)in b and h(dep)==b[str(dep)]
    runtime.append({'name':row['name'],'resolved_dependencies':{str(x):b[str(x)]for x in deps},'log_sha256':h(path),'scope':'Actual linked ldd closure, not every possible dlopen object.'})
   if role=='symbols':
    table={x[2]:x[0]for line in log.splitlines()if len(x:=line.split())==3};assert all(x in table for x in ['dnsSdResponderInit','dnsSdResponderDeinit','__wrap_memset'])
    for fn in DELEGATES:assert fn in table and '__wrap_'+fn in table and table[fn]!=table['__wrap_'+fn]
    assert re.search(r'\bU memset(?:@[^\s]+)?$',log,re.M);symbols.append({'name':row['name'],'real_project_delegates':DELEGATES,'memset':'Unresolved libc/sanitizer binding plus distinct wrapper; actual binary ldd checked, no runtime identity theorem from names.','log_sha256':h(path)})
 assert len(positives)==4 and len(controls)==22 and len(aliases)==2 and len(symbols)==4 and len(runtime)==4
 a.out.mkdir(parents=True);(a.out/'result.json').write_text(json.dumps({'commands':88,'headers':16,'positive':positives,'controls':controls,'alias_observations':aliases,'symbols':symbols,'runtime':runtime,'reviewed':False,'accepted':False,'certified':False},indent=2)+'\n')
if __name__=='__main__':main()
