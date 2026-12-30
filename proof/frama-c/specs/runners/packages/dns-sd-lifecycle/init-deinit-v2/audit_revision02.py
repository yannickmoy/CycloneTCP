"""Read-only initial/refined interface, source, loop and actual-global-closure comparison."""
from pathlib import Path
import argparse,hashlib,importlib.util,json,re,sys

def h(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def main():
 p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);p.add_argument('--old-view',type=Path,required=True);p.add_argument('--new-view',type=Path,required=True);p.add_argument('--old-contract',type=Path,required=True);p.add_argument('--new-contract',type=Path,required=True);p.add_argument('--loop',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();assert not a.out.exists();tools=a.root/'proof/frama-c/specs/tools';sys.path.insert(0,str(tools));spec=importlib.util.spec_from_file_location('checked',tools/'import_contracts.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
 old={x['function']:re.sub(r'\s+',' ',x['body']).strip()for x in m.extract((a.old_view/'imported.c').read_text())};new={x['function']:re.sub(r'\s+',' ',x['body']).strip()for x in m.extract((a.new_view/'imported.c').read_text())};assert len(old)==501 and len(new)==530 and set(old)<=set(new);changed={n:{'old':old[n],'new':new[n]}for n in old if old[n]!=new[n]};assert set(changed)=={'dnsSdResponderInit','dnsSdResponderDeinit'}
 source_identity=[]
 for repo in ['CycloneTCP','Common','CycloneCRYPTO','CycloneSSL']:
  for x in (a.old_view/'candidate'/repo).rglob('*'):
   if x.is_file()and x.suffix in ['.c','.h']:
    rel=x.relative_to(a.old_view/'candidate');y=a.new_view/'candidate'/rel;assert y.is_file();assert m.c_tokens(x.read_text(errors='surrogateescape'))==m.c_tokens(y.read_text(errors='surrogateescape'));source_identity.append({'path':str(rel),'old_sha256':h(x),'new_sha256':h(y),'tokens_equal':True})
 assert len(source_identity)==3372
 oldlines=a.old_contract.read_text().splitlines();newlines=a.new_contract.read_text().splitlines();assert len(oldlines)==len(newlines);deltas=[{'line':i,'old':x,'new':y}for i,(x,y)in enumerate(zip(oldlines,newlines),1)if x!=y];assert len(deltas)==5
 for d in deltas:
  x=d['old'];y=d['new'];assert 'assigns'in x and '\\from'in x and y.startswith(x[:-1]+', indirect:') and y.endswith(';')
 added={n:new[n]for n in new.keys()-old.keys()};catpath=a.root/'proof/frama-c/specs/contracts/catalog.json';cat=json.loads(catpath.read_text());bindings=[];seen=set()
 for entry in cat['entries']:
  sites=[r for r in entry['contracts']if r['function']in added]
  if not sites:continue
  source=a.root.parent/entry['repository']/entry['source'];template=catpath.parent/entry['template'];assert h(source)==entry['source_sha256']and h(template)==entry['template_sha256'];txt=source.read_text()
  for row in sites:assert hashlib.sha256(txt[row['start']:row['end']].encode()).hexdigest()==row['raw_sha256'];seen.add(row['function'])
  bindings.append({'source':str(source),'source_sha256':h(source),'template':str(template),'template_sha256':h(template),'sites':sites})
 assert seen==set(added)
 source=a.root/'core/socket.c';txt=source.read_text();start=txt.index('const SocketMsg SOCKET_DEFAULT_MSG =');end=txt.index('\n};',start)+3;assert h(source)==h(a.new_view/'candidate/CycloneTCP/core/socket.c')
 text=(a.new_view/'candidate/CycloneTCP/dns_sd/dns_sd_responder.c').read_text();assert text.count(a.loop.read_text())==1;normalized=(a.new_view/'imported.c').read_text()
 labels=re.findall(r'loop invariant (\w+):',a.loop.read_text());assert len(labels)==8
 for label in labels:assert len(re.findall(r'loop\s+invariant\s+'+re.escape(label)+r'\s*:',normalized))==1
 assert 'loop variant'in normalized
 result={'old_view':str(a.old_view),'new_view':str(a.new_view),'old_interfaces':501,'new_interfaces':530,'changed_primary_interfaces':changed,'additional_interfaces':added,'additional_canonical_bindings':bindings,'source_identity':source_identity,'contract_line_deltas':deltas,'body_annotation':{'path':str(a.loop),'sha256':h(a.loop),'invariant_labels':labels,'normalized_source_sha256':h(a.new_view/'imported.c'),'normalized_loop':re.findall(r'/\*@\s*loop\s+invariant\s+index_bounds:.*?\*/',normalized,re.S),'scope':'Every invariant/frame/variant is a checked obligation; no hypothesis acceptance or initialization bridge.'},'actual_constant_definition':{'source':str(source),'source_sha256':h(source),'text':txt[start:end],'initializer_sha256':hashlib.sha256(txt[start:end].encode()).hexdigest()},'scope':'Five From lines only, old direct categories retained with explicit additional indirect allowances. Requirements/posts/helpers unchanged. One checked Init loop block. Actual socket.c resolves formerly external unused default-message global and exposes29 unchanged canonical interfaces; these new interfaces are not proved or invoked by selected lifecycle paths. Initial formal/native remain distinct; executable identity does not transfer formal counts.','reviewed':False,'accepted':False,'certified':False};a.out.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({'source_files':len(source_identity),'old_interfaces':501,'new_interfaces':530,'changed_primary':2,'new_unproved_interfaces':len(added),'invariants':len(labels)}))
if __name__=='__main__':main()
