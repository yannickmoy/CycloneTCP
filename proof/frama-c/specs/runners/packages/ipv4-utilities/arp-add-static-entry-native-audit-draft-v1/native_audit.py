"""Read-only source-bound native argv, capture, output and first-fault audit."""
from pathlib import Path
import argparse,collections,hashlib,importlib.util,json,re
def h(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def load(path):return json.loads(Path(path).read_text())
def main():
 p=argparse.ArgumentParser();p.add_argument('--map',type=Path,required=True);p.add_argument('--native',type=Path,required=True);p.add_argument('--capture',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();assert not a.out.exists();mapping=load(a.map);argv=mapping['inner_argv'];driver=Path(argv[2]);spec=importlib.util.spec_from_file_location('bound_native_driver',driver);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
 def opt(name):return Path(argv[argv.index(name)+1])
 ns=argparse.Namespace(original=opt('--original'),candidate=opt('--candidate'),native_command=opt('--native-command'),fixture=opt('--fixture'),out=opt('--out'),prepare_only=False);assert ns.out==a.native
 planned=m.plan(ns);assert len(planned)==222 and mapping['planned_commands']==planned==load(a.native/'schedule.json')
 assert load(a.capture/'status.json')['exit']==0 and load(a.capture/'freeze.json')['unchanged'] is True
 captured=load(a.capture/'inputs-before.json');assert captured==load(a.capture/'inputs-after.json')
 headers=load(a.native/'headers.json');assert headers['before']==headers['after'] and len(headers['before'])==44
 prepared=load(opt('--headers'));assert prepared==headers
 for dependencies in headers['before'].values():
  for path,digest in dependencies.items():assert captured.get(path)==digest and h(path)==digest
 results=load(a.native/'result.json');assert results['commands']==222 and results['reused_commands']==0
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
   elif mode in (7,8):
    assert 'ABORT_NIC_DISABLE_IRQ\n' in text;category='explicit-abort-only-NIC-callback'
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
   first=next((x for x in frames if any(unit in x['source']for unit in ['/ipv4/arp_cache.c','/ipv4/arp.c','/core/net.c','/core/net_mem.c','/Common/os_port_none.c','/core/ethernet.c','/core/ethernet_misc.c','/ipv4/ipv4_misc.c','/core/nic.c']) or x['source']==str(ns.fixture.resolve())),None);assert first or mode in (7,8),(name,'No source-bound actual target/helper/fixture fault frame')
   controls.append({'name':name,'mode':mode,'category':category,'raw_sanitizer_headers':[line for line in text.splitlines() if 'ERROR: AddressSanitizer:' in line or line.startswith('SUMMARY: AddressSanitizer:') or 'runtime error:' in line],'category_scope':'Exact ASan SUMMARY category preferred when present; leading ERROR line retained separately, including attempting-free wording. No absent width inferred.','returncode':status['returncode'],'log_sha256':h(log),'reported_accesses':accesses,'allocation_geometry':regions,'frames':frames,'first_target_or_fixture_frame':first,'scope':'Finite invalid-memory/false-oracle/abort-only callback control, with raw first fault and numerical geometry retained. Nonnull tiny/freed/readonly interface controls conflict with the candidate guarded interface validity requirement; missing/lifetime MAC storage is not excluded by a new global MAC requirement. No production API defect or enforced ownership domain inferred. Callback controls7/8 bind reached/direct deliberate abort by exact fixture source/argv/token, without fabricated sanitizer frames or network success.'})
  else:
   assert status['returncode']==0,name
   if row['role'] in ['compile','link']:
    assert not text.strip(),name
   if row['role']=='positive':
    assert text==m.POSITIVE;fields={k:int(v)for k,v in re.findall(r'(\w+)=(\d+)',text)}
    expected={'QUIET':7,'EXISTING':8*6*3+8*3*3,'CREATE':8*2*(1+3)}
    assert fields=={'POSITIVE':sum(expected.values()),**expected} and fields['POSITIVE']==287
    quiet=fixture[fixture.index('static void quiet(void)'):fixture.index('static void controls(')]
    assert quiet.count('positive++')==7
    for token in ['ARP_CACHE_SIZE == 8','k<ARP_CACHE_SIZE','s<6','a<3','n<3','a<2','create(k,0,a,0)','create(k,1,a,n)']:assert token in fixture,token
    positives.append({'name':name,'cases':fields,'total':287,'log_sha256':h(log),'derivation':'7 explicit quiet cases;8 slots*6 non-INCOMPLETE states*3 source variants +8 slots*3 pending counts*3 source variants;8 slots*2 source variants*(1 first-free +3 eviction queue sizes).','pending_existing_packets_derived':8*(0+1+2)*3,'eviction_free_packets_derived':8*2*(0+1+2)})
   elif row['role']=='runtime':
    paths={Path(x).resolve() for x in re.findall(r'(?:=>\s*)?(/\S+)',text)};assert paths
    for path in paths:assert captured.get(str(path))==h(path)
    runtime.append({'name':name,'actual_elf_dependencies':{str(x):h(x)for x in sorted(paths)},'scope':'Actual ldd and before/after content binding; symbol/library names alone are not runtime behavioral identity.'})
   elif row['role']=='symbols':
    for symbol in ['arpAddStaticEntry','arpCreateEntry','arpFindEntry','arpChangeState','arpSendQueuedPackets','netBufferFree','netBufferAlloc','ethSendFrame','ipv4UpdateOutStats','osGetSystemTime','nicSendPacket','__wrap_osGetSystemTime','__wrap_netBufferFree','__wrap_ethSendFrame','__wrap_ipv4UpdateOutStats']:assert re.search(r'\b[WT]\s+'+symbol+r'$',text,re.M)
    assert set(re.findall(r'\b[WT]\s+(__wrap_\w+)$',text,re.M))=={'__wrap_osGetSystemTime','__wrap_netBufferFree','__wrap_ethSendFrame','__wrap_ipv4UpdateOutStats'}
   elif row['role']=='object-symbols':
    selected={0:['arpSendQueuedPackets'],1:['netBufferAlloc','netBufferFree','netBufferGetLength','netBufferAt'],2:['osAllocMem','osFreeMem','osGetSystemTime','osWaitForEvent'],3:['arpAddStaticEntry','arpProcessReply'],4:['netLock','netUnlock'],5:['ipv4UpdateOutStats','ipv4IsBroadcastAddr'],6:['ethSendFrame'],7:['ethEncodeVlanTag','ethUpdateOutStats'],8:['nicSendPacket','nicGetSwitchPort','nicGetVlanId','nicGetVmanId','nicGetPhysicalInterface'],9:['swapInt16']}[row['index']]
    for symbol in selected:assert re.search(r'\b[WT]\s+'+symbol+r'$',text,re.M)
   elif row['role']=='disassembly':
    for symbol in ['arpAddStaticEntry','arpCreateEntry','arpFindEntry','arpChangeState','arpSendQueuedPackets','netBufferFree','ethSendFrame','ipv4UpdateOutStats','nicSendPacket','__wrap_osGetSystemTime','__wrap_netBufferFree','__wrap_ethSendFrame','__wrap_ipv4UpdateOutStats']:assert '<'+symbol+'>:'in text
   elif row['role']=='dynamic':
    assert re.search(r'\bU\s+free(?:@|$)',text,re.M)and re.search(r'\bU\s+malloc(?:@|$)',text,re.M)
 assert len(positives)==4 and len(controls)==26 and len(runtime)==4
 a.out.mkdir(parents=True)
 result={'map_sha256':h(a.map),'driver':str(driver),'driver_sha256':h(driver),'fixture':str(ns.fixture),'fixture_sha256':h(ns.fixture),'commands':222,'roles':dict(roles),'headers':44,'positive':positives,'controls':controls,'runtime':runtime,'source_inputs':source_inputs,'statuses':raw_status,'capture':{'path':str(a.capture),'count':len(captured),'before_sha256':h(a.capture/'inputs-before.json'),'after_sha256':h(a.capture/'inputs-after.json')},'scope':'Ten actual source units and four exact-type always-delegating observers. Four287-case matrices test AddStatic directly: early NULL guards, full permanent cache, existing states, borrowed-slot creation/eviction, typed MAC aliases, queued packet cleanup, actual NIC error and ignored send status. No successful provider or ordinary-caller native claim. Actual allocations are finite observations. Native clock sample123 comes from actual volatile noRTOS clock in this controlled environment, not a formal equality bridge or entropy/randomness/security claim. Exact source/header/preprocessing/runtime boundaries and actual first-fault controls remain separate from general WP/helper/API closure.','reviewed':False,'accepted':False,'certified':False}
 (a.out/'result.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({'commands':222,'programs':4,'cases_each':287,'controls':26,'headers':44}))
if __name__=='__main__':main()
