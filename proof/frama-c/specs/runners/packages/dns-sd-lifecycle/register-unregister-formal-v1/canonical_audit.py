"""Bind existing canonical sites and concrete lifecycle candidates; no proof acceptance."""
from pathlib import Path
import argparse,hashlib,importlib.util,json,re,sys
NAMES={'dnsSdResponderRegisterService','dnsSdResponderUnregisterService','netLock','netUnlock','osAcquireMutex','osReleaseMutex','dnsSdResponderStartProbing','dnsSdResponderSendGoodbye'}
def h(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def main():
 p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);p.add_argument('--catalog',type=Path,required=True);p.add_argument('--consumption',type=Path,required=True);p.add_argument('--candidate',type=Path,required=True);p.add_argument('--imported-print',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();assert not a.out.exists();catalog=json.loads(a.catalog.read_text());rows=[];seen=set();mutex={}
 for entry in catalog['entries']:
  selected=[r for r in entry['contracts'] if r['function'] in NAMES]
  if not selected:continue
  source=a.root.parent/entry['repository']/entry['source'];template=a.catalog.parent/entry['template'];assert h(source)==entry['source_sha256'];assert h(template)==entry['template_sha256'];text=source.read_text()
  for site in selected:
   raw=text[site['start']:site['end']];assert hashlib.sha256(raw.encode()).hexdigest()==site['raw_sha256'];seen.add(site['function'])
   if site['function'].startswith('os'):
    assert source==a.root/'proof/frama-c/models/common_helpers.h';assert '#if defined(USE_NO_RTOS)' in text[:site['start']];mutex[site['function']]=re.sub(r'\s+',' ',raw.removeprefix('/*@').removesuffix('*/')).strip()
  rows.append({'source':str(source),'source_sha256':h(source),'template':str(template),'template_sha256':h(template),'sites':selected})
 assert seen==NAMES
 c=json.loads(a.consumption.read_text());assert h(c['sidecar'])==h(a.candidate)==c['sidecar_sha256']
 for name,clauses in mutex.items():assert clauses==c['matched_effective_contracts'][name],(name,clauses)
 for group,deps in c['dependencies'].items():
  assert not any(x.endswith('/proof/frama-c/models/common_helpers.h') for x in deps)
  found=[x for x in deps if x.endswith('/proof/frama-c/config/os_port_config.h')];assert len(found)==1
  assert re.search(r'^\s*#define\s+USE_NO_RTOS\b',Path(found[0]).read_text(),re.M)
  for name,digest in deps.items():assert h(name)==digest
 tools=a.root/'proof/frama-c/specs/tools';sys.path.insert(0,str(tools));spec=importlib.util.spec_from_file_location('checked',tools/'import_contracts.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
 view=Path(c['view']);parsed={label:{r['function']:re.sub(r'\s+',' ',r['body']).strip() for r in m.extract((a.imported_print if label=='imported'else view/(label+'.c')).read_text())}for label in ['bare','reference','imported']}
 assert parsed['reference']==parsed['imported'] and len(parsed['imported'])==c['all_effective_interfaces'] and c['all_effective_interfaces']>0
 for name in c['candidate_functions']:assert parsed['imported'][name]==c['matched_effective_contracts'][name] and name not in parsed['bare']
 assert {k:v for k,v in parsed['imported'].items()if k not in c['candidate_functions']}==parsed['bare']
 callers=[]
 for src in a.root.rglob('*.c'):
  if 'proof' in src.parts or 'fixes' in src.parts:continue
  for name in ['dnsSdResponderRegisterService','dnsSdResponderUnregisterService']:
   for match in re.finditer(r'\b'+name+r'\s*\(',src.read_bytes().decode('latin1')):
    if src==a.root/'dns_sd/dns_sd_responder.c':
     text=src.read_bytes().decode('latin1');defs=list(re.finditer(r'^error_t\s+('+name+r')\s*\([^;{}]*\)\s*\{',text,re.M));assert len(defs)==1
     if match.start()==defs[0].start(1):continue
    callers.append({'source':str(src),'sha256':h(src),'function':name,'line':src.read_bytes().decode('latin1')[:match.start()].count('\n')+1})
 assert not callers,'New source consumer needs classification'
 result={'catalog':str(a.catalog),'catalog_sha256':h(a.catalog),'bindings':rows,'functions':sorted(seen),'candidate_functions':c['candidate_functions'],'candidate_sha256':h(a.candidate),'consumption_sha256':h(a.consumption),'effective_contracts':c['matched_effective_contracts'],'effective_count':c['all_effective_interfaces'],'imported_print':str(a.imported_print),'imported_print_sha256':h(a.imported_print),'same_other_interfaces':True,'mutex_materialization':mutex,'ordinary_source_call_sites':callers,'chronology':'Target canonical sites resolved in source-only successor preparation before draft; exact existing helper clauses referenced and re-resolved before materialization. Canonical targets/actual StartProbing/Goodbye/net/mutex helpers resolved before candidate drafting. Three fresh original-body reference/bare/imported parses; helpers/loops unchanged.','status':'All interfaces are candidates; fresh independent helper obligations required. No central status publication or inherited certificate.','profile':'Actual consumed USE_NO_RTOS and trace-inactive original bodies; only two existing mutex clauses materialized, not the other common_helpers interfaces.','reviewed':False,'accepted':False,'certified':False}
 a.out.parent.mkdir(parents=True,exist_ok=True);a.out.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({'functions':len(seen),'effective':c['all_effective_interfaces'],'ordinary_callers':0}))
if __name__=='__main__':main()
