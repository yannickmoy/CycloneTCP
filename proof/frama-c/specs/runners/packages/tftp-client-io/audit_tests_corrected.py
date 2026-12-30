"""Fresh archive/source/capture audit and first policy/feature tests; no analyzer replay."""
from pathlib import Path
import argparse,json,hashlib,sys,os,subprocess,shlex,shutil
sys.dont_write_bytecode=True
p=argparse.ArgumentParser();p.add_argument('--assets',type=Path,required=True);p.add_argument('--validation',type=Path,required=True);p.add_argument('--out',type=Path,required=True);z=p.parse_args();R=Path.cwd();W=R.parent;A=z.assets.resolve();V=z.validation.resolve();O=z.out.resolve();O.mkdir();J=lambda p:json.loads(p.read_text());cache={}
def H(p):
 p=Path(p);s=p.stat();k=(str(p),s.st_size,s.st_mtime_ns,s.st_ctime_ns)
 if k not in cache:cache[k]=hashlib.sha256(p.read_bytes()).hexdigest()
 return cache[k]
def write(p,x):p.write_text(json.dumps(x,indent=2)+'\n')
prior=J(W/'tmp/tftp-client-error-data/audit-tests-01/prior-integrity.json')['manifests'];f=W/'tmp/tftp-client-error-data/final-seal/manifest.json';prior[str(f)]={'sha256':H(f)};prior_files={};records={}
for f,rec in prior.items():
 assert H(f)==rec['sha256'];files=J(Path(f))['files'];assert all(H(k)==h for k,h in files.items());prior_files.update(files);records[f]={'sha256':H(f),'files':len(files)}
write(O/'prior-integrity.json',{'manifests':records,'unique_files':len(prior_files),'all_unchanged':True})
D=Path(J(V/'summary.json')['phases']['final-wp']['assets']);M=J(D/'source-lineage.json');assert all(H(x['path'])==x['sha256']for x in M['files'].values());write(O/'current-source.json',M['files'])
sys.path.insert(0,str(R/'proof/frama-c/specs/tools'));import import_contracts as ic
identity={}
for assets in [A/'assets-01',D]:
 lineage=J(assets/'source-lineage.json');rows={}
 for rel,entry in lineage['files'].items():
  original=assets/'original'/rel;candidate=assets/'candidate'/rel;assert H(original)==entry['sha256'];assert ic.c_tokens(original.read_text())==ic.c_tokens(candidate.read_text());rows[rel]={'original_sha256':H(original),'candidate_sha256':H(candidate),'captured_original_bytes_equal':True,'original_candidate_bytes_equal':H(original)==H(candidate),'executable_tokens_equal':True}
 identity[str(assets)]=rows
write(O/'source-view-identity.json',identity)
write(O/'main-source-comparison.json',{rel:{'captured':x['sha256'],'current_main':H(Path('/home/moy/framac_by_llm_project')/rel if rel.startswith('Common/')else Path('/home/moy/framac_by_llm_project/CycloneTCP')/rel),'qualification':'Current comparison only; historical captures identify private source and cannot absorb later repairs.'}for rel,x in M['files'].items()})
captures={};all_argv=[]
for name in ['setup-01','import-01','assess-eva-01','assess-wp-01','native-01','setup-final-01','import-final-01','final-eva-01','final-wp-01']:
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
for name in ['setup-audit-01','setup-final-audit-01']:
 s=J(A/name/'summary.json');assert len(s['body_identities'])==40 and len(s['contracts'])==13 and len(s['global_identities'])==4;assert all(t['tokens_equal']for t in s['body_identities']);write(O/(name+'.json'),s)
transfer=[]
for view in ['original','candidate']:
 for rel in M['units']:
  for suffix in ['whole-pp','unit-pp']:
   name=view+'-'+rel.replace('/','_')+'-'+suffix;old=A/'setup-01'/name/'command.log';new=A/'setup-final-01'/name/'command.log';assert H(old)==H(new),(name,'preprocessor bytes changed');transfer.append({'view':view,'unit':rel,'kind':suffix,'initial':str(old),'final':str(new),'sha256':H(old),'bytes_equal':True})
for name in ['native.c','backends.c','profile_guard.c']:assert H(A/'assets-01'/name)==H(D/name)
write(O/'native-final-executable-identity.json',{'preprocessing':transfer,'qualification':'All original/candidate native preprocessing and native fixtures are byte-identical across From-only target revision. Native was run once per view on initial annotation snapshot; no formal or universal theorem is transferred.'})
initial=J(A/'initial-seal-01/seal.json');assert all(H(k)==h for k,h in initial['files'].items());write(O/'initial-seal-integrity.json',{'sha256':H(A/'initial-seal-01/seal.json'),'files':len(initial['files']),'unchanged':True})
con=J(A/'import-final-01/consumption.json');assert con['source_body_tokens_unchanged']and len(con['matched'])==13 and all(x['normalized_interface_equal']for x in con['matched']);assert all(H(k)==h for k,h in con['view_inputs'].items());write(O/'importer-consumption.json',con)
write(O/'baseline-qualification.json',{'status':J(A/'baseline-01-audit/status.json'),'sdk_fingerprint':J(A/'baseline-01/run-inputs.json')['fingerprint'].get('sdk_input_sha256'),'qualification':'Original 15 s diagnostic baseline, both independent wall timeouts. Its lack of SDK/full runtime capture is not repaired retroactively.'})
from journal_guard import journal_delta
reader_records={}
failed=A/'audit-tests-01-record';fst=J(failed/'status.json');assert fst['exit']==1 and fst['inputs_unchanged']and fst['installed_paths_unchanged'];flog=(failed/'command.log').read_text();assert 'audit_tests.py' in flog and 'AssertionError' in flog and 'assert set(changed)<={allowed}' in flog
assert all(not(A/'audit-tests-01'/n).exists()for n in ['commands.json','policy.log','features.log','summary.json'])
write(O/'failed-audit-history.json',{'record':str(failed),'status_sha256':H(failed/'status.json'),'log_sha256':H(failed/'command.log'),'reader':str(R/'proof/frama-c/specs/runners/packages/tftp-client-io/audit_tests.py'),'reader_sha256':H(R/'proof/frama-c/specs/runners/packages/tftp-client-io/audit_tests.py'),'qualification':'Preserved failed audit before patch/policy/feature commands. The first failing historical current-input check was an append-only final-sequence journal, not a source/model drift. No proof/native/validator retry and no earlier policy/feature invocation.'})
for folder in sorted(A.glob('*-record')):
 if folder==O or not(folder/'status.json').exists():continue
 st=J(folder/'status.json');assert st['exit']==(1 if folder==failed else 0)and st['inputs_unchanged']and st['installed_paths_unchanged'];before=J(folder/'inputs-before.json');assert before==J(folder/'inputs-after.json');changed={k:{'recorded':h,'current':H(k)}for k,h in before.items()if H(k)!=h};allowed=str(Path('/home/moy/framac_by_llm_project/CycloneTCP/proof/frama-c/specs/contracts/catalog.json'));deltas={}
 for key,delta in changed.items():
  if key==allowed:
   assert folder.name=='retained-contracts-01-record'and J(A/'retained-contracts-01/summary.json')['catalog_sha256']==before[allowed];deltas[key]={'kind':'historical main catalog lookup','hashes':delta}
  else:deltas[key]={'kind':'append-only controller journal','audit':journal_delta(A,folder,key,before[key],J)}
 assert J(folder/'installed-before.json')==J(folder/'installed-after.json');inv=J(folder/'invocation.json');argv=J(folder/'argv.json');assert inv['argv'][inv['argv'].index('--')+1:]==argv;reader_records[folder.name]={'argv':argv,'exit':st['exit'],'classification':'preserved failed audit' if folder==failed else 'completed reader','status_sha256':H(folder/'status.json'),'before_sha256':H(folder/'inputs-before.json'),'after_sha256':H(folder/'inputs-after.json'),'inputs':len(before),'qualified_current_deltas':deltas,'qualification':'Every source/model/config input must match. Only exact hash-bound append-only controller prefixes and an explicitly qualified historical main-catalog lookup can differ currently.'}
write(O/'recorded-readers.json',reader_records);write(O/'consumer-census.json',J(A/'consumers-01/consumers.json'))
fix=R/'fixes/tftp-read-file-counter-alias';fm=J(fix/'manifest.json');assert all(H(k)==h for k,h in fm['files'].items());repair=J(A/'counter-repair-audit-01/summary.json');assert repair['confirmed'] and repair['patch_sha256']==H(fix/'repair.patch');write(O/'counter-repair.json',{'fix_manifest':str(fix/'manifest.json'),'fix_manifest_sha256':H(fix/'manifest.json'),'fix_files':len(fm['files']),'separate_native_audit':repair,'qualification':'Original-source proof snapshots unchanged. Native repair evidence is separate; repaired-body formal revalidation pending.'})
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
