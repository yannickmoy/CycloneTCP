from pathlib import Path
import argparse,json,hashlib,os
p=argparse.ArgumentParser();p.add_argument('--contracts',type=Path,required=True);p.add_argument('--evidence',type=Path,required=True);a=p.parse_args();cp=a.contracts.resolve();e=a.evidence.resolve();h=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
assert json.loads((e/'generation2-full/freeze.json').read_text())['unchanged'] and json.loads((e/'generation2-full/status.json').read_text())['exit']==0
rows=[]
for row in json.loads((cp/'interfaces.json').read_text())['interfaces']:
 rows.append({'function':row['function'],'template':row['template'],'template_sha256':h(cp/row['template']),'sites':row['sites'],'reviewed':False,'accepted':False,'certified':False})
consumers={'netBufferAt':['ipv6SkipExtensionHeaders','ipv6ParseOptions','ipv6ParseHopByHopOptHeader','ipv6ParseDestOptHeader','icmpv6SendErrorMessage'],'netBufferGetLength':['ipv6SkipExtensionHeaders','icmpv6SendErrorMessage'],'ipv6SkipExtensionHeaders':['icmpv6SendErrorMessage'],'ipv6ParseOptions':['ipv6ParseHopByHopOptHeader','ipv6ParseDestOptHeader']}
record={'revision':'ipv6-extension-parsing-continuous-v2','mode':'candidate discovery/publication only; lane-private original-body importer overrides, not canonical acceptance','interfaces':rows,'consumer_impact':consumers,'revalidation':'Fresh helper-first independent and actual-body context schedules planned; every consumer remains conditional until its actual source-bound obligations are checked.','canonical_discovery':str(e/'canonical-discovery.json'),'canonical_discovery_sha256':h(e/'canonical-discovery.json'),'profile_sha256':h(e/'generation2/profile.json'),'placement':'Options C-definition contract is imported as merged function interface after complete NetRxAncillary type. Public header inline clause removed in disposable view. Other three C/H pairs matched. No public header installation claim.','reviewed':False,'accepted':False,'certified':False}
with (cp/'publication.json').open('x') as f:json.dump(record,f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
print('Candidate publication manifest',h(cp/'publication.json'))
