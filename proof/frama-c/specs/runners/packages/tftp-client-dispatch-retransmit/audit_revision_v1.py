"""Check exact initial/final candidate/interface lineage; no proof invocation."""
from pathlib import Path
import argparse,json,hashlib,re,difflib
p=argparse.ArgumentParser();p.add_argument('--initial',required=True,type=Path);p.add_argument('--final',required=True,type=Path);p.add_argument('--templates',required=True,type=Path);p.add_argument('--initial-templates',required=True,type=Path);p.add_argument('--initial-seal',required=True,type=Path);p.add_argument('--out',required=True,type=Path);z=p.parse_args();O=z.out.resolve();assert not O.exists();O.mkdir();J=lambda p:json.loads(p.read_text());H=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
seal=J(z.initial_seal);assert all(H(k)==h for k,h in seal['files'].items())
a=J(z.initial/'consumption.json');b=J(z.final/'consumption.json');aa={r['function']:r for r in a['matched']};bb={r['function']:r for r in b['matched']};assert set(aa)==set(bb) and len(aa)==15
for c,root in [(a,z.initial),(b,z.final)]:
 assert c['source_body_tokens_unchanged'] and all(r['normalized_interface_equal'] for r in c['matched']);assert H(root/'contracts.acsl')==c['contracts_sha256'];assert all(H(k)==h for k,h in c['view_inputs'].items())
changed=[n for n in aa if aa[n]['after']!=bb[n]['after']];assert changed==['tftpClientProcessPacket'],changed
x=aa[changed[0]]['after'];y=bb[changed[0]]['after'];remove=r'\s*ensures\s+length_(?:preserved|storage|initialized):[\s\S]*?;';clean,n=re.subn(remove,'',y);assert n==6 and re.sub(r'\s+','',clean)==re.sub(r'\s+','',x)
rows={}
for f in sorted(z.templates.glob('*.acsl.in')):
 old=z.initial_templates/f.name;assert old.is_file();fn=f.name.removesuffix('.acsl.in');assert fn in aa;rows[fn]={'initial':str(old.resolve()),'initial_sha256':H(old),'final':str(f.resolve()),'final_sha256':H(f),'changed':H(old)!=H(f),'effective_changed':fn in changed}
assert [n for n,v in rows.items() if v['changed']]==changed
rec={'initial_seal':{'path':str(z.initial_seal.resolve()),'sha256':H(z.initial_seal),'files':len(seal['files']),'unchanged':True},'templates':rows,'effective_contracts':{'initial':str((z.initial/'consumption.json').resolve()),'initial_sha256':H(z.initial/'consumption.json'),'final':str((z.final/'consumption.json').resolve()),'final_sha256':H(z.final/'consumption.json'),'unchanged_helpers':sorted(set(aa)-set(changed)),'changed_targets':changed,'exact_delta':'Six named ensures only; removing them restores the initial effective interface modulo whitespace.','new_requires':0,'effective_diff':''.join(difflib.unified_diff(x.splitlines(True),y.splitlines(True),fromfile='initial',tofile='final'))},'qualification':'Interface identity permits source-bound reuse of unchanged helper diagnostics, not acceptance. New postconditions require independent closure. Initial native execution is not reclassified as validation of new guarantees.','reviewed':False,'accepted':False,'certified':False}
(O/'summary.json').write_text(json.dumps(rec,indent=2)+'\n');print('14 helper interfaces unchanged; one target adds six ensures; initial seal unchanged')
