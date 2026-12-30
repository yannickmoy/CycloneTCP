"""Supplemental lookup/consumption audit for unchanged interfaces and memcpy model."""
from pathlib import Path
import argparse,json,hashlib,sys
p=argparse.ArgumentParser();p.add_argument('--assets',type=Path,required=True);p.add_argument('--setup',type=Path,required=True);p.add_argument('--catalog',type=Path,required=True);p.add_argument('--out',type=Path,required=True);z=p.parse_args();R=Path.cwd();O=z.out.resolve();O.mkdir();J=lambda p:json.loads(p.read_text());H=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();sys.path.insert(0,str(R/'proof/frama-c/specs/tools'));import import_contracts as ic
M=J(z.assets/'source-lineage.json');names=sorted({n for ns in M['selected'].values()for n in ns}-set(M['contracts']));cat=J(z.catalog);lookup={n:[]for n in names}
for entry in cat['entries']:
 for site in entry['contracts']:
  if site['function']in lookup:lookup[site['function']].append({k:entry[k]for k in ['source','repository','source_sha256','template','template_sha256']}|{'site':site})
parsed=z.setup/'candidate-parsed.c';effective={n:[]for n in names+['memcpy']}
for x in ic.extract(parsed.read_text()):
 if x['function']in effective:effective[x['function']].append(x)
assert all(effective[n]for n in names+['memcpy'])
files=[R/'proof/frama-c/models/string-no-non-escaping/string.h',R/'proof/frama-c/models/string-no-non-escaping/__fc_string_axiomatic.h',R/'core/net.c',R/'core/net.h',R/'tftp/tftp_client_misc.c',R/'tftp/tftp_client_misc.h']
result={'qualification':'Supplemental current canonical lookup of retained unchanged interfaces during assessment, not a retroactive claim that all transitive helpers were catalog-queried before initial generation. Exact parsed interfaces were consumed from unchanged source; no provider certification or new bridge.','catalog':str(z.catalog.resolve()),'catalog_sha256':H(z.catalog),'lookup':lookup,'effective_parsed':effective,'parsed_source':str(parsed.resolve()),'parsed_sha256':H(parsed),'source_and_model_hashes':{str(f):H(f)for f in files},'scope':'NetLock/Unlock conservatively require readable whole NetContext under actual no-RTOS profile. That existing caller obligation is not added to unused zero-length target paths. Unresolved packet/event/backend interfaces stay explicit. Memcpy is the captured local string model, not an actual-body proof of libc.','reviewed':False,'accepted':False,'certified':False};(O/'summary.json').write_text(json.dumps(result,indent=2)+'\n');print(names)
