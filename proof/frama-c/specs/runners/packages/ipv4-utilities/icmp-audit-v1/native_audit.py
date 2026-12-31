"""Read-only source-bound native argv, capture, output and first-fault audit."""
from pathlib import Path
import argparse,collections,hashlib,importlib.util,json,re
def h(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def load(path):return json.loads(Path(path).read_text())
def main():
 p=argparse.ArgumentParser();p.add_argument('--map',type=Path,required=True);p.add_argument('--native',type=Path,required=True);p.add_argument('--capture',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();assert not a.out.exists();mapping=load(a.map);argv=mapping['inner_argv'];driver=Path(argv[2]);spec=importlib.util.spec_from_file_location('bound_native_driver',driver);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
 def opt(name):return Path(argv[argv.index(name)+1])
 ns=argparse.Namespace(original=opt('--original'),candidate=opt('--candidate'),native_command=opt('--native-command'),fixture=opt('--fixture'),out=opt('--out'),prepare_only=False);assert ns.out==a.native
 planned=m.plan(ns);assert len(planned)==88 and mapping['planned_commands']==planned==load(a.native/'schedule.json')
 assert load(a.capture/'status.json')['exit']==0 and load(a.capture/'freeze.json')['unchanged'] is True
 captured=load(a.capture/'inputs-before.json');assert captured==load(a.capture/'inputs-after.json')
 headers=load(a.native/'headers.json');assert headers['before']==headers['after'] and len(headers['before'])==16
 prepared=load(opt('--headers'));assert prepared==headers
 for dependencies in headers['before'].values():
  for path,digest in dependencies.items():assert captured.get(path)==digest and h(path)==digest
 results=load(a.native/'result.json');assert results['commands']==88 and results['reused_commands']==0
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
    assert asan or ubsan;category=asan[1] if asan else 'UBSan: '+ubsan[4]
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
   first=next((x for x in frames if '/ipv4/icmp.c' in x['source'] or x['source']==str(ns.fixture.resolve())),None);assert first,(name,'No source-bound actual target/formatter/fixture fault frame')
   controls.append({'name':name,'mode':mode,'category':category,'returncode':status['returncode'],'log_sha256':h(log),'reported_accesses':accesses,'allocation_geometry':regions,'frames':frames,'first_target_or_fixture_frame':first,'scope':'Local deliberately invalid-memory or false-observer control. Storage-invalid controls violate the prefix readability/lifetime requirements; false output controls are separate. Candidate requirements do not prove ordinary caller ownership/lifetime or general logging alias validity. A temporal fault stays invalid even when spatial bounds fit. Missing printed widths are not inferred.'})
  else:
   assert status['returncode']==0,name
   if row['role'] in ['compile','link']:
    if row.get('unit','').endswith('-0'):
     expected=(driver.parent/'allowed-icmp-warnings.txt').read_text();project=ns.original.parent if row['program'].startswith('original-')else ns.candidate.parent
     assert text.replace(str(project),'PROJECT')==expected,name
    else:assert not text.strip(),name
   if row['role']=='positive':
    assert text==m.POSITIVE;fields={k:int(v)for k,v in re.findall(r'(\w+)=(\d+)',text)};assert fields['POSITIVE']==fields['MATRIX']+fields['READONLY']+fields['UNALIGNED']+fields['TYPED']==1542 and fields=={'POSITIVE':1542,'MATRIX':1536,'READONLY':2,'UNALIGNED':2,'TYPED':2}
    positives.append({'name':name,'cases':fields,'total':1542,'log_sha256':h(log)})
   elif row['role']=='runtime':
    paths={Path(x).resolve() for x in re.findall(r'(?:=>\s*)?(/\S+)',text)};assert paths
    for path in paths:assert captured.get(str(path))==h(path)
    runtime.append({'name':name,'actual_elf_dependencies':{str(x):h(x)for x in sorted(paths)},'scope':'Actual ldd and before/after content binding; symbol/library names alone are not runtime behavioral identity.'})
   elif row['role']=='symbols':
    for symbol in ['icmpDumpEchoMessage','icmpDumpErrorMessage','osSuspendAllTasks','osResumeAllTasks','swapInt16']:assert re.search(r'\bT\s+'+symbol+r'$',text,re.M)
    assert '__wrap_'not in text
 assert len(positives)==4 and len(controls)==20 and len(runtime)==4
 a.out.mkdir(parents=True)
 result={'map_sha256':h(a.map),'driver':str(driver),'driver_sha256':h(driver),'fixture':str(ns.fixture),'fixture_sha256':h(ns.fixture),'commands':88,'roles':dict(roles),'headers':16,'positive':positives,'controls':controls,'runtime':runtime,'source_inputs':source_inputs,'statuses':raw_status,'capture':{'path':str(a.capture),'count':len(captured),'before_sha256':h(a.capture/'inputs-before.json'),'after_sha256':h(a.capture/'inputs-after.json')},'scope':'Real no-RTOS/endian/ICMP logger/libc bodies; no wrappers, successful substitutes or network providers. Three source units and one fixture, unused sections discarded. ICMP logging only, no network caller execution. Four exact unrelated PRIuSIZE warnings retained; other diagnostics rejected. ABI-specific stderr redirection, packed and byte-backed accesses remain finite observations. No general function/caller/From theorem follows.','reviewed':False,'accepted':False,'certified':False}
 (a.out/'result.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({'commands':88,'programs':4,'cases_each':1542,'controls':20,'headers':16}))
if __name__=='__main__':main()
