"""Read-only source-bound native argv, capture, output and first-fault audit."""
from pathlib import Path
import argparse,collections,hashlib,importlib.util,json,re
def h(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def load(path):return json.loads(Path(path).read_text())
def main():
 p=argparse.ArgumentParser();p.add_argument('--map',type=Path,required=True);p.add_argument('--native',type=Path,required=True);p.add_argument('--capture',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();assert not a.out.exists();mapping=load(a.map);outer=mapping['argv'];argv=mapping.get('inner_argv',outer[outer.index('--')+1:]);driver=Path(argv[2]);spec=importlib.util.spec_from_file_location('bound_native_driver',driver);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
 def opt(name):return Path(argv[argv.index(name)+1])
 ns=argparse.Namespace(original=opt('--original'),candidate=opt('--candidate'),native_command=opt('--native-command'),fixture=opt('--fixture'),out=opt('--out'),prepare_only=False);assert ns.out==a.native
 planned=m.plan(ns);assert len(planned)==200 and mapping['planned_commands']==planned==load(a.native/'schedule.json')
 assert load(a.capture/'status.json')['exit']==0 and load(a.capture/'freeze.json')['unchanged'] is True
 captured=load(a.capture/'inputs-before.json');assert captured==load(a.capture/'inputs-after.json')
 headers=load(a.native/'headers.json');assert headers['before']==headers['after'] and len(headers['before'])==40
 prepared=load(opt('--headers'));assert prepared==headers
 for dependencies in headers['before'].values():
  for path,digest in dependencies.items():assert captured.get(path)==digest and h(path)==digest
 results=load(a.native/'result.json');assert results['commands']==200 and results.get('reused_commands',0)==0
 positives=[];controls=[];runtime=[];raw_status=[];roles=collections.Counter();fixture=ns.fixture.read_text();source_inputs={}
 for root in [ns.original,ns.candidate]:
  for name in m.UNITS:
   path=(root/name).resolve();source_inputs[str(path)]=h(path);assert captured[str(path)]==h(path)
 assert captured[str(ns.fixture.resolve())]==h(ns.fixture)
 for row in planned:
  name=row['name'];assert load(a.native/(name+'.argv.json'))==row;status=load(a.native/(name+'.status.json'));log=a.native/(name+'.log');assert status['log_sha256']==h(log) and status['timeout'] is False;text=log.read_text(errors='replace');roles[row['role']]+=1;raw_status.append({'name':name,**status})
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
   first=next((x for x in frames if any(unit in x['source']for unit in ['/ipv4/arp_cache.c','/ipv4/arp.c','/core/net.c','/Common/os_port_none.c']) or x['source']==str(ns.fixture.resolve())),None);assert first,(name,'No source-bound actual target/helper/fixture fault frame')
   controls.append({'name':name,'mode':mode,'category':category,'raw_sanitizer_headers':[line for line in text.splitlines() if 'ERROR: AddressSanitizer:' in line or line.startswith('SUMMARY: AddressSanitizer:') or 'runtime error:' in line],'category_scope':'Exact ASan SUMMARY category preferred when present; leading ERROR line retained separately, including attempting-free wording. No absent width inferred.','returncode':status['returncode'],'log_sha256':h(log),'reported_accesses':accesses,'allocation_geometry':regions,'frames':frames,'first_target_or_fixture_frame':first,'scope':'Finite invalid-memory or deliberately false observer control. Tiny/freed/NULL interface violates readable-lifetime storage; NULL/readonly output on a reached completed entry violates reached writable-output requirements. No production API defect or enforced ownership theorem follows from this control. Exact first fault and numerical geometry are retained; no absent width inferred.'})
  else:
   assert status['returncode']==0,name
   if row['role'] in ['compile','link']:
    assert not text.strip(),name
   if row['role']=='positive':
    assert text==m.POSITIVE;fields={k:int(v)for k,v in re.findall(r'(\w+)=(\d+)',text)}
    expected={'QUIET':10,'MATRIX':8*7*3}
    assert fields=={'POSITIVE':sum(expected.values()),**expected} and fields['POSITIVE']==178
    quiet=fixture[fixture.index('static void quiet(void)'):fixture.index('static void controls(')]
    assert quiet.count('positive++')==8 and 'create_case(0);create_case(1);' in quiet
    creation=fixture[fixture.index('static void create_case('):fixture.index('static void quiet(void)')];assert creation.count('positive++')==1
    for token in ['ARP_CACHE_SIZE==8','k<ARP_CACHE_SIZE','s<7','ip<3','check(k,states[s],ips[ip])']:assert token in fixture,token
    positives.append({'name':name,'cases':fields,'total':178,'log_sha256':h(log),'derivation':'8 explicit quiet increments plus2 actual creation/eviction cases,8 slots times7 non-NONE state values times3 IP values. Created slots use actual zero-interface source-selection failure, ignored by Resolve; empty queues only, no general network/queue ownership theorem.'})
   elif row['role']=='runtime':
    paths={Path(x).resolve() for x in re.findall(r'(?:=>\s*)?(/\S+)',text)};assert paths
    for path in paths:assert captured.get(str(path))==h(path)
    runtime.append({'name':name,'actual_elf_dependencies':{str(x):h(x)for x in sorted(paths)},'scope':'Actual ldd and before/after content binding; symbol/library names alone are not runtime behavioral identity.'})
   elif row['role']=='symbols':
    for symbol in ['arpResolve','arpFindEntry','arpCreateEntry','arpChangeState','arpSendRequest','ipv4SelectSourceAddr','nicGetLogicalInterface','osFreeMem','osGetSystemTime','__wrap_osGetSystemTime','__wrap_ipv4SelectSourceAddr']:assert re.search(r'\b[WT]\s+'+symbol+r'$',text,re.M)
    assert set(re.findall(r'\b[WT]\s+(__wrap_\w+)$',text,re.M))=={'__wrap_osGetSystemTime','__wrap_ipv4SelectSourceAddr'}
   elif row['role']=='object-symbols':
    selected={0:['arpResolve','arpSendRequest'],1:['arpFindEntry','arpCreateEntry','arpChangeState'],2:['netBufferAlloc','netBufferFree'],3:['nicGetLogicalInterface'],4:['ipv4SelectSourceAddr'],5:['ethAllocBuffer'],6:['ethPadFrame'],7:['netLock','netUnlock'],8:['osGetSystemTime','osFreeMem']}[row['index']]
    for symbol in selected:assert re.search(r'\b[WT]\s+'+symbol+r'$',text,re.M)
   elif row['role']=='disassembly':
    for symbol in ['arpResolve','arpFindEntry','arpCreateEntry','arpChangeState','arpSendRequest','ipv4SelectSourceAddr','osGetSystemTime','__wrap_osGetSystemTime','__wrap_ipv4SelectSourceAddr']:assert '<'+symbol+'>:'in text
   elif row['role']=='dynamic':
    assert re.search(r'\bU\s+free(?:@|$)',text,re.M)and re.search(r'\bU\s+malloc(?:@|$)',text,re.M)
 assert len(positives)==4 and len(controls)==20 and len(runtime)==4
 a.out.mkdir(parents=True)
 result={'map_sha256':h(a.map),'driver':str(driver),'driver_sha256':h(driver),'fixture':str(ns.fixture),'fixture_sha256':h(ns.fixture),'commands':200,'roles':dict(roles),'headers':40,'positive':positives,'controls':controls,'runtime':runtime,'source_inputs':source_inputs,'statuses':raw_status,'capture':{'path':str(a.capture),'count':len(captured),'before_sha256':h(a.capture/'inputs-before.json'),'after_sha256':h(a.capture/'inputs-after.json')},'scope':'Nine actual units with two exact-type always-delegating clock/source-selection observers. Four178-case matrices exercise Resolve directly; no successful/failing replacement provider, no backend exclusions and no ordinary-caller theorem. Source-selection result is exact real ERROR_NO_ADDRESS, not simulated. Finite first-match, readonly/sparse, self/other-live-MAC aliases and empty-queue eviction do not prove arbitrary provenance, aliasing, queue ownership or frame behavior. Unknown enum77 and poison-byte records are captured compiler/ABI observations. Actual clock123 is a controlled observation, not formal equality or preservation. Source/header/preprocessing/runtime identities and raw first-fault controls remain separate from general WP/helper/API closure.','reviewed':False,'accepted':False,'certified':False}
 (a.out/'result.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({'commands':200,'programs':4,'cases_each':178,'controls':20,'headers':40}))
if __name__=='__main__':main()
