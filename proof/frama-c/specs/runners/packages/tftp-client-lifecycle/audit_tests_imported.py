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
prior_files={};records={}
for f,h in prior.items():
 assert H(f)==h;obj=J(pathlib.Path(f));files=obj['files'];assert all(H(k)==v for k,v in files.items());prior_files.update(files);records[f]={'sha256':h,'files':len(files)}
write(O/'prior-integrity.json',{'manifests':records,'unique_files':len(prior_files),'all_unchanged':True})
D=pathlib.Path(J(V/'summary.json')['phases']['final-wp']['assets']);M=J(D/'source-lineage.json');assert all(H(x['path'])==x['sha256']for x in M['files'].values());write(O/'current-source.json',M['files']);write(O/'main-source-comparison.json',{rel:{'captured':x['sha256'],'current_main':H(pathlib.Path('/home/moy/framac_by_llm_project')/rel if rel.startswith('Common/')else pathlib.Path('/home/moy/framac_by_llm_project/CycloneTCP')/rel)}for rel,x in M['files'].items()})
hist={'baseline':J(A/'baseline-audit/status.json'),'setup_python_syntax_failure':{'status':J(A/'setup-01-sdk/status.json'),'log_sha256':H(A/'setup-01-sdk/child.log'),'no_inner_output':not(A/'setup-01').exists()},'library_entry_interruption':{'status':J(A/'assess-eva-01-sdk/status.json'),'inner':J(A/'assess-eva-01/status.json'),'pending_attempt':str(A/'assess-eva-01/proofInitNull-eva'),'argv':J(A/'assess-eva-01/proofInitNull-eva/argv.json'),'log_sha256':H(A/'assess-eva-01/proofInitNull-eva/command.log'),'interruption':J(A/'assessment-entry-interruption.json'),'qualification':'Zero completed command records, interrupted pre-entry graph. Not a zero-goal success.'},'entry_correction':J(A/'finite-entry-correction.json')};assert hist['setup_python_syntax_failure']['no_inner_output'];write(O/'preserved-failures.json',hist)
imports=A/'import-setup-02';con=J(imports/'consumption.json');assert con['source_body_tokens_unchanged']and all(x['normalized_interface_equal']for x in con['matched']);assert all(H(k)==h for k,h in con['view_inputs'].items())
write(O/'importer-migration.json',{'consumption_sha256':H(imports/'consumption.json'),'consumption':con,'first_materializer_failure':{'output':str(A/'imported-assets-01'),'stdout':str(A.parent/'tftp-client-lifecycle-imported-materialize-01.stdout'),'qualification':'Preparation path typo; no analyzer ran.'},'first_setup_checker_failure':{'inner':J(A/'import-setup-01/status.json'),'outer':J(A/'import-setup-01-sdk/status.json'),'qualification':'Both parses exit0, literal typedef spelling check failed; no substantive proof. Preserved v1 and fresh v2 struct-definition/sizeof audit.'},'current_setup':J(imports/'status.json'),'original_paused_native':{'assets':str(A/'assets-entry'),'qualification':'Actual-body tests preceded imported final analysis; no native contract certificate.'}})
checks=[];env=dict(os.environ);env['PYTHONDONTWRITEBYTECODE']='1'
def run(name,cmd):
 with(O/(name+'.log')).open('w')as stream:q=subprocess.run(cmd,cwd=R,env=env,stdout=stream,stderr=subprocess.STDOUT)
 rec={'name':name,'argv':cmd,'exit':q.returncode,'log_sha256':H(O/(name+'.log'))};checks.append(rec);write(O/'commands.json',checks);assert q.returncode==0,name
snap=O/'patch-snapshot';shutil.copytree(D/'original',snap);run('patch',['patch','--batch','--forward','-p1','-d',str(snap),'-i',str(D/'candidate.patch')]);assert all(H(snap/rel)==H(D/'candidate'/rel)for rel in M['files'])
def policy_inputs():return{str(f.resolve()):H(f)for f in(R/'proof/frama-c').rglob('*')if f.is_file()and f.suffix.lower()in{'.json','.yaml','.yml','.toml','.conf'}and not any(x.startswith('out-')or x in{'.git','__pycache__','.frama-c'}for x in f.relative_to(R/'proof/frama-c').parts)}
before=policy_inputs();write(O/'policy-inputs-before.json',before)
for name,folder,pattern,count in [('policy','proof/frama-c','test_proof_policy.py',31),('features','proof/frama-c/codebase','test_features.py',15)]:
 run(name,[sys.executable,'-m','unittest','discover','-s',folder,'-p',pattern]);assert f'Ran {count} tests'in(O/(name+'.log')).read_text()
after=policy_inputs();write(O/'policy-inputs-after.json',after);assert before==after
write(O/'summary.json',{'prior_manifests':len(prior),'prior_files':len(prior_files),'patch_applies_to_captured_dirty_baseline':True,'tests':[31,15],'reviewed':False,'accepted':False,'certified':False});print('Archive integrity, patch and first31+15tests pass')
