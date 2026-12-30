"""Read-only initial/final annotation and native identity audit."""
from pathlib import Path
import argparse,json,hashlib,difflib,sys
p=argparse.ArgumentParser();p.add_argument('--initial',type=Path,required=True);p.add_argument('--final',type=Path,required=True);p.add_argument('--initial-setup',type=Path,required=True);p.add_argument('--final-setup',type=Path,required=True);p.add_argument('--out',type=Path,required=True);z=p.parse_args();O=z.out.resolve();O.mkdir();A=z.initial.resolve();B=z.final.resolve();R=Path.cwd();J=lambda p:json.loads(p.read_text());H=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();sys.path.insert(0,str(R/'proof/frama-c/specs/tools'));import import_contracts as ic
m1=J(A/'source-lineage.json');m2=J(B/'source-lineage.json');assert m1['files']==m2['files']and m1['units']==m2['units']and m1['selected']==m2['selected'];changed=[f for f in m1['contracts']if m1['contracts'][f]!=m2['contracts'][f]];assert changed==['tftpClientFlushFile'];a=m1['contracts'][changed[0]];b=m2['contracts'][changed[0]];extra='  ensures state_preserved: context->state == \\old(context->state);\n  ensures state_storage: \\valid_read(&context->state);\n  ensures state_initialized: \\initialized(&context->state);\n';assert b.count(extra)==2 and b.replace(extra,'')==a
for n in ['callers.c','negative.c','native.c','backends.c','profile_guard.c']:assert H(A/n)==H(B/n)
diffs={}
for view in ['original','candidate','false']:
 for f in (A/view).rglob('*'):
  if not f.is_file():continue
  rel=f.relative_to(A);g=B/rel;assert ic.c_tokens(f.read_text())==ic.c_tokens(g.read_text())
  if H(f)!=H(g):diffs[str(rel)]=''.join(difflib.unified_diff(f.read_text().splitlines(True),g.read_text().splitlines(True),fromfile='v1/'+str(rel),tofile='v2/'+str(rel)))
assert set(diffs)=={v+'/tftp/'+f for v in ['candidate','false']for f in ['tftp_client.c','tftp_client.h','tftp_client-unit.c']}
x=J(z.initial_setup/'summary.json');y=J(z.final_setup/'summary.json');assert len(x['body_identities'])==len(y['body_identities'])==46;identities=[]
for before,after in zip(x['body_identities'],y['body_identities']):
 assert (before['view'],before['function'],before['body_tokens_sha256'])==(after['view'],after['function'],after['body_tokens_sha256']);identities.append({'view':before['view'],'function':before['function'],'body_tokens_sha256':before['body_tokens_sha256'],'initial_whole':before['whole'],'final_whole':after['whole'],'initial_raw_sha256':before['whole_sha256'],'final_raw_sha256':after['whole_sha256'],'preprocessing_byte_identity':before['whole_sha256']==after['whole_sha256'],'token_identity':True})
er=J(B/'error-refinement.json');assert er['interfaces_unchanged']and er['helper_bodies_and_annotations_unchanged'];assert all(H(Path(er['previous_assets'])/k)==h for k,h in er['previous_files'].items())
result={'second_refinement':er,'changed_contracts':changed,'added_quiet_postconditions':6,'requires_unchanged':True,'helper_interfaces_unchanged':True,'fixtures_unchanged':True,'native_body_identity':identities,'exact_diffs':diffs,'body_annotations':J(B/'body-refinement.json'),'qualification':'Native observations remain finite initial-view executions; preprocessing/body identity only supports executable equivalence. Added guarantees/invariant/frame remain actual new proof obligations. Body-refinement interfaces_unchanged is relative to assets-v2-base, not initial assets-01. No success/provider bridge.','reviewed':False,'accepted':False,'certified':False};(O/'summary.json').write_text(json.dumps(result,indent=2)+'\n');print(len(diffs),len(identities))
