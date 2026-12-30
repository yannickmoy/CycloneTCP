"""Bind existing canonical sites and concrete lifecycle candidates; no proof acceptance."""
from pathlib import Path
import argparse,hashlib,importlib.util,json,re,sys
NAMES={'dnsSdResponderTick','osGetSystemTime','netLock','netUnlock','osAcquireMutex','osReleaseMutex','netGenerateRandRange','dnsSdResponderChangeState','dnsSdResponderChangeInstanceName','dnsSdResponderSendProbe','dnsSdResponderSendAnnouncement','netTick'}
def h(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def main():
 p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);p.add_argument('--catalog',type=Path,required=True);p.add_argument('--consumption',type=Path,required=True);p.add_argument('--candidate',type=Path,required=True);p.add_argument('--imported-print',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();assert not a.out.exists();catalog=json.loads(a.catalog.read_text());rows=[];seen=set();mutex={}
 for entry in catalog['entries']:
  selected=[r for r in entry['contracts'] if r['function'] in NAMES]
  if not selected:continue
  source=a.root.parent/entry['repository']/entry['source'];template=a.catalog.parent/entry['template'];assert h(source)==entry['source_sha256'];assert h(template)==entry['template_sha256'];text=source.read_text()
  for site in selected:
   raw=text[site['start']:site['end']];assert hashlib.sha256(raw.encode()).hexdigest()==site['raw_sha256'];seen.add(site['function'])
   if site['function']=='osGetSystemTime':
    assert source==a.root/'proof/frama-c/models/snmp_boot_clock.h';assert '#if defined(USE_NO_RTOS)' in text[:site['start']];mutex[site['function']]=re.sub(r'\s+',' ',raw.removeprefix('/*@').removesuffix('*/')).strip()
   elif site['function'].startswith('os'):
    assert source==a.root/'proof/frama-c/models/common_helpers.h';assert '#if defined(USE_NO_RTOS)' in text[:site['start']];mutex[site['function']]=re.sub(r'\s+',' ',raw.removeprefix('/*@').removesuffix('*/')).strip()
  rows.append({'source':str(source),'source_sha256':h(source),'template':str(template),'template_sha256':h(template),'sites':selected})
 assert seen==NAMES
 c=json.loads(a.consumption.read_text());assert h(c['sidecar'])==h(a.candidate)==c['sidecar_sha256']
 for name,clauses in mutex.items():
  candidate=c['matched_effective_contracts'][name]
  if name=='osGetSystemTime':
   candidate=candidate.replace('requires actual_clock_initialized:', 'requires')
   repeated=r'assigns \result; assigns \result \from systemTicks;'
   assert candidate.count(repeated)==1
   candidate=candidate.replace(repeated,r'assigns \result \from systemTicks;')
  assert clauses==candidate,(name,clauses,candidate)
 for group,deps in c['dependencies'].items():
  assert not any(x.endswith('/proof/frama-c/models/'+n) for x in deps for n in ['common_helpers.h','snmp_boot_clock.h'])
  found=[x for x in deps if x.endswith('/proof/frama-c/config/os_port_config.h')];assert len(found)==1
  assert re.search(r'^\s*#define\s+USE_NO_RTOS\b',Path(found[0]).read_text(),re.M)
  for name,digest in deps.items():assert h(name)==digest
 tools=a.root/'proof/frama-c/specs/tools';sys.path.insert(0,str(tools));spec=importlib.util.spec_from_file_location('checked',tools/'import_contracts.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
 view=Path(c['view']);parsed={label:{r['function']:re.sub(r'\s+',' ',r['body']).strip() for r in m.extract((a.imported_print if label=='imported'else Path(c['bare_reference']) if label=='bare'else view/(label+'.c')).read_text())}for label in ['bare','reference','imported']}
 assert parsed['reference']==parsed['imported'] and len(parsed['imported'])==c['all_effective_interfaces'] and c['all_effective_interfaces']>0
 for name in c['candidate_functions']:assert parsed['imported'][name]==c['matched_effective_contracts'][name] and name not in parsed['bare']
 assert {k:v for k,v in parsed['imported'].items()if k not in c['candidate_functions']}==parsed['bare']
 callers=[]
 for src in a.root.rglob('*.c'):
  if 'proof' in src.parts or 'fixes' in src.parts:continue
  for name in ['dnsSdResponderTick']:
   for match in re.finditer(r'\b'+name+r'\s*\(',src.read_bytes().decode('latin1')):
    if src==a.root/'dns_sd/dns_sd_responder.c':
     text=src.read_bytes().decode('latin1');defs=list(re.finditer(r'^void\s+('+name+r')\s*\([^;{}]*\)\s*\{',text,re.M));assert len(defs)==1
     if match.start()==defs[0].start(1):continue
    callers.append({'source':str(src),'sha256':h(src),'function':name,'line':src.read_bytes().decode('latin1')[:match.start()].count('\n')+1})
 assert callers and all(x['source']==str(a.root/'core/net_misc.c') for x in callers),'Unexpected actual caller requires classification'
 result={'catalog':str(a.catalog),'catalog_sha256':h(a.catalog),'bindings':rows,'functions':sorted(seen),'candidate_functions':c['candidate_functions'],'candidate_sha256':h(a.candidate),'consumption_sha256':h(a.consumption),'effective_contracts':c['matched_effective_contracts'],'effective_count':c['all_effective_interfaces'],'imported_print':str(a.imported_print),'imported_print_sha256':h(a.imported_print),'same_other_interfaces':True,'mutex_materialization':mutex,'clock_comparison_rule':'Exact named requirement label removed and redundant printed result-only assigns followed by the identical result-from-systemTicks clause coalesced for comparison only. Raw canonical and effective clauses retained.','ordinary_source_call_sites':callers,'chronology':'Target and leaf canonical sites inspected before drafting. Three fresh original-body parses completed; a failed exact-body audit and failed reader status-key audit retained. Read-only continuation checks exactly one declaration-free importer compound; no analyzer rerun. Tick candidate replaces only its C/H interfaces, clock/mutex exact existing semantic clauses materialized with one clock requirement label. Other helpers and loops unchanged.','loop_revision':{'path':c['loop_revision'],'sha256':h(c['loop_revision']),'bare_scope':c['bare_scope']},'status':'All interfaces are candidates; fresh independent helper obligations required. No central status publication or inherited certificate.','profile':'Actual USE_NO_RTOS clock uses volatile systemTicks and identity OS_SYSTICKS_TO_MS; no cross-sample equality. Only selected clock/mutex clauses materialized; common_helpers and snmp_boot_clock headers not force-included. Actual body/independent helper checks still required.','reviewed':False,'accepted':False,'certified':False}
 a.out.parent.mkdir(parents=True,exist_ok=True);a.out.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({'functions':len(seen),'effective':c['all_effective_interfaces'],'ordinary_callers':len(callers)}))
if __name__=='__main__':main()
