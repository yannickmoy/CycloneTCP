"""One mapped dependency-only revision, after the initial fixed phase closes."""
from pathlib import Path
import json,hashlib,shutil,difflib,ast
R=Path.cwd();W=R.parent;A=W/'tmp/tftp-client-io';P=R/'proof/frama-c/specs/runners/packages/tftp-client-io';C=R/'proof/frama-c/specs/contracts/packages/tftp-client-io';V=C/'v2';assert not V.exists()
J=lambda p:json.loads(p.read_text());H=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
for phase in ['setup-01','import-01','assess-eva-01','assess-wp-01','native-01']:
 assert J(A/(phase+'-runtime')/'freeze.json')['unchanged'] and J(A/(phase+'-runtime')/'status.json')['exit']==0
 assert J(A/(phase+'-sdk')/'status.json')['inputs_unchanged']and J(A/(phase+'-sdk')/'status.json')['child_exit']==0
 assert J(A/phase/'status.json')['inputs_unchanged']
assert J(A/'initial-seal-01/seal.json')['files'];assert all(H(Path(k))==v for k,v in J(A/'initial-seal-01/seal.json')['files'].items())
V.mkdir();mapping={}
changes={'tftpClientWriteFile':[(r'assigns *written \from indirect:written;',r'assigns *written \from indirect:context, indirect:data, indirect:length, indirect:written;'),(r'assigns \result \from indirect:context, indirect:length, indirect:written;',r'assigns \result \from indirect:context, indirect:data, indirect:length, indirect:written;')],'tftpClientReadFile':[(r'assigns *received \from indirect:received;',r'assigns *received \from indirect:context, indirect:data, indirect:received;')]}
for f in sorted(C.glob('*.acsl.in')):
 s=f.read_text();n=f.name.removesuffix('.acsl.in');t=s
 for before,after in changes.get(n,[]):
  # Write result occurs in both zero behaviors. Its shared dependency set is
  # corrected consistently; no branch requirement or guarantee changes.
  assert t.count(before)==(2 if n=='tftpClientWriteFile'and '\\result'in before else 1),(n,before,t.count(before))
  t=t.replace(before,after)
 target=V/f.name;target.write_text(t);mapping[n]={'old':str(f),'new':str(target),'old_sha256':H(f),'new_sha256':H(target),'diff':''.join(difflib.unified_diff(s.splitlines(True),t.splitlines(True),fromfile=str(f),tofile=str(target))),'changed':s!=t}
assert sum(x['changed']for x in mapping.values())==2
record={'revision':'v2','mapping':mapping,'cause':'Initial finite zero entry From computes indirect context/data/length/written for Write count and indirect context/data for Read count; three observed Unknown rows. The no-count Write zero result uses the same conservative guard dependencies.','qualification':'Conservative relaxation of allowed indirect control dependencies, not proof that the old constant-zero behavioral dependency was semantically false. From overapproximation and functional value independence are distinct.','changed_domains':False,'changed_storage_requirements':False,'changed_functional_postconditions':False,'changed_executable_bodies':False,'unchanged_helpers':11,'final_combined_selection':{'target_body_contexts':['proofWriteFull','proofReadCopy'],'other_contexts':'Fresh post-Eva wrapper-only checks; not target-body proof or general caller coverage.','reason':'Initial loaded-context target selection repeats global unresolved target obligations even at zero/NULL entries. Final selected functions still each receive fresh independent and one fresh target-containing Eva→WP check.'},'final_support_policy':'Do not rerun identical unchanged helper schedules; initial source-bound diagnostics remain unresolved, not final certificates. Both selected target modes and affected target controls are fresh.','affected_consumers':['direct API entry fixtures; no ordinary internal source callers found'],'status':'candidate','canonical_integration':'Root-owned; lane-local version is not project-wide reuse.','reviewed':False,'accepted':False,'certified':False}
(P/'from-refinement.json').write_text(json.dumps(record,indent=2)+'\n')
s=(P/'run_imported.py').read_text();start=s.index('  # Fresh support checks');end=s.index("  wp('false-targets'",start);s=s[:start]+"  # Eleven helper interfaces/bodies are unchanged. Preserve their initial\n  # diagnostics as unresolved dependencies; no final helper certificate transfer.\n"+s[end:];s=s.replace("choices=['assess-eva','assess-wp','final-eva','final-wp']","choices=['final-eva','final-wp']");s=s.replace("','.join([f,*scopes[f]]),load=state","','.join([f,*(scopes[f] if f in ['proofWriteFull','proofReadCopy'] else [])]),load=state");(P/'run_imported_final.py').write_text(s)
s=(P/'run_phase_v4.py').read_text().replace("else 'run_imported.py'","else 'run_imported_final.py'").replace("['run_imported.py','run_imported_v3.py']","['run_imported_final.py']");(P/'run_phase_final.py').write_text(s)
for name,pre in [('run_imported_final.py','run_imported.py'),('run_phase_final.py','run_phase_v4.py')]:
 ast.parse((P/name).read_text());(P/(name+'.diff')).write_text(''.join(difflib.unified_diff((P/pre).read_text().splitlines(True),(P/name).read_text().splitlines(True),fromfile=str(P/pre),tofile=str(P/name))))
print('Prepared one From-only revision; no proof or materialization executed.')
