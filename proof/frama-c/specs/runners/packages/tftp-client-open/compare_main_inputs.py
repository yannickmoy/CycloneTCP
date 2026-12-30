"""Read-only current-main source/header comparison for the private tested repair."""
import argparse,pathlib,json,hashlib,sys
p=argparse.ArgumentParser();p.add_argument('--assets',type=pathlib.Path,required=True);p.add_argument('--main',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);z=p.parse_args();A=z.assets.resolve();R=pathlib.Path.cwd();W=R.parent;M=z.main.resolve();O=z.out.resolve();O.mkdir();J=lambda p:json.loads(p.read_text());H=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
old=J(A/'assets-01/source-lineage.json');new=J(A/'assets-02/source-lineage.json');deps=J(A/'setup-audit-03/summary.json')['dependencies']['original'];mapped={};skipped={}
for f,h in deps.items():
 src=pathlib.Path(f);assert H(src)==h
 if src.suffix!='.h':continue
 rel=None;project='CycloneTCP'
 if src.is_relative_to(A/'assets-02/original'):
  rel=src.relative_to(A/'assets-02/original')
  if rel.parts[0]=='Common':project='Common';rel=pathlib.Path(*rel.parts[1:])
 elif src.is_relative_to(R):rel=src.relative_to(R)
 else:
  for sibling in ['Common','CycloneCRYPTO','CycloneSSL']:
   if src.is_relative_to(W/sibling):project=sibling;rel=src.relative_to(W/sibling);break
 if rel is None:skipped[f]={'sha256':h,'scope':'Captured generated/system header, without a current-main source counterpart.'};continue
 dst=(M if project=='CycloneTCP'else M.parent/project)/rel;assert dst.is_file(),dst
 mapped[f]={'captured_sha256':h,'current_main_path':str(dst),'current_main_sha256':H(dst),'byte_equal':h==H(dst)}
source={}
for rel,x in old['files'].items():
 dst=(M.parent if rel.startswith('Common/')else M)/rel;current=H(dst);before=x['sha256'];after=new['files'][rel]['sha256'];source[rel]={'current_main_path':str(dst),'current_main_sha256':current,'captured_before':before,'private_final':after,'matches_captured_before':current==before,'matches_private_final':current==after,'qualification':'Intended OpenFile repair delta'if rel=='tftp/tftp_client.c'else'Selected unchanged source/header'}
inputs={x['current_main_path']:x['current_main_sha256']for x in [*mapped.values(),*source.values()]};after={f:H(pathlib.Path(f))for f in inputs};assert inputs==after
(O/'current-main-before.json').write_text(json.dumps(inputs,indent=2)+'\n');(O/'current-main-after.json').write_text(json.dumps(after,indent=2)+'\n')
result={'selected_sources':source,'consumed_project_headers':mapped,'unmapped_generated_system_headers':skipped,'source_conflicts':[f for f,x in source.items()if not(x['matches_captured_before']or x['matches_private_final'])],'header_differences':[f for f,x in mapped.items()if not x['byte_equal']],'inputs_unchanged':True,'scope':'Current-main read-only comparison. Fresh native execution remains the captured private repaired-body run; byte equality is not a universal proof or main integration. All generated config and installed headers remain explicitly source-bound.','reviewed':False,'accepted':False,'certified':False};(O/'summary.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({'selected_sources':len(source),'consumed_project_headers':len(mapped),'source_conflicts':result['source_conflicts'],'header_differences':result['header_differences'],'current_main_unchanged':True}))
