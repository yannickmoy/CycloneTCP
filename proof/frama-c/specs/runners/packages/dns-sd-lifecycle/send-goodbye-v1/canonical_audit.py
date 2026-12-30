"""Read-only canonical-source/interface binding, required before target analysis; not proof acceptance."""
from pathlib import Path
import argparse,hashlib,json
NAMES={'dnsSdResponderSendGoodbye','dnsSdResponderRegisterService','dnsSdResponderUnregisterService','dnsEncodeName','mdnsEncodeName','dnsSdResponderFormatServiceEnumPtrRecord','dnsSdResponderFormatPtrRecord','dnsSdResponderFormatSrvRecord','dnsSdResponderFormatTxtRecord','mdnsCreateMessage','mdnsDeleteMessage','mdnsSendMessage','udpAllocBuffer','ipAllocBuffer','ethAllocBuffer','netBufferAlloc','netBufferFree','netBufferSetLength','udpSendBuffer','mdnsCheckDuplicateRecord'}
def h(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def main():
 p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);p.add_argument('--catalog',type=Path,required=True);p.add_argument('--consumption',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();assert not a.out.exists();catalog=json.loads(a.catalog.read_text());rows=[];seen=set()
 for entry in catalog['entries']:
  selected=[r for r in entry['contracts'] if r['function'] in NAMES]
  if not selected:continue
  source=a.root.parent/entry['repository']/entry['source'];template=a.catalog.parent/entry['template'];assert h(source)==entry['source_sha256'];assert h(template)==entry['template_sha256'];text=source.read_text()
  for site in selected:
   assert hashlib.sha256(text[site['start']:site['end']].encode()).hexdigest()==site['raw_sha256'];seen.add(site['function'])
  rows.append({'source':str(source),'source_sha256':h(source),'template':str(template),'template_sha256':h(template),'sites':selected})
 assert seen==NAMES,sorted(NAMES-seen)
 c=json.loads(a.consumption.read_text());result={'catalog':str(a.catalog),'catalog_sha256':h(a.catalog),'bindings':rows,'functions':sorted(seen),'candidate_override':{'function':'dnsSdResponderSendGoodbye','sidecar':c['sidecar'],'sha256':h(c['sidecar']),'effective':c['matched_effective_contracts']},'consumption_sha256':h(a.consumption),'timing':'Canonical source/template/site resolution and effective imported-view audit before substantive target execution; invocation and result pinned by the phase map.','helper_status':'Original candidate interfaces retained; no inherited proof acceptance. Actual-body helper checks are separate.','affected_ordinary_consumers':['dns_sd/dns_sd_responder.c:dnsSdResponderRegisterService:1','dns_sd/dns_sd_responder.c:dnsSdResponderUnregisterService:1'],'reviewed':False,'accepted':False,'certified':False};a.out.parent.mkdir(parents=True,exist_ok=True);a.out.write_text(json.dumps(result,indent=2)+'\n')
if __name__=='__main__':main()
