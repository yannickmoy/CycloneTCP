"""Read-only source-bound native argv, capture, output and first-fault audit."""
from pathlib import Path
import argparse,collections,hashlib,importlib.util,json,re
def h(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def load(path):return json.loads(Path(path).read_text())
def main():
 p=argparse.ArgumentParser();p.add_argument('--map',type=Path,required=True);p.add_argument('--native',type=Path,required=True);p.add_argument('--capture',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();assert not a.out.exists();mapping=load(a.map);argv=mapping['inner_argv'];driver=Path(argv[2]);spec=importlib.util.spec_from_file_location('bound_native_driver',driver);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
 def opt(name):return Path(argv[argv.index(name)+1])
 ns=argparse.Namespace(original=opt('--original'),candidate=opt('--candidate'),native_command=opt('--native-command'),fixture=opt('--fixture'),out=opt('--out'),prepare_only=False);assert ns.out==a.native
 planned=m.plan(ns);assert len(planned)==140 and mapping['planned_commands']==planned==load(a.native/'schedule.json')
 assert load(a.capture/'status.json')['exit']==0 and load(a.capture/'freeze.json')['unchanged'] is True
 captured=load(a.capture/'inputs-before.json');assert captured==load(a.capture/'inputs-after.json')
 headers=load(a.native/'headers.json');assert headers['before']==headers['after'] and len(headers['before'])==24
 prepared=load(opt('--headers'));assert prepared==headers
 for dependencies in headers['before'].values():
  for path,digest in dependencies.items():assert captured.get(path)==digest and h(path)==digest
 results=load(a.native/'result.json');assert results['commands']==140 and results['reused_commands']==0
 positives=[];controls=[];runtime=[];raw_status=[];roles=collections.Counter();fixture=ns.fixture.read_text();source_inputs={}
 for root in [ns.original,ns.candidate]:
  for name in m.UNITS:
   path=(root/name).resolve();source_inputs[str(path)]=h(path);assert captured[str(path)]==h(path)
 assert captured[str(ns.fixture.resolve())]==h(ns.fixture)
 for row in planned:
  name=row['name'];assert load(a.native/(name+'.argv.json'))==row;status=load(a.native/(name+'.status.json'));log=a.native/(name+'.log');assert status['log_sha256']==h(log);text=log.read_text(errors='replace');roles[row['role']]+=1;raw_status.append({'name':name,**status})
  if row['role']=='control':
   mode=row['mode'];assert status['returncode']not in (0,99) and 'CONTROL_RETURNED' not in text
   if mode in m.FALSE:
    assert m.FALSE[mode] in text and 'Assertion' in text;category='deliberately-false-observer-assertion'
   else:
    asan=re.search(r'ERROR: AddressSanitizer: ([^\s]+)',text);ubsan=re.search(r'^(.+?):(\d+):(\d+): runtime error: (.+)$',text,re.M)
    assert asan or ubsan
    summary=re.search(r'^SUMMARY: AddressSanitizer: ([^\s]+)',text,re.M)
    category=summary[1] if summary else (asan[1] if asan else 'UBSan: '+ubsan[4])
   accesses=[{'operation':x[0],'width':int(x[1]),'address':x[2]} for x in re.findall(r'\b(READ|WRITE) of size (\d+) at (0x[0-9a-f]+)',text)]
   regions=[]
   pattern=r'(0x[0-9a-f]+) is located (\d+) bytes (after|before|inside of) (\d+)-byte region \[(0x[0-9a-f]+),(0x[0-9a-f]+)\)'
   for match in re.finditer(pattern,text):
    address=int(match[1],16);lo=int(match[5],16);hi=int(match[6],16);assert hi-lo==int(match[4]);offset=address-lo
    spatial=[{'operation':x['operation'],'width':x['width'],'start_offset':int(x['address'],16)-lo,'end_offset_exclusive':int(x['address'],16)-lo+x['width'],'within_region':lo<=int(x['address'],16) and int(x['address'],16)+x['width']<=hi} for x in accesses]
    regions.append({'reported_address':match[1],'reported_distance':int(match[2]),'relation':match[3],'allocation_bytes':int(match[4]),'region_start':match[5],'region_end':match[6],'computed_offset':offset,'access_geometry':spatial})
   frames=[]
   for line in text.splitlines():
    found=re.search(r'((?:/|\.\.?/)[^\s:]+\.(?:c|h)):(\d+)(?::(\d+))?',line)
    if not found:continue
    path=Path(found[1]);path=path if path.is_absolute() else Path(row['cwd'])/path;path=path.resolve()
    if not path.is_file():continue
    lineno=int(found[2]);lines=path.read_text(errors='replace').splitlines();assert 1<=lineno<=len(lines)
    assert captured.get(str(path))==h(path),(name,path)
    frames.append({'raw':line,'source':str(path),'sha256':h(path),'line':lineno,'column':int(found[3])if found[3] else None,'source_line':lines[lineno-1]})
   first=next((x for x in frames if any(unit in x['source']for unit in ['/ipv4/arp_cache.c','/ipv4/arp.c','/core/net.c','/core/net_mem.c','/Common/os_port_none.c']) or x['source']==str(ns.fixture.resolve())),None);assert first,(name,'No source-bound actual target/formatter/fixture fault frame')
   controls.append({'name':name,'mode':mode,'category':category,'raw_sanitizer_headers':[line for line in text.splitlines() if 'ERROR: AddressSanitizer:' in line or line.startswith('SUMMARY: AddressSanitizer:') or 'runtime error:' in line],'category_scope':'Exact ASan SUMMARY category preferred when present; leading ERROR line retained separately, including attempting-free wording. No absent width inferred.','returncode':status['returncode'],'log_sha256':h(log),'reported_accesses':accesses,'allocation_geometry':regions,'frames':frames,'first_target_or_fixture_frame':first,'scope':'Local invalid-memory or false-observer control. NULL context and undersized/readonly/freed interface violate inherited context-validity or writable/lifetime storage. NULL interface itself is a permitted positive return case. Duplicate-buffer, excessive-count and borrowed-descriptor paths retain explicit missing helper ownership/count boundaries; do not claim a new global target exclusion. Readonly-context positive case is broader than the inherited writable-context domain; no candidate generalization is inferred. False functional controls are separate; ordinary caller lifetime remains open. A temporal fault stays invalid even when spatial bounds fit. Missing printed widths are not inferred.'})
  else:
   assert status['returncode']==0,name
   if row['role'] in ['compile','link']:
    assert not text.strip(),name
   if row['role']=='positive':
    assert text==m.POSITIVE;fields={k:int(v)for k,v in re.findall(r'(\w+)=(\d+)',text)};assert fields['POSITIVE']==sum(fields[k]for k in ['MASKS','HOMOGENEOUS','PENDING','ALL_PENDING','ENABLE','ABSENT','READONLY_CONTEXT'])==348 and fields=={'POSITIVE':348,'MASKS':256,'HOMOGENEOUS':32,'PENDING':48,'ALL_PENDING':1,'ENABLE':5,'ABSENT':5,'READONLY_CONTEXT':1}
    positives.append({'name':name,'cases':fields,'total':348,'log_sha256':h(log)})
   elif row['role']=='runtime':
    paths={Path(x).resolve() for x in re.findall(r'(?:=>\s*)?(/\S+)',text)};assert paths
    for path in paths:assert captured.get(str(path))==h(path)
    runtime.append({'name':name,'actual_elf_dependencies':{str(x):h(x)for x in sorted(paths)},'scope':'Actual ldd and before/after content binding; symbol/library names alone are not runtime behavioral identity.'})
   elif row['role']=='symbols':
    for symbol in ['arpFlushCache','arpEnable','netBufferFree','netBufferAlloc','netLock','netUnlock','__wrap_osGetSystemTime','__wrap_osFreeMem','__wrap_netLock','__wrap_netUnlock']:assert re.search(r'\bT\s+'+symbol+r'$',text,re.M)
    for symbol in ['osFreeMem','osGetSystemTime']:assert re.search(r'\b[WT]\s+'+symbol+r'$',text,re.M)
    assert set(re.findall(r'\b[WT]\s+(__wrap_\w+)$',text,re.M))=={'__wrap_osGetSystemTime','__wrap_osFreeMem','__wrap_netLock','__wrap_netUnlock'}
   elif row['role']=='object-symbols':
    selected={0:['arpFlushQueuedPackets','arpFlushCache','arpChangeState'],1:['netBufferAlloc','netBufferFree','netBufferSetLength','memPoolAlloc','memPoolFree'],2:['osAllocMem','osFreeMem','osGetSystemTime','osAcquireMutex','osReleaseMutex'],3:['arpEnable'],4:['netLock','netUnlock']}[row['index']]
    for symbol in selected:assert re.search(r'\b[WT]\s+'+symbol+r'$',text,re.M)
   elif row['role']=='disassembly':
    for symbol in ['arpFlushCache','arpEnable','netBufferFree','netBufferAlloc','netLock','netUnlock','__wrap_osGetSystemTime','__wrap_osFreeMem','__wrap_netLock','__wrap_netUnlock']:assert '<'+symbol+'>:'in text
   elif row['role']=='dynamic':
    assert re.search(r'\bU\s+free(?:@|$)',text,re.M)and re.search(r'\bU\s+malloc(?:@|$)',text,re.M)
 assert len(positives)==4 and len(controls)==24 and len(runtime)==4
 a.out.mkdir(parents=True)
 result={'map_sha256':h(a.map),'driver':str(driver),'driver_sha256':h(driver),'fixture':str(ns.fixture),'fixture_sha256':h(ns.fixture),'commands':140,'roles':dict(roles),'headers':24,'positive':positives,'controls':controls,'runtime':runtime,'source_inputs':source_inputs,'statuses':raw_status,'capture':{'path':str(a.capture),'count':len(captured),'before_sha256':h(a.capture/'inputs-before.json'),'after_sha256':h(a.capture/'inputs-after.json')},'scope':'Five actual ARP/memory/noRTOS/net units and four exact-type observers always forwarding to actual clock/free/lock/unlock. Compared timestamp to actual returned sample, and checked free order before state changes, without a later volatile equality assumption. All finite scenarios invoke actual arpEnable; readonly-context positive exceeds inherited writable-context domain. Constructed API tests are not ordinary production caller coverage. Real allocations and native poison are finite ABI observations, not initialization/ownership/model closure. Original/candidate source and preprocessing identity remain source-bound. First fault categories and numerical geometry come from exact raw logs; absent widths are not inferred. No prior native run or old helper proof transfer','reviewed':False,'accepted':False,'certified':False}
 (a.out/'result.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({'commands':140,'programs':4,'cases_each':348,'controls':24,'headers':24}))
if __name__=='__main__':main()
