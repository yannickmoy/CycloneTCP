"""One importer-clause removal per negative view; original C/H stays untouched."""
from pathlib import Path
import argparse,hashlib,json,re
p=argparse.ArgumentParser();p.add_argument('--consumption',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();assert not a.out.exists();a.out.mkdir()
c=json.loads(a.consumption.read_text());source=Path(c['sidecar']);text=source.read_text();h=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
start=text.index('function arpAddStaticEntry:\n');end=text.index('\nfunction ',start+1);block=text[start:end];views=[];hashes={}
clauses=[('missing-interface-valid',r'requires interface == \null || macAddr == \null || \valid(interface);'),('missing-context-initialized',r'requires interface == \null || macAddr == \null || \initialized(&interface->netContext);'),('missing-context-valid',r'requires interface == \null || macAddr == \null || \valid(interface->netContext);')]
for name,clause in clauses:
 assert block.count(clause)==1;changed=text[:start]+block.replace(clause,'',1)+text[end:];path=a.out/(name+'.acsl');path.write_text(changed);hashes[str(path)]=h(path)
 views.append({'name':name,'function':'arpAddStaticEntry','raw_removed_clause':clause,'normalized_removed_clause':' '.join(clause.split()),'replacements':{str(source):str(path)},'original':str(source),'original_sha256':h(source),'control_sha256':h(path),'scope':'Exactly one new importer requirement removed; candidate source already strips the exact three replaced old clauses; public H and all body/loop/helper clauses unchanged. Empty or insensitive results are diagnostics.'})
(a.out/'controls.json').write_text(json.dumps({'views':views,'input_hashes':hashes,'reviewed':False,'accepted':False,'certified':False},indent=2)+'\n');print(json.dumps({'controls':len(views),'source_only':True}))
