"""Read-only actual native schedule, header/runtime binding and raw fault attribution."""
from pathlib import Path
import argparse,hashlib,json,re
DELEGATES=['mdnsCreateMessage','mdnsSendMessage','mdnsDeleteMessage','netBufferFree','netBufferSetLength','udpSendBuffer','dnsSdResponderSendGoodbye','netLock','netUnlock','osAcquireMutex','osReleaseMutex']
TOKENS={9:'EXCLUDED_IP_DATAGRAM',10:'EXCLUDED_IP_DATAGRAM',11:'FALSE_PROPAGATES_GOODBYE_ERROR',12:'FALSE_NO_EMPTY_TRAILING_ITEM',13:'FALSE_STATE_PRESERVATION',14:'FALSE_FULL_SLOT_ERASURE'}
EXPECT='POSITIVE=845 REGISTER_MATRIX=810 UNREGISTER_MATRIX=30 EARLY=9 ALIASES=3 SPARSE=2 REJECTED_GOODBYE=420 RECORDS=560\n'
def h(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def fault(log,row,b):
 lines=log.splitlines();diagnostics=[x for x in lines if re.search(r'ERROR: AddressSanitizer|runtime error:|READ of size|WRITE of size|The signal is caused|located.*region|freed by|allocated by|overlap',x)];assert diagnostics
 frames=[]
 for match in re.finditer(r'^\s*#(\d+)\s+.*?\bin (\S+) (.+?):(\d+)(?::\d+)?(?:\s|$)',log,re.M):
  index,fn,file,line=match.groups();source=Path(file);source=source if source.is_absolute()else Path(row['cwd'])/source;line=int(line);item={'index':int(index),'function':fn,'recorded_file':file,'line':line,'file_exists':source.is_file()}
  if source.is_file():
   source=source.resolve();digest=h(source);assert str(source)in b and b[str(source)]==digest,(source,'not captured');item.update(source=str(source),source_sha256=digest,source_line=source.read_text(errors='replace').splitlines()[line-1])
  else:item['scope']='Unavailable sanitizer/runtime source; no fabricated hash.'
  frames.append(item)
 starts=list(re.finditer(r'^\s*#0 ',log,re.M));trace=log[starts[0].start():].split('\n\n',1)[0].splitlines()if starts else[];assert trace or 'runtime error:'in log
 access=[{'operation':op,'width':int(width),'address':int(address,16)}for op,width,address in re.findall(r'\b(READ|WRITE) of size (\d+) at (0x[0-9a-f]+)',log)]
 regions=[]
 for match in re.finditer(r'(0x[0-9a-f]+) is located ([^\n]*?) (\d+)-byte region \[(0x[0-9a-f]+),(0x[0-9a-f]+)\)',log):
  address,description,size,base,end=match.groups();address,base,end=map(lambda x:int(x,16),(address,base,end));size=int(size);assert end-base==size;regions.append({'reported_address':address,'description':description,'allocation_bytes':size,'base':base,'end':end,'reported_offset':address-base,'accesses':[dict(x,offset=x['address']-base,bytes_outside=x['width']-max(0,min(x['address']+x['width'],end)-max(x['address'],base)),distance_past_end=max(0,x['address']-end),distance_before_base=max(0,base-(x['address']+x['width'])))for x in access]})
 category=next((x for x in ['strcpy-param-overlap','memcpy-param-overlap','heap-use-after-free','heap-buffer-overflow','SEGV']if x in log),'UBSan runtime diagnostic')
 return {'category':category,'diagnostics':diagnostics,'frames':frames,'first_fault_trace_lines':trace,'first_fault_frame':trace[0].strip()if trace else None,'reported_accesses':access,'allocation_geometry':regions,'geometry_qualification':'bytes_outside is the number of accessed bytes outside the spatial region, excluding any intervening gap. A use-after-free is temporally invalid even when spatial bytes_outside is zero.','width_qualification':'Only printed access widths are recorded; no width inferred for null-member/signal-only faults.','domain':'Finite invalid-storage/library controls. The candidate has guarded prefix requirements but deliberately incomplete deeper strcpy/memcpy/metadata/Goodbye obligations; do not call every case excluded by its entry requirements. UAF is outside live-storage validity. No network reachability claim.'}
def main():
 p=argparse.ArgumentParser();p.add_argument('--native',type=Path,required=True);p.add_argument('--prepare',type=Path,required=True);p.add_argument('--map',type=Path,required=True);p.add_argument('--freeze',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();assert not a.out.exists();plan=json.loads((a.native/'schedule.json').read_text());assert plan==json.loads(a.map.read_text())['plan']and len(plan)==302;results={r['name']:r for r in json.loads((a.native/'results.json').read_text())};assert len(results)==len(plan)
 b=json.loads((a.freeze/'inputs-before.json').read_text());assert b==json.loads((a.freeze/'inputs-after.json').read_text())and json.loads((a.freeze/'freeze.json').read_text())['unchanged'];headers=json.loads((a.native/'headers.json').read_text());assert headers==json.loads((a.prepare/'headers.json').read_text())and len(headers)==84;warnings=json.loads((a.prepare/'warning-policy.json').read_text())
 positives=[];controls=[];resources=[];symbols=[];runtime=[]
 for row in plan:
  path=a.native/(row['name']+'.log');status=json.loads(path.with_suffix('.status.json').read_text());assert status=={k:v for k,v in results[row['name']].items()if k!='name'};command=json.loads(path.with_suffix('.argv.json').read_text());assert command['argv']==row['argv']and command['cwd']==row['cwd'];assert h(path)==status['log_sha256']and not status['timeout'];log=path.read_text();role=row['role']
  if role=='control':
   assert status['returncode']not in [0,99,None]and 'CONTROL_RETURNED'not in log;mode=row['control'];record={'name':row['name'],'mode':mode,'status':status,'log_sha256':h(path)}
   if mode in TOKENS:
    assert TOKENS[mode]in log;record.update(token=TOKENS[mode],category='reached/direct abort-only IP boundary'if mode in [9,10]else'deliberately false functional assertion')
   else:record.update(fault(log,row,b))
   controls.append(record)
  else:
   assert status['returncode']==0,row['name']
   if role=='compile':assert log==warnings.get(row['key'],''),row['name']
   if role=='positive':assert log==EXPECT;positives.append({'name':row['name'],'log_sha256':h(path),'matrix_register':810,'matrix_unregister':30,'positive_with_observers':845,'additional_early':9,'legitimate_character_aliases':3,'poisoned_sparse_or_readonly_context':2,'ignored_formatter_failures':420,'independently_decoded_goodbye_records':560})
   if role=='resource':
    m=re.fullmatch(r'LIMIT=33554432 RETAINED=([1-9][0-9]*) REGISTER=([01]) UNREGISTER=([01]) IGNORED_OUT_OF_RESOURCES=1\n',log);assert m and int(m[1])<32768 and int(m[2])+int(m[3])==1;resources.append({'name':row['name'],'retained':int(m[1]),'register':int(m[2]),'unregister':int(m[3]),'limit':33554432,'log_sha256':h(path),'scope':'Actual libc failure under child address-space limit; selected context.interface NULL remains unused after allocation failure. Target continues its actual writes and returns NO_ERROR. Environment-specific, no resource theorem.'})
   if role=='runtime':
    assert 'not found'not in log;deps=[Path(x).resolve()for x in re.findall(r'(?:=>[ \t]+|^[ \t]*)(/[^ \t\n]+)',log,re.M)];assert deps
    for dep in deps:assert str(dep)in b and h(dep)==b[str(dep)]
    runtime.append({'name':row['name'],'log_sha256':h(path),'resolved_dependencies':{str(x):b[str(x)]for x in deps},'scope':'Actual ldd reported dependency set, not unreported dlopen objects.'})
   if role=='symbols':
    table={x[2]:x[0]for line in log.splitlines()if len(x:=line.split())==3};assert all(x in table for x in ['dnsSdResponderRegisterService','dnsSdResponderUnregisterService','dnsSdResponderStartProbing'])
    for fn in DELEGATES:assert fn in table and '__wrap_'+fn in table and table[fn]!=table['__wrap_'+fn]
    assert '__wrap_ipSendDatagram'in table and 'ipSendDatagram'not in table;symbols.append({'name':row['name'],'real_delegates':DELEGATES,'abort_only':'ipSendDatagram','log_sha256':h(path),'scope':'Exact typed cross-TU delegation. Same-TU StartProbing is actual unwrapped body; no inferred wrapper interposition or libc identity theorem.'})
 assert len(positives)==4 and len(controls)==30 and len(resources)==4 and len(symbols)==4 and len(runtime)==4
 a.out.mkdir(parents=True);(a.out/'result.json').write_text(json.dumps({'commands':len(plan),'headers':len(headers),'input_capture_count':len(b),'positive':positives,'controls':controls,'resources':resources,'symbols':symbols,'runtime':runtime,'reviewed':False,'accepted':False,'certified':False},indent=2)+'\n')
if __name__=='__main__':main()
