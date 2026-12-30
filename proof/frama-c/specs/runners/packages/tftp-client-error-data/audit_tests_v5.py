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
prior=J(W/'tmp/tftp-client-data-ack/audit-tests-01/prior-integrity.json')['manifests'];f=W/'tmp/tftp-client-data-ack/final-seal/manifest.json';prior[str(f)]={'sha256':H(f)};prior_files={};records={}
for f,rec in prior.items():
 assert H(f)==rec['sha256'];files=J(Path(f))['files'];assert all(H(k)==h for k,h in files.items());prior_files.update(files);records[f]={'sha256':H(f),'files':len(files)}
write(O/'prior-integrity.json',{'manifests':records,'unique_files':len(prior_files),'all_unchanged':True})
D=Path(J(V/'summary.json')['phases']['final-wp']['assets']);M=J(D/'source-lineage.json');assert all(H(x['path'])==x['sha256']for x in M['files'].values());write(O/'current-source.json',M['files'])
sys.path.insert(0,str(R/'proof/frama-c/specs/tools'));import import_contracts as ic
identity={}
for assets in [A/'assets-01',D,A/'assets-native-02']:
 lineage=J(assets/'source-lineage.json');rows={}
 for rel,entry in lineage['files'].items():
  original=assets/'original'/rel;candidate=assets/'candidate'/rel;assert H(original)==entry['sha256'];assert ic.c_tokens(original.read_text())==ic.c_tokens(candidate.read_text());rows[rel]={'original_sha256':H(original),'candidate_sha256':H(candidate),'source_bytes_equal':True,'executable_tokens_equal':True}
 identity[str(assets)]=rows
write(O/'source-view-identity.json',identity)
write(O/'main-source-comparison.json',{rel:{'captured':x['sha256'],'current_main':H(Path('/home/moy/framac_by_llm_project')/rel if rel.startswith('Common/')else Path('/home/moy/framac_by_llm_project/CycloneTCP')/rel),'qualification':'Current comparison only; historical captures identify their private source.'}for rel,x in M['files'].items()})
captures={};all_argv=[]
for name in ['setup-01','import-01','import-02','import-03','import-04','assess-eva-01','assess-wp-01','native-01','native-02','setup-final-01','import-final-01','final-eva-01','final-wp-01']:
 phase=A/name;sdk=A/(name+'-sdk');runtime=A/(name+'-runtime');expected=1 if name in ['import-01','import-02','import-03']else 0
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
setup=J(A/'setup-audit-01/summary.json');assert len(setup['body_identities'])==28 and len(setup['contracts'])==9 and len(setup['global_identities'])==4;assert all(t['tokens_equal']for t in setup['body_identities']);write(O/'setup-body-contracts.json',setup)
final_setup=J(A/'setup-final-audit-01/summary.json');assert len(final_setup['body_identities'])==28 and len(final_setup['contracts'])==9 and len(final_setup['global_identities'])==4
native_transfer=[]
for view in ['original','candidate']:
 for rel in M['units']:
  for suffix in ['whole-pp','unit-pp']:
   name=view+'-'+rel.replace('/','_')+'-'+suffix;old=A/'setup-01'/name/'command.log';new=A/'setup-final-01'/name/'command.log';assert H(old)==H(new),(name,'preprocessor bytes changed');native_transfer.append({'view':view,'unit':rel,'kind':suffix,'initial':str(old),'final':str(new),'sha256':H(old),'bytes_equal':True})
for n in ['native.c','backends.c','profile_guard.c']:assert H(A/'assets-01'/n)==H(D/n)
write(O/'native-final-executable-identity.json',{'preprocessing':native_transfer,'qualification':'Production/helper native preprocessing and the formal snapshot fixture are identical across the From revision. Initial native has a later-identified subobject pointer-arithmetic fixture defect. A separately built native-only successor corrects that fixture; neither run is a formal alias/clock theorem.'})
initial=J(A/'initial-seal.json');assert all(H(k)==h for k,h in initial['files'].items());write(O/'initial-seal-integrity.json',{'sha256':H(A/'initial-seal.json'),'files':len(initial['files']),'unchanged':True})

correction=J(R/'proof/frama-c/specs/runners/packages/tftp-client-error-data/native-alias-correction.json');N=A/'assets-native-02';assert J(N/'source-lineage.json')==M
for name,rec in correction['files'].items():
 assert H(rec['old'])==rec['old_sha256']and H(rec['new'])==rec['new_sha256']and H(N/name)==rec['new_sha256']
for rel in M['files']:
 for view in ['original','candidate','false']:assert H(D/view/rel)==H(N/view/rel)
assert (D/'native.c').read_text().replace(correction['old_expression'],correction['new_expression'])==(N/'native.c').read_text()
write(O/'native-fixture-correction.json',correction)


con=J(A/'import-final-01/consumption.json');assert con['source_body_tokens_unchanged']and len(con['matched'])==9 and all(x['normalized_interface_equal']for x in con['matched']);assert all(H(k)==h for k,h in con['view_inputs'].items());assert set(con['scalar_cast_audit'])=={'uint16_t'} and 'Ipv4Addr'in con['scalar_sizeof_audit'];write(O/'importer-consumption.json',con)
failures={'baseline':J(A/'baseline-01-audit/status.json'),'imports':{n:J(A/(n+'-qualification.json'))for n in ['import-01','import-02','import-03']},'baseline_sdk_absent':J(A/'baseline-01/run-inputs.json')['fingerprint'].get('sdk_input_sha256')};write(O/'preserved-failures.json',failures)
reader_records={}
for folder in sorted(A.glob('*-record')):
 if folder==O or not(folder/'status.json').exists():continue
 name=folder.name;st=J(folder/'status.json');expected_reader_exit=2 if name=='inspect-final-eva-01-record'else 0;assert st['exit']==expected_reader_exit and st['inputs_unchanged']and st['installed_paths_unchanged'];before=J(folder/'inputs-before.json');assert before==J(folder/'inputs-after.json')and all(H(k)==h for k,h in before.items());assert J(folder/'installed-before.json')==J(folder/'installed-after.json');inv=J(folder/'invocation.json');argv=J(folder/'argv.json');assert inv['argv'][inv['argv'].index('--')+1:]==argv;reader_records[name]={'expected_exit':expected_reader_exit,'qualification':'Preserved argparse rejection of unsupported --tools; no child output or analysis executed.'if expected_reader_exit else'Closed recorded metadata/validation invocation; no analyzer rerun.','argv':argv,'status_sha256':H(folder/'status.json'),'before_sha256':H(folder/'inputs-before.json'),'after_sha256':H(folder/'inputs-after.json'),'inputs':len(before)}
write(O/'recorded-readers.json',reader_records)

failed=A/'inspect-final-eva-01-record';assert not(A/'inspect-final-eva-01').exists();assert 'unrecognized arguments: --tools proof/frama-c/specs/runners/packages/tftp-client-error-data'in(failed/'command.log').read_text();write(O/'reader-argument-failure.json',{'status':J(failed/'status.json'),'argv':J(failed/'argv.json'),'log_sha256':H(failed/'command.log'),'log':(failed/'command.log').read_text(),'child_output_absent':True,'qualification':'Reporting invocation corrected once by dropping unsupported --tools; unchanged reader and no Eva/proof/native repeat.'})

write(O/'consumer-census.json',J(A/'consumers-02/consumers.json'))

first=J(A/'consumers-01/consumers.json');second=J(A/'consumers-02/consumers.json');assert first['references']==second['references']and first['source_hashes']==second['source_hashes'];assert first['exact_selected_consumers']['tftpClientRetransmitPacket']==['tftpClientProcessDataPacket','tftpClientProcessAckPacket','tftpClientProcessEvents'];assert second['exact_selected_consumers']['tftpClientRetransmitPacket']==['tftpClientProcessDataPacket','tftpClientProcessEvents'];assert second['source_span_bindings'];write(O/'consumer-label-correction.json',{'first_sha256':H(A/'consumers-01/consumers.json'),'corrected_sha256':H(A/'consumers-02/consumers.json'),'source_span_bindings':second['source_span_bindings'],'qualification':'Raw lexical census unchanged. Handwritten selected-consumer label incorrectly included ProcessAckPacket; corrected once and actual reference owners source-span checked. No analysis/native rerun.'})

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
