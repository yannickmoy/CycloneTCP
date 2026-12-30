"""Exact failed-freeze qualification; never converts it into an unchanged freeze."""
import argparse,pathlib,json,hashlib,shlex,os
p=argparse.ArgumentParser();p.add_argument('--evidence',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);a=p.parse_args();e=a.evidence.resolve();out=a.out.resolve();assert not out.exists();out.mkdir();expected=json.loads(pathlib.Path(__file__).with_name('expected-sdk-changes.json').read_text());f=e/'final3-full';before=json.loads((f/'inputs-before.json').read_text());after=json.loads((f/'inputs-after.json').read_text());changes={k:{'before':before.get(k),'after':after.get(k)} for k in set(before)|set(after) if before.get(k)!=after.get(k)};assert changes==expected and len(changes)==4
assert json.loads((f/'freeze.json').read_text())['unchanged'] is False;assert json.loads((f/'status.json').read_text())['exit']==0;assert json.loads((e/'final3-wrapper-status.json').read_text())['exit']==1
sha=lambda p:hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
for path,digest in after.items():assert sha(path)==digest,path
checks=[]
for row in json.loads((e/'final3/stages.json').read_text()):
 d=e/'final3'/row['name'];assert row['exit']==0 and (d/'run.json').is_file()
 for stem in ['inputs','analysis-inputs']:assert json.loads((d/(stem+'-before.json')).read_text())==json.loads((d/(stem+'-after.json')).read_text())
 deps=set(json.loads((d/'original-definition-exceptions.json').read_text())['active_dependencies']);audit_files=[]
 for name in ['normalize-audit.json','project-audit.json','analysis-audit.json']:
  q=d/name;z=json.loads(q.read_text());assert z.get('sources');deps.update(z['sources']);audit_files.append({'path':str(q),'sha256':sha(q)})
 assert not (set(changes)&deps)
 checks.append({'stage':row['name'],'active_and_audited_dependency_count':len(deps),'changed_sdk_intersection':[],'audit_sources':audit_files})
assert len(checks)==8
native=[]
for q in sorted((e/'native1').glob('*deps*/stdout.log')):
 tokens=shlex.split(q.read_text().replace('\\\n',' '));assert tokens[0]=='proof_inputs:'
 deps={str((pathlib.Path.cwd()/x).resolve()) if not pathlib.Path(x).is_absolute() else str(pathlib.Path(x).resolve()) for x in tokens[1:]};assert not (set(changes)&deps)
 native.append({'path':str(q),'sha256':sha(q),'dependency_count':len(deps),'changed_sdk_intersection':[]})
assert len(native)==8
result={'reviewed':False,'accepted':False,'certified':False,'outer_freeze_unchanged':False,'whole_declared_input_final_capture_closed_unchanged':False,'exact_unused_sdk_changes':changes,'all_other_declared_inputs_unchanged':True,'current_after_hashes_match':True,'inner_actual_input_freezes_unchanged':True,'actual_source_dependency_checks':checks,'native_dependency_checks':native,'qualification':'The complete all-SDK guard failed. These four headers are absent from recorded preprocessing/source dependencies; all other source/model/runtime hashes and actual inner freezes are unchanged. This qualification is not an unchanged outer freeze and does not grant acceptance.'}
(out/'qualification.json').write_text(json.dumps(result,indent=2)+'\n');os.sync();print('Exact four-file unused-SDK qualification recorded; outer freeze remains FAILED')
