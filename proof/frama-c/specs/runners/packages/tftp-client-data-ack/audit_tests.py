"""Read-only package/prior integrity, current captured sources and first policy tests."""
from pathlib import Path
import argparse,json,hashlib,sys,os,subprocess,shlex,shutil
sys.dont_write_bytecode=True
p=argparse.ArgumentParser();p.add_argument('--assets',type=Path,required=True);p.add_argument('--validation',type=Path,required=True);p.add_argument('--out',type=Path,required=True);z=p.parse_args();R=Path.cwd();W=R.parent;A=z.assets.resolve();V=z.validation.resolve();O=z.out.resolve();O.mkdir();J=lambda p:json.loads(p.read_text());cache={}
def H(p):
 p=Path(p);s=p.stat();k=(str(p),s.st_size,s.st_mtime_ns,s.st_ctime_ns)
 if k not in cache:cache[k]=hashlib.sha256(p.read_bytes()).hexdigest()
 return cache[k]
def write(p,x):p.write_text(json.dumps(x,indent=2)+'\n')
prior=J(W/'tmp/tftp-client-requests/audit-tests-01/prior-integrity.json')['manifests'];f=W/'tmp/tftp-client-requests/final-seal/manifest.json';prior[str(f)]={'sha256':H(f)};prior_files={};records={}
for f,rec in prior.items():
 assert H(f)==rec['sha256'];files=J(Path(f))['files'];assert all(H(k)==h for k,h in files.items());prior_files.update(files);records[f]={'sha256':H(f),'files':len(files)}
write(O/'prior-integrity.json',{'manifests':records,'unique_files':len(prior_files),'all_unchanged':True})
D=Path(J(V/'summary.json')['phases']['final-wp']['assets']);M=J(D/'source-lineage.json');assert all(H(x['path'])==x['sha256']for x in M['files'].values());write(O/'current-source.json',M['files'])
sys.path.insert(0,str(R/'proof/frama-c/specs/tools'));import import_contracts as ic
identity={}
for assets in [A/'assets-01',A/'assets-02',D]:
 lineage=J(assets/'source-lineage.json');rows={}
 for rel,entry in lineage['files'].items():
  original=assets/'original'/rel;candidate=assets/'candidate'/rel;assert H(original)==entry['sha256'];assert ic.c_tokens(original.read_text())==ic.c_tokens(candidate.read_text());rows[rel]={'original_sha256':H(original),'candidate_sha256':H(candidate),'source_bytes_equal':True,'executable_tokens_equal':True}
 identity[str(assets)]=rows
write(O/'source-view-identity.json',identity)
write(O/'main-source-comparison.json',{rel:{'captured':x['sha256'],'current_main':H(Path('/home/moy/framac_by_llm_project')/rel if rel.startswith('Common/')else Path('/home/moy/framac_by_llm_project/CycloneTCP')/rel),'qualification':'Current comparison only; historical captures identify their private source.'}for rel,x in M['files'].items()})
captures={};all_argv=[]
for name in ['setup-01','setup-02','import-01','import-02','assess-eva-01','assess-wp-01','native-01','setup-final-01','import-final-01','final-eva-01','final-wp-01']:
 phase=A/name;sdk=A/(name+'-sdk');runtime=A/(name+'-runtime');expected=1 if name=='import-01'else 0
 assert J(phase/'status.json')['inputs_unchanged']and J(sdk/'status.json')['inputs_unchanged'];assert J(sdk/'status.json')['child_exit']==expected and J(runtime/'status.json')['exit']==expected and J(runtime/'freeze.json')['unchanged'];items={}
 for folder,stems in [(phase,['inputs','models']),(sdk,['inputs','sdk','installed']),(runtime,['inputs'])]:
  for stem in stems:
   x=J(folder/(stem+'-before.json'));assert x==J(folder/(stem+'-after.json'))and all(H(k)==h for k,h in x.items());items[str(folder)+'/'+stem]={'files':len(x),'before_sha256':H(folder/(stem+'-before.json')),'after_sha256':H(folder/(stem+'-after.json'))}
 captures[name]={'expected_child_exit':expected,'captures':items,'qualification':'Capture equality does not imply all child command stages succeeded.'}
 cs=J(phase/'commands.json');assert J(phase/'status.json')['commands']==len(cs)
 for rec in cs:
  folder=phase/rec['name'];assert rec==J(folder/'status.json')and rec['argv']==J(folder/'argv.json')
  if(folder/'command.txt').exists():assert(folder/'command.txt').read_text()==shlex.join(rec['argv'])+'\n'
  if(folder/'actual-inputs-before.json').exists():
   x=J(folder/'actual-inputs-before.json');assert x==J(folder/'actual-inputs-after.json')and all(H(k)==h for k,h in x.items())
  all_argv.append({'phase':name,**rec,'log_sha256':H(folder/'command.log')})
write(O/'all-phase-captures.json',captures);write(O/'all-phase-actual-argv.json',all_argv)
setup=J(A/'setup-audit-02/summary.json');assert len(setup['body_identities'])==40 and len(setup['contracts'])==7 and len(setup['global_identities'])==4;assert all(t['tokens_equal']for t in setup['body_identities']);write(O/'setup-body-contracts.json',setup)
final_setup=J(A/'setup-final-audit-01/summary.json');assert len(final_setup['body_identities'])==40 and len(final_setup['contracts'])==7 and len(final_setup['global_identities'])==4
native_transfer=[]
for view in ['original','candidate']:
 for rel in M['units']:
  for suffix in ['whole-pp','unit-pp']:
   name=view+'-'+rel.replace('/','_')+'-'+suffix;old=A/'setup-02'/name/'command.log';new=A/'setup-final-01'/name/'command.log';assert H(old)==H(new),(name,'preprocessor bytes changed');native_transfer.append({'view':view,'unit':rel,'kind':suffix,'initial':str(old),'final':str(new),'sha256':H(old),'bytes_equal':True})
for n in ['native.c','backends.c','profile_guard.c']:assert H(A/'assets-02'/n)==H(D/n)
write(O/'native-final-executable-identity.json',{'preprocessing':native_transfer,'qualification':'Native program ran once on initial annotation views. The final change is an ACSL dependency only: full measured preprocessing bytes and native fixture/backends/profile bytes are identical. Formal evidence stays snapshot-specific; no native test or clock theorem is promoted into a proof.'})
initial=J(A/'initial-seal.json');assert all(H(k)==h for k,h in initial['files'].items());write(O/'initial-seal-integrity.json',{'sha256':H(A/'initial-seal.json'),'files':len(initial['files']),'unchanged':True})

con=J(A/'import-final-01/consumption.json');assert con['source_body_tokens_unchanged']and len(con['matched'])==7 and all(x['normalized_interface_equal']for x in con['matched']);assert all(H(k)==h for k,h in con['view_inputs'].items());assert {'size_t','uint16_t'}<=set(con['scalar_cast_audit']);write(O/'importer-consumption.json',con)
failures={'baseline':J(A/'baseline-01-audit/status.json'),'preparation':J(A/'preparation-check-failure.json'),'setup-01':J(A/'setup-01/status.json'),'fixture-correction':J(A/'fixture-correction.json'),'import-01':J(A/'import-01-qualification.json'),'baseline_sdk_absent':J(A/'baseline-01/run-inputs.json')['fingerprint'].get('sdk_input_sha256')};assert len(failures['setup-01']['failed_commands'])==5;write(O/'preserved-failures.json',failures)
reader_records={}
for name in ['materialize-01-record','materialize-02-record','setup-audit-02-record','compare-import-01-record','inspect-assessment-01-record','materialize-final-01-record','setup-final-audit-01-record','native-transfer-01-record','inspect-final-eva-01-record','consumers-01-record','consumers-02-record','validation-01-record']:
 folder=A/name;st=J(folder/'status.json');expected_exit=1 if name=='consumers-01-record'else 0;assert st['exit']==expected_exit and st['inputs_unchanged']and st['installed_paths_unchanged'];before=J(folder/'inputs-before.json');assert before==J(folder/'inputs-after.json')and all(H(k)==h for k,h in before.items());assert J(folder/'installed-before.json')==J(folder/'installed-after.json');inv=J(folder/'invocation.json');argv=J(folder/'argv.json');assert inv['argv'][inv['argv'].index('--')+1:]==argv;reader_records[name]={'expected_exit':expected_exit,'qualification':'Preserved lexical-reader UTF8 decoding failure; no proof/native failure or rerun.'if expected_exit else'Closed read-only metadata/validation record.','argv':argv,'status_sha256':H(folder/'status.json'),'before_sha256':H(folder/'inputs-before.json'),'after_sha256':H(folder/'inputs-after.json'),'inputs':len(before)}
write(O/'recorded-readers.json',reader_records)
write(O/'consumer-census.json',J(A/'consumers-02/consumers.json'))
write(O/'consumer-reader-failure.json',{'status':J(A/'consumers-01-record/status.json'),'log_sha256':H(A/'consumers-01-record/command.log'),'log':(A/'consumers-01-record/command.log').read_text(),'qualification':'Lossless Latin-1 byte mapping and physical LF line indexing in successor reader only. No production/source/analysis change.'})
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
