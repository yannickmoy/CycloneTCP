"""Diagnostic-only one-clause removals; never replace the positive candidate."""
from pathlib import Path
import argparse,hashlib,importlib.util,json,sys
p=argparse.ArgumentParser();p.add_argument('--consumption',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();assert not a.out.exists();a.out.mkdir()
c=json.loads(a.consumption.read_text());root=Path(c['root']);tools=root/'proof/frama-c/specs/tools';sys.path.insert(0,str(tools));spec=importlib.util.spec_from_file_location('bound_importer',tools/'import_contracts.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);h=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
source=Path(c['sources'][0]);text=source.read_text();sites=[x for x in m.extract(text)if x['function']=='arpChangeState'and x['definition']];assert len(sites)==1;site=sites[0];views=[];hashes={}
for name,clause in [('missing-valid',r'requires \valid(entry);'),('missing-separation',r'requires \separated(entry, &systemTicks);')]:
 assert site['raw'].count(clause)==1;raw=site['raw'].replace(clause,'',1);changed=text[:site['start']]+raw+text[site['end']:];assert m.c_tokens(changed)==m.c_tokens(text);path=a.out/(name+'.c');path.write_text(changed);hashes[str(path)]=h(path)
 views.append({'name':name,'function':'arpChangeState','normalized_removed_clause':clause,'replacements':{str(source):str(path)},'original':str(source),'original_sha256':h(source),'control_sha256':h(path),'scope':'One existing C requirement removed in a diagnostic view; all other source/header/imported clauses and executable tokens retained. A surviving proof is an insensitive control, not a necessity claim.'})
sidecar=Path(c['sidecar']);text=sidecar.read_text();clause=r'requires \initialized(&systemTicks);';assert text.count(clause)==1;path=a.out/'missing-clock-initialization.acsl';path.write_text(text.replace(clause,'',1));hashes[str(path)]=h(path)
views.append({'name':'missing-clock-initialization','function':'osGetSystemTime','normalized_removed_clause':clause,'replacements':{str(sidecar):str(path)},'original':str(sidecar),'original_sha256':h(sidecar),'control_sha256':h(path),'scope':'Only the reused canonical clock initialization requirement removed; actual clock body unchanged. Global initialization/model facts may make this control insensitive; preserve that outcome.'})
(a.out/'controls.json').write_text(json.dumps({'views':views,'input_hashes':hashes,'reviewed':False,'accepted':False,'certified':False},indent=2)+'\n')
print(json.dumps({'controls':len(views),'source_only':True}))
