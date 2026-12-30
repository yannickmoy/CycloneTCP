"""Read-only archive/current-source checks plus first policy and feature suite."""
from pathlib import Path
import argparse,json,hashlib,sys,os,subprocess,shlex,shutil
sys.dont_write_bytecode=True
p=argparse.ArgumentParser();p.add_argument('--assets',type=Path,required=True);p.add_argument('--validation',type=Path,required=True);p.add_argument('--out',type=Path,required=True);z=p.parse_args();R=Path.cwd();W=R.parent;A=z.assets.resolve();V=z.validation.resolve();O=z.out.resolve();O.mkdir();J=lambda p:json.loads(p.read_text());cache={}
def H(p):
 p=Path(p);s=p.stat();k=(str(p),s.st_size,s.st_mtime_ns,s.st_ctime_ns)
 if k not in cache:cache[k]=hashlib.sha256(p.read_bytes()).hexdigest()
 return cache[k]
def write(p,x):p.write_text(json.dumps(x,indent=2)+'\n')
prior=J(W/'tmp/tftp-client-io/audit-tests-02/prior-integrity.json')['manifests'];f=W/'tmp/tftp-client-io/final-seal/manifest.json';prior[str(f)]={'sha256':H(f)};prior_files={};records={}
for f,rec in prior.items():
 assert H(f)==rec['sha256'];files=J(Path(f))['files'];assert all(H(k)==h for k,h in files.items());prior_files.update(files);records[f]={'sha256':H(f),'files':len(files)}
write(O/'prior-integrity.json',{'manifests':records,'unique_files':len(prior_files),'all_unchanged':True})
D=Path(J(V/'summary.json')['phases']['final-wp']['assets']);M=J(D/'source-lineage.json');assert all(H(x['path'])==x['sha256']for x in M['files'].values());write(O/'current-source.json',M['files'])
sys.path.insert(0,str(R/'proof/frama-c/specs/tools'));import import_contracts as ic
identity={}
for rel,entry in M['files'].items():
 original=D/'original'/rel;candidate=D/'candidate'/rel;assert H(original)==entry['sha256'];assert ic.c_tokens(original.read_text())==ic.c_tokens(candidate.read_text());identity[rel]={'original_sha256':H(original),'candidate_sha256':H(candidate),'captured_original_bytes_equal':True,'original_candidate_bytes_equal':H(original)==H(candidate),'executable_tokens_equal':True}
write(O/'source-view-identity.json',identity)
write(O/'main-source-comparison.json',{rel:{'captured':x['sha256'],'current_main':H(Path('/home/moy/framac_by_llm_project')/rel if rel.startswith('Common/')else Path('/home/moy/framac_by_llm_project/CycloneTCP')/rel),'qualification':'Current comparison only; historical private source cannot absorb later main repairs.'}for rel,x in M['files'].items()})
captures={};all_argv=[]
for name in ['setup-01','import-01','assess-eva-01','assess-wp-01','native-01','setup-v2','import-v2','final-eva-01','final-wp-01','setup-v3','import-v3','final-eva-02','final-wp-02']:
 phase=A/name;sdk=A/(name+'-sdk');runtime=A/(name+'-runtime');assert J(phase/'status.json')['inputs_unchanged']and J(sdk/'status.json')['inputs_unchanged'];assert J(sdk/'status.json')['child_exit']==0 and J(runtime/'status.json')['exit']==0 and J(runtime/'freeze.json')['unchanged'];items={}
 for folder,stems in [(phase,['inputs','models']),(sdk,['inputs','sdk','installed']),(runtime,['inputs'])]:
  for stem in stems:
   x=J(folder/(stem+'-before.json'));assert x==J(folder/(stem+'-after.json'))and all(H(k)==h for k,h in x.items());items[str(folder)+'/'+stem]={'files':len(x),'before_sha256':H(folder/(stem+'-before.json')),'after_sha256':H(folder/(stem+'-after.json'))}
 captures[name]={'expected_child_exit':0,'captures':items,'qualification':'Capture equality does not imply individual analyzer stages succeeded.'}
 cs=J(phase/'commands.json');assert J(phase/'status.json')['commands']==len(cs)
 for rec in cs:
  folder=phase/rec['name'];assert rec==J(folder/'status.json')and rec['argv']==J(folder/'argv.json')
  if(folder/'command.txt').exists():assert(folder/'command.txt').read_text()==shlex.join(rec['argv'])+'\n'
  if(folder/'actual-inputs-before.json').exists():
   x=J(folder/'actual-inputs-before.json');assert x==J(folder/'actual-inputs-after.json')and all(H(k)==h for k,h in x.items())
  all_argv.append({'phase':name,**rec,'log_sha256':H(folder/'command.log')})
write(O/'all-phase-captures.json',captures);write(O/'all-phase-actual-argv.json',all_argv)
s=J(A/'setup-audit-01/summary.json');assert len(s['body_identities'])==46 and len(s['contracts'])==14 and len(s['global_identities'])==4;assert all(t['tokens_equal']for t in s['body_identities']);write(O/'setup-identity.json',s)
s2=J(A/'setup-audit-v3/summary.json');assert len(s2['body_identities'])==46 and len(s2['contracts'])==14;assert all(t['tokens_equal']for t in s2['body_identities']);write(O/'setup-v3-identity.json',s2)
initial=J(A/'initial-seal/manifest.json');assert all(H(k)==h for k,h in initial['files'].items());write(O/'initial-seal-verification.json',{'sha256':H(A/'initial-seal/manifest.json'),'count':len(initial['files']),'unchanged':True})
r1=J(A/'refinement1-seal/manifest.json');assert all(H(k)==h for k,h in r1['files'].items());write(O/'refinement1-seal-verification.json',{'sha256':H(A/'refinement1-seal/manifest.json'),'count':len(r1['files']),'unchanged':True})
con=J(A/'import-v3/consumption.json');assert con['source_body_tokens_unchanged']and len(con['matched'])==14 and all(x['normalized_interface_equal']for x in con['matched']);assert all(H(k)==h for k,h in con['view_inputs'].items());write(O/'importer-consumption.json',con)
write(O/'baseline-qualification.json',{'status':J(A/'baseline-01-audit/status.json'),'sdk_fingerprint':J(A/'baseline-01/run-inputs.json')['fingerprint'].get('sdk_input_sha256'),'qualification':'Original 15 s diagnostic baseline, both independent wall timeouts. Its lack of SDK/full runtime capture is not repaired retroactively.'})
reader_records={}
for folder in sorted(A.glob('*-record')):
 if folder==O or not(folder/'status.json').exists():continue
 st=J(folder/'status.json');expected_exit=2 if folder.name=='final-eva-review-01-record' else 0;assert st['exit']==expected_exit and st['inputs_unchanged']and st['installed_paths_unchanged'];before=J(folder/'inputs-before.json');assert before==J(folder/'inputs-after.json')and all(H(k)==h for k,h in before.items());assert J(folder/'installed-before.json')==J(folder/'installed-after.json');inv=J(folder/'invocation.json');argv=J(folder/'argv.json');assert inv['argv'][inv['argv'].index('--')+1:]==argv;reader_records[folder.name]={'argv':argv,'exit':st['exit'],'status_sha256':H(folder/'status.json'),'before_sha256':H(folder/'inputs-before.json'),'after_sha256':H(folder/'inputs-after.json'),'inputs':len(before)}
failed=A/'final-eva-review-01-record';assert 'error: unrecognized arguments: --tools' in (failed/'command.log').read_text();assert not(A/'final-eva-review-01').exists();assert J(A/'final-eva-review-02-record/status.json')['exit']==0
write(O/'reader-failure-qualification.json',{'failed_argv':J(failed/'argv.json'),'log_sha256':H(failed/'command.log'),'exit':2,'corrected_record':'final-eva-review-02-record','qualification':'Reader-only unsupported argument; no analysis retry. Failed output preserved, child output absent.'})
write(O/'recorded-readers.json',reader_records);write(O/'consumer-census.json',J(A/'consumers-01/consumers.json'))
checks=[];env=dict(os.environ);env['PYTHONDONTWRITEBYTECODE']='1'
def run(name,cmd):
 with(O/(name+'.log')).open('w')as stream:q=subprocess.run(cmd,cwd=R,env=env,stdout=stream,stderr=subprocess.STDOUT)
 rec={'name':name,'argv':cmd,'exit':q.returncode,'log_sha256':H(O/(name+'.log'))};checks.append(rec);write(O/'commands.json',checks);assert q.returncode==0,name
snap=O/'patch-snapshot';shutil.copytree(D/'original',snap);run('patch',['patch','--batch','--forward','-p1','-d',str(snap),'-i',str(D/'candidate.patch')]);assert all(H(snap/rel)==H(D/'candidate'/rel)for rel in M['files'])
def policy_inputs():return{str(f.resolve()):H(f)for f in(R/'proof/frama-c').rglob('*')if f.is_file()and f.suffix.lower()in{'.json','.yaml','.yml','.toml','.conf'}and not any(x.startswith('out-')or x in{'.git','__pycache__','.frama-c'}for x in f.relative_to(R/'proof/frama-c').parts)}
before=policy_inputs();write(O/'policy-inputs-before.json',before)
for name,folder,pattern,count in [('policy','proof/frama-c','test_proof_policy.py',31),('features','proof/frama-c/codebase','test_features.py',15)]:
 run(name,[sys.executable,'-B','-m','unittest','discover','-s',folder,'-p',pattern]);assert f'Ran {count} tests'in(O/(name+'.log')).read_text()
after=policy_inputs();write(O/'policy-inputs-after.json',after);assert before==after
write(O/'summary.json',{'prior_manifests':len(prior),'prior_files':len(prior_files),'annotation_patch_applies_to_captured_baseline':True,'tests':[31,15],'closed_phase_triples':len(captures),'all_phase_argv':len(all_argv),'reviewed':False,'accepted':False,'certified':False});print('Archive integrity, patch and first31+15tests pass')
