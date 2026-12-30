"""Resolve existing target/callee sites, then verify exact effective consumption."""
from pathlib import Path
import argparse,hashlib,importlib.util,json,re,sys
TARGET='dnsSdResponderParseQuestion'
NAMES={TARGET,'swapInt16','swapInt32','mdnsCompareName','mdnsEncodeName','dnsEncodeName','mdnsCheckDuplicateRecord','mdnsCompareRecord','dnsSdResponderFormatServiceEnumPtrRecord','dnsSdResponderFormatPtrRecord','dnsSdResponderFormatSrvRecord','dnsSdResponderFormatTxtRecord','dnsSdResponderFormatNsecRecord','mdnsResponderProcessQuery'}
def h(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def main():
 p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);p.add_argument('--catalog',type=Path,required=True);p.add_argument('--consumption',type=Path,required=True);p.add_argument('--candidate',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();assert not a.out.exists();catalog=json.loads(a.catalog.read_text());seen=set();bindings=[]
 for entry in catalog['entries']:
  sites=[r for r in entry['contracts']if r['function']in NAMES]
  if not sites:continue
  src=a.root.parent/entry['repository']/entry['source'];template=a.catalog.parent/entry['template'];assert h(src)==entry['source_sha256']and h(template)==entry['template_sha256'];text=src.read_text();raw=[]
  for site in sites:
   clause=text[site['start']:site['end']];assert hashlib.sha256(clause.encode()).hexdigest()==site['raw_sha256'];seen.add(site['function']);raw.append({'site':site,'raw_contract':clause})
  bindings.append({'source':str(src),'source_sha256':h(src),'template':str(template),'template_sha256':h(template),'contracts':raw})
 assert seen==NAMES,(seen,NAMES)
 c=json.loads(a.consumption.read_text());assert c['candidate_functions']==[TARGET];assert h(c['sidecar'])==h(a.candidate)==c['sidecar_sha256']
 for group,ds in c['dependencies'].items():
  for n,d in ds.items():assert h(n)==d,(group,n)
 tools=a.root/'proof/frama-c/specs/tools';sys.path.insert(0,str(tools));sp=importlib.util.spec_from_file_location('checked',tools/'import_contracts.py');m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);view=Path(c['view']);parsed={label:{r['function']:re.sub(r'\s+',' ',r['body']).strip()for r in m.extract((view/(label+'.c')).read_text())}for label in ['reference','bare','imported']};assert parsed['reference']==parsed['imported']and len(parsed['imported'])==c['all_effective_interfaces'];assert TARGET not in parsed['bare'];assert parsed['imported'][TARGET]==c['matched_effective_contracts'][TARGET];assert {k:v for k,v in parsed['imported'].items()if k!=TARGET}==parsed['bare']
 callers=[];own=a.root/'dns_sd/dns_sd_responder_misc.c'
 for src in a.root.rglob('*.c'):
  if 'proof'in src.parts or 'fixes'in src.parts:continue
  text=src.read_bytes().decode('latin1')
  for occurrence in re.finditer(r'\b'+TARGET+r'\s*\(',text):
   if src==own:
    defs=list(re.finditer(r'^error_t\s+('+TARGET+r')\s*\([^;{}]*\)\s*\{',text,re.M));assert len(defs)==1
    if occurrence.start()==defs[0].start(1):continue
   callers.append({'source':str(src),'sha256':h(src),'function':TARGET,'line':text[:occurrence.start()].count('\n')+1})
 assert len(callers)==1 and callers[0]['source']==str(a.root/'mdns/mdns_responder_misc.c')
 result={'catalog':str(a.catalog),'catalog_sha256':h(a.catalog),'bindings':bindings,'functions':sorted(NAMES),'candidate_functions':[TARGET],'candidate_sha256':h(a.candidate),'consumption_sha256':h(a.consumption),'effective_contracts':c['matched_effective_contracts'],'effective_count':c['all_effective_interfaces'],'same_other_interfaces':True,'ordinary_source_call_sites':callers,'profile':'Original enabled DNS-SD/mDNS x86_64 little-endian profile. Actual qclass/qtype/srcPort swapInt16 calls and native macro/layout checks bound in readiness. No helper clause changes or imported success providers.','chronology':'Actual target/endian/formatting/helper C/H reviewed; candidate published before materialization. Canonical site provenance rechecked now before substantive use. Original native/reference readiness successes reused; over-broad checker failure preserved; only missing bare/imported parses rerun under a source-bound scope checker.','scope':'Candidate published in specs source package; central catalog integration/review remains coordinator-owned. Existing helper clauses are unresolved hypotheses, not accepted reuse. Only this target revision invalidates its direct ordinary caller; constructed entries are separately bound.','reviewed':False,'accepted':False,'certified':False};a.out.parent.mkdir(parents=True,exist_ok=True);a.out.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({'functions':len(NAMES),'interfaces':c['all_effective_interfaces'],'ordinary_source_callers':len(callers)}))
if __name__=='__main__':main()
