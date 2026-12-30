import pathlib,json,hashlib,argparse,subprocess,sys,os,re,shutil
sys.dont_write_bytecode=True
p=argparse.ArgumentParser();p.add_argument('--assets',type=pathlib.Path,required=True);p.add_argument('--validation',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);z=p.parse_args();R=pathlib.Path.cwd();W=R.parent;A=z.assets.resolve();V=z.validation.resolve();O=z.out.resolve();O.mkdir();J=lambda p:json.loads(p.read_text());cache={}
def H(p):
 p=pathlib.Path(p);s=p.stat();k=(str(p),s.st_size,s.st_mtime_ns,s.st_ctime_ns)
 if k not in cache:cache[k]=hashlib.sha256(p.read_bytes()).hexdigest()
 return cache[k]
def write(p,x):p.write_text(json.dumps(x,indent=2)+'\n')
prior=J(W/'tmp/dhcpv6-message-debug/prior-seals.json')
for f in [W/'tmp/dhcpv6-message-debug/final-seal/manifest.json',W/'tmp/dhcp-fix-integration-20261229/final-seal/manifest.json']:prior[str(f)]=H(f)
prior[str(pathlib.Path('/home/moy/framac-proof-evidence/dhcpv6-combined-integration-20261230/final-manifest.json'))]=H(pathlib.Path('/home/moy/framac-proof-evidence/dhcpv6-combined-integration-20261230/final-manifest.json'))
prior[str(W/'tmp/tftp-client-lifecycle/final-seal/manifest.json')]=H(W/'tmp/tftp-client-lifecycle/final-seal/manifest.json')
prior[str(W/'tmp/tftp-client-finalizers/final-seal/manifest.json')]=H(W/'tmp/tftp-client-finalizers/final-seal/manifest.json')
prior_files={};records={}
for f,h in prior.items():
 assert H(f)==h;obj=J(pathlib.Path(f));files=obj['files'];assert all(H(k)==v for k,v in files.items());prior_files.update(files);records[f]={'sha256':h,'files':len(files)}
write(O/'prior-integrity.json',{'manifests':records,'unique_files':len(prior_files),'all_unchanged':True})
D=pathlib.Path(J(V/'summary.json')['phases']['final-wp']['assets']);M=J(D/'source-lineage.json');assert all(H(x['path'])==x['sha256']for x in M['files'].values());write(O/'current-source.json',M['files']);write(O/'main-source-comparison.json',{rel:{'captured':x['sha256'],'current_main':H(pathlib.Path('/home/moy/framac_by_llm_project')/rel if rel.startswith('Common/')else pathlib.Path('/home/moy/framac_by_llm_project/CycloneTCP')/rel)}for rel,x in M['files'].items()})
capture_matrix={}
for name in ['setup-01','import-01','native-01','fix-native-01','assess-eva-01','assess-wp-01','setup-02','import-02','final-native-01','final-eva-01','final-wp-01']:
 phase=A/name;sdk=A/(name+'-sdk');runtime=A/(name+'-runtime')
 assert J(phase/'status.json')['inputs_unchanged'] and J(sdk/'status.json')['inputs_unchanged'] and J(sdk/'status.json')['child_exit']==0
 assert J(runtime/'status.json')['exit']==0 and J(runtime/'freeze.json')['unchanged']
 captured={}
 for folder,stems in [(phase,['inputs'] if name=='fix-native-01' else ['inputs','models']),(sdk,['inputs','sdk','installed']),(runtime,['inputs'])]:
  for stem in stems:
   x=J(folder/(stem+'-before.json'));assert x==J(folder/(stem+'-after.json')) and all(H(k)==h for k,h in x.items())
   captured[str(folder)+'/'+stem]={'files':len(x),'before_sha256':H(folder/(stem+'-before.json')),'after_sha256':H(folder/(stem+'-after.json'))}
 capture_matrix[name]=captured
write(O/'all-phase-captures.json',capture_matrix)
initial=J(A/'initial-seal.json');assert all(H(k)==h for k,h in initial['files'].items());write(O/'initial-seal-integrity.json',{'sha256':H(A/'initial-seal.json'),'files':len(initial['files']),'unchanged':True})
for folder in [A/'readers/setup-audit-02',A/'readers/materialize-02',A/'readers/setup-audit-03',A/'readers/final-context-review-01']:
 st=J(folder/'status.json');assert st['exit']==0 and st['inputs_unchanged'] and st['installed_paths_unchanged'];x=J(folder/'inputs-before.json');assert x==J(folder/'inputs-after.json') and all(H(k)==h for k,h in x.items())
for setup,audit in [('setup-01','setup-audit-02'),('setup-02','setup-audit-03')]:
 assert not J(A/setup/'status.json')['failed_commands'];q=J(A/audit/'summary.json');assert len(q['body_identities'])==64 and all(t['tokens_equal']for t in q['body_identities'])
write(O/'final-context-review.json',J(A/'final-context-review-01/summary.json'))
hist={'baseline':J(A/'baseline-01-audit/status.json'),'baseline_sdk_absent':J(A/'baseline-01/run-inputs.json')['fingerprint'].get('sdk_input_sha256'),'reader_launch_failure':J(A/'reader-launch-failure-01.json'),'canonical_lookup':J(A/'source-preparation/canonical-helper-preparation.json'),'supplemental_canonical_lookup':J(R/'proof/frama-c/specs/runners/packages/tftp-client-open/supplemental-canonical-census.json'),'queued_continuation_metadata_correction':J(A.parent/'tftp-client-open-drafts/queued-continuation-correction.json'),'entry_scope':'Finite no-lib-entry contexts with actual C initialization; broad unsafe active domains and model gaps retained.'};write(O/'preserved-failures.json',hist)
imports=pathlib.Path(J(V/'summary.json')['imported_consumption']['final-wp']['directory']);con=J(imports/'consumption.json');assert con['source_body_tokens_unchanged']and len(con['matched'])==6 and all(x['normalized_interface_equal']for x in con['matched']);assert all(H(k)==h for k,h in con['view_inputs'].items());write(O/'importer-consumption.json',con)
# source_sites in the early private catalog are lexical mentions. Exact stripped
# declaration/definition bindings are independently retained here.
write(O/'exact-contract-bindings.json',{'stripped_sites':con['stripped'],'qualification':'Exact C/H/unit interface sites, superseding lexical source_sites in catalog metadata. Init/default accessor are actual native fixture initialization helpers; six target/lock/clock interface revisions are imported. Other canonical/source contracts stay explicit unaccepted boundaries.'})
checks=[];env=dict(os.environ);env['PYTHONDONTWRITEBYTECODE']='1'
def run(name,cmd):
 with(O/(name+'.log')).open('w')as stream:q=subprocess.run(cmd,cwd=R,env=env,stdout=stream,stderr=subprocess.STDOUT)
 rec={'name':name,'argv':cmd,'exit':q.returncode,'log_sha256':H(O/(name+'.log'))};checks.append(rec);write(O/'commands.json',checks);assert q.returncode==0,name
snap=O/'patch-snapshot';shutil.copytree(D/'original',snap);run('patch',['patch','--batch','--forward','-p1','-d',str(snap),'-i',str(D/'candidate.patch')]);assert all(H(snap/rel)==H(D/'candidate'/rel)for rel in M['files'])
# Independently reapply the production repair to its captured dirty original.
repair=R/'proof/frama-c/specs/runners/packages/tftp-client-open/fix-v1';snap2=O/'repair-snapshot';shutil.copytree(A/'assets-01/original',snap2);run('repair-patch',['patch','--batch','--forward','-p1','-d',str(snap2),'-i',str(repair/'open-file-send-error.patch')]);assert H(snap2/'tftp/tftp_client.c')==H(repair/'tftp_client.repaired.c')
F=A/'fix-native-01';S=A/'fix-native-01-sdk';T=A/'fix-native-01-runtime';assert J(F/'status.json')['inputs_unchanged'] and J(S/'status.json')['inputs_unchanged'] and J(S/'status.json')['child_exit']==0 and J(T/'freeze.json')['unchanged'] and J(T/'status.json')['exit']==0
for folder,stems in [(F,['inputs']),(S,['inputs','sdk','installed']),(T,['inputs'])]:
 for stem in stems:
  x=J(folder/(stem+'-before.json'));assert x==J(folder/(stem+'-after.json')) and all(H(k)==h for k,h in x.items())
cmds=J(F/'commands.json');assert J(F/'status.json')['failed_commands']==['original-fixed-oracle-run'];assert len(cmds)==16
for c in cmds:assert c==J(F/c['name']/'status.json')and c['argv']==J(F/c['name']/'argv.json')and not c['timeout']
for tag,count in [('original',1686),('repaired',1678)]:
 assert next(c for c in cmds if c['name']==tag+'-run')['exit']==0
 assert 'checks='+str(count)+' ignored_send_errors=4' in (F/(tag+'-run')/'command.log').read_text()
negative=(F/'original-fixed-oracle-run/command.log').read_text();hit=re.search(r'check \d+ line (\d+)',negative);assert hit
source=A/'fix-assets-01/native.c';literal=source.read_text().splitlines()[int(hit[1])-1];assert 'CHECK(actual==ERROR_INVALID_PARAMETER)'in literal
write(O/'repair-native.json',{'commands':cmds,'source_body_identity':J(F/'body-identities.json'),'negative':{'log_sha256':H(F/'original-fixed-oracle-run/command.log'),'line':int(hit[1]),'literal':literal,'source_sha256':H(source)},'scope':'Actual body regression on explicit original/repaired views; retained initial native librt hash omission, not retroactively complete native runtime closure. Fresh final native is separately recorded.','record':str(R/'fixes/tftp-open-file-send-error')})
def policy_inputs():return{str(f.resolve()):H(f)for f in(R/'proof/frama-c').rglob('*')if f.is_file()and f.suffix.lower()in{'.json','.yaml','.yml','.toml','.conf'}and not any(x.startswith('out-')or x in{'.git','__pycache__','.frama-c'}for x in f.relative_to(R/'proof/frama-c').parts)}
before=policy_inputs();write(O/'policy-inputs-before.json',before)
for name,folder,pattern,count in [('policy','proof/frama-c','test_proof_policy.py',31),('features','proof/frama-c/codebase','test_features.py',15)]:
 run(name,[sys.executable,'-m','unittest','discover','-s',folder,'-p',pattern]);assert f'Ran {count} tests'in(O/(name+'.log')).read_text()
after=policy_inputs();write(O/'policy-inputs-after.json',after);assert before==after
write(O/'summary.json',{'prior_manifests':len(prior),'prior_files':len(prior_files),'annotation_patch_applies_to_repaired_baseline':True,'repair_patch_applies_to_captured_dirty_baseline':True,'tests':[31,15],'closed_phase_triples':len(capture_matrix),'initial_sealed_files':len(initial['files']),'reviewed':False,'accepted':False,'certified':False});print('Archive integrity, patch and first31+15tests pass')
