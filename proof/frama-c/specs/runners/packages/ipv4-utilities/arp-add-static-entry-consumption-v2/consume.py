"""Read-only completion of original-body consumption with explicit logical source/path audit."""
from pathlib import Path
import argparse,hashlib,importlib.util,json,sys,re,difflib,os
PRIMARY=['arpAddStaticEntry'];HELPERS=['osGetSystemTime','osAcquireMutex','osReleaseMutex'];CANDIDATES=PRIMARY+HELPERS
p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);p.add_argument('--view',type=Path,required=True);p.add_argument('--candidate',type=Path,required=True);p.add_argument('--out',type=Path,required=True);p.add_argument('--runtime-before',type=Path,required=True);a=p.parse_args();assert not a.out.exists();a.out.mkdir();root=a.root.resolve();view=a.view.resolve();h=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
def save(p,x):
 with p.open('x')as f:json.dump(x,f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
def load(p):return json.loads(Path(p).read_text())
assert load(view/'generated-freeze.json')['unchanged']and load(view/'generated-inputs-before.json')==load(view/'generated-inputs-after.json')
for label in ['reference','bare','imported']:assert load(view/(label+'-status.json'))=={'returncode':0,'timeout':False}
for label in ['profile-headers','profile-strict']:assert load(view/(label+'-status.json'))['returncode']==0
sys.path.insert(0,str(root/'proof/frama-c/specs/tools'));spec=importlib.util.spec_from_file_location('checked_importer',root/'proof/frama-c/specs/tools/import_contracts.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);spec=importlib.util.spec_from_file_location('inventory',root/'proof/frama-c/codebase/inventory.py');inv=importlib.util.module_from_spec(spec);spec.loader.exec_module(inv)
generated=load(view/'generated-inputs-before.json');captured=load(a.runtime_before);resolved={str(Path(p).resolve()):d for p,d in captured.items()};source_inputs={};changes=[]
for path,binding in generated.items():
 assert h(path)==binding['sha256']and str(Path(path).resolve())==binding['resolved']
 assert captured.get(path)==binding['sha256'] or resolved.get(binding['resolved'])==binding['sha256'],('Generated input outside consumer capture',path)
 try:rel=Path(path).relative_to(view/'candidate')
 except ValueError:continue
 original=root.parent/rel;assert h(view/'original'/rel)==h(original)
 if str(rel)=='CycloneTCP/ipv4/arp.c':
  replacement=load(view/'requirement-replacement.json');assert h(original)==replacement['source_sha256'] and binding['sha256']==replacement['candidate_sha256'];expected_text=original.read_text()
  for clause in replacement['old_requirements']:
   assert expected_text.count(clause)>=1
  site=[x for x in m.extract(expected_text)if x['function']=='arpAddStaticEntry'and x['definition']];assert len(site)==1;site=site[0];raw=site['raw']
  for clause in replacement['old_requirements']:assert raw.count(clause)==1;raw=raw.replace(clause,' '*len(clause),1)
  assert Path(path).read_text()==expected_text[:site['start']]+raw+expected_text[site['end']:]
 else:assert h(original)==binding['sha256']
 source_inputs[str(rel)]=binding['sha256'];ref=view/'reference'/rel
 if h(ref)!=binding['sha256']:
  assert str(rel)in ['CycloneTCP/ipv4/arp.c','Common/os_port_none.c'];assert m.c_tokens(ref.read_text())==m.c_tokens(Path(path).read_text());changes.append({'path':str(rel),'original_sha256':binding['sha256'],'reference_sha256':h(ref),'candidate_sha256':h(path),'diff':''.join(difflib.unified_diff(Path(path).read_text().splitlines(True),ref.read_text().splitlines(True))),'scope':'Reference-only target/helper additions and exact canonical clock/mutex contracts; actual original/candidate C/H executable tokens identical.'})
assert {x['path']for x in changes}=={'CycloneTCP/ipv4/arp.c','Common/os_port_none.c'}
assert h(view/'contracts.acsl')==h(a.candidate)
share=Path(load(view/'share-path.json')['path']);deps={};logical={};bodies={};allrows={};texts={}
def logical_path(path):
 for forest in [view/'reference',view/'candidate',view/'original',root.parent]:
  try:return 'PROJECT/'+str(path.relative_to(forest))
  except ValueError:pass
 if path.is_relative_to(view/'profile'):return 'PROFILE/'+str(path.relative_to(view/'profile'))
 return 'EXTERNAL/'+str(path)
for label,variant in [('reference','reference'),('bare','original'),('imported','candidate')]:
 text=(view/(label+'.c')).read_text();texts[label]=text;defs=inv.definitions(text);assert len(defs)==len({x['name']for x in defs});bodies[label]={x['name']:m.c_tokens(text[x['body_start']:x['end']])for x in defs};allrows[label]={x['function']:re.sub(r'\s+',' ',x['body']).strip()for x in m.extract(text)}
 ps=m.stable_dependencies(m.audit_sources(view/(label+'-audit.json'),view/variant/'CycloneTCP'));ps=[share/str(p)[len('/FRAMAC_SHARE/'):]if str(p).startswith('/FRAMAC_SHARE/')else p for p in ps];deps[label]={str(p):h(p)for p in ps};logical[label]={}
 for path,digest in deps[label].items():
  p=Path(path);assert captured.get(path)==digest or resolved.get(str(p.resolve()))==digest,('Dependency outside prospective capture',label,path)
  logical[label].setdefault(logical_path(p),[]).append({'path':path,'resolved':str(p.resolve()),'sha256':digest})
for groups in logical.values():
 for key,records in groups.items():groups[key]=sorted(records,key=lambda item:(item['path'],item['resolved'],item['sha256']))
assert set(logical['reference'])==set(logical['bare'])==set(logical['imported'])
for name in logical['reference']:
 digests={x['sha256']for group in logical.values()for x in group[name]}
 if len(digests)>1:assert name in ['PROJECT/CycloneTCP/ipv4/arp.c','PROJECT/Common/os_port_none.c'],(name,digests)
assert allrows['reference']==allrows['imported'];assert {k:v for k,v in allrows['reference'].items()if k not in CANDIDATES}=={k:v for k,v in allrows['bare'].items()if k not in CANDIDATES};assert set(CANDIDATES)<=set(allrows['reference'])
assert bodies['reference']==bodies['bare'];assert set(bodies['reference'])==set(bodies['imported'])
different=[name for name in bodies['reference']if bodies['reference'][name]!=bodies['imported'][name]]
expected=['arpCreateEntry', 'arpFindEntry', 'arpFlushCache', 'arpFlushQueuedPackets', 'netBufferGetLength', 'netBufferSetLength', 'netBufferAt', 'netBufferConcat', 'netBufferCopy', 'netBufferWrite', 'netBufferRead', 'arpSetReachableTime', 'arpSetProbeTimout', 'arpEnqueuePacket', 'arpTick', 'arpProcessPacket', 'arpProcessRequest', 'netInit', 'netSeedRand', 'netTask', 'ipv4SelectSourceAddr', 'ipv4SelectDefaultGateway', 'ipv4IsHostAddrValid', 'ipv4IsOnLink', 'ipv4IsBroadcastAddr', 'ipv4IsTentativeAddr', 'ipv4IsLocalHostAddr', 'ipv4GetPrefixLength', 'ipv4GetBroadcastAddr', 'ethProcessFrame', 'ethAcceptMacAddr', 'ethDropMacAddr', 'ethCheckDestAddr', 'ethCalcCrc', 'ethCalcCrcEx', 'nicGetPhysicalInterface', 'nicGetSwitchPort', 'nicGetVlanId', 'nicGetVmanId', 'nicIsParentInterface']
assert set(different)==set(expected),(different,expected)
print_differences=[]
for name in different:
 before=bodies['reference'][name];after=bodies['imported'][name]
 # This does NOT declare arbitrary block insertion equivalent. Preserve the exact
 # source-bound pair and fail on any non-brace insertion or any deletion/replacement.
 edits=[]
 for op,i,j,k,l in difflib.SequenceMatcher(None,before,after,autojunk=False).get_opcodes():
  if op=='equal':continue
  assert op=='insert' and set(after[k:l])<=set('{}'),(name,op,before[i:j],after[k:l])
  edits.append({'reference_offset':i,'imported_range':[k,l],'inserted':after[k:l]})
 assert sum(e['inserted'].count('{')-e['inserted'].count('}')for e in edits)==0
 print_differences.append({'function':name,'reference_tokens':before,'imported_tokens':after,'reference_sha256':hashlib.sha256(before.encode()).hexdigest(),'imported_sha256':hashlib.sha256(after.encode()).hexdigest(),'insertions':edits})
selected=['arpAddStaticEntry', 'arpSendQueuedPackets', 'arpCreateEntry', 'arpFindEntry', 'arpProcessReply', 'netLock', 'netUnlock', 'osAcquireMutex', 'osReleaseMutex', 'arpChangeState', 'arpFlushQueuedPackets', 'netBufferGetLength', 'netBufferFree', 'netBufferSetLength', 'memPoolFree', 'osFreeMem', 'memPoolAlloc', 'osAllocMem', 'netBufferAlloc', 'osGetSystemTime', 'ipv4UpdateOutStats', 'ipv4IsBroadcastAddr', 'ethSendFrame', 'ethEncodeVlanTag', 'nicSendPacket', 'nicGetSwitchPort', 'nicGetVlanId', 'nicGetVmanId', 'nicGetLogicalInterface', 'nicGetPhysicalInterface', 'swapInt16'];assert set(selected)<=set(bodies['imported'])
state_expected=m.c_tokens('entry->timestamp=osGetSystemTime();entry->state=newState;return;}')
clock_expected=m.c_tokens('systime_t time;time=systemTicks;return time;}')
assert bodies['reference']['arpChangeState']==bodies['imported']['arpChangeState']==state_expected
assert bodies['reference']['netLock']==bodies['imported']['netLock']==m.c_tokens('osAcquireMutex(&context->mutex);return;}')
assert bodies['reference']['netUnlock']==bodies['imported']['netUnlock']==m.c_tokens('osReleaseMutex(&context->mutex);return;}')
assert bodies['reference']['osAcquireMutex']==bodies['imported']['osAcquireMutex']==m.c_tokens('return;}')
assert bodies['reference']['osReleaseMutex']==bodies['imported']['osReleaseMutex']==m.c_tokens('return;}')
assert bodies['reference']['osGetSystemTime']==bodies['imported']['osGetSystemTime']==clock_expected
assert not any(Path(path).name in ['snmp_boot_clock.h','common_helpers.h']for bindings in deps.values()for path in bindings), 'Canonical clock source must not introduce proof-header providers'
body_audit={'definitions':len(bodies['reference']),'exact_definitions':len(bodies['reference'])-len(different),'selected_source_bound':selected,'selected_exact':[n for n in selected if n not in different],'normalized_print_differences':print_differences,'primary_pair_checked':True,'actual_clock_state_lock_mutex_pairs_checked':True,'scope':'Original C/H bytes retained in separate original forest; candidate C blanks exactly three old requirements, with guarded replacements imported. All other C/H bytes and all executable tokens agree. Reference and bare normalized bodies are identical. Importer printer introduces the enumerated additional blocks around existing lowered-loop statements in forty enumerated functions, including cache/buffer/address/Ethernet/NIC loops; AddStatic target agrees exactly; state/clock/lock bodies agree exactly; all non-brace tokens and their order agree. These exact source-bound pairs are retained, not an unrestricted brace-erasure semantic theorem or literal normalized-body identity. Actual original C bodies, not printed C, are analyzed; helper and ordinary caller proof closure remains separate.'};save(a.out/'body-audit.json',body_audit)
cmd=load(view/'imported-argv.json');argv=cmd['argv'];frontend=argv[1:argv.index('-acsl-import-keep-unused-symbols')];sources=argv[argv.index('-acsl-import')+2:argv.index('-then')];assert len(sources)==10
original_cmd=load(view/'bare-argv.json');original_argv=original_cmd['argv'];original_sources=original_argv[original_argv.index(str(view/'original/CycloneTCP/ipv4/arp.c')):original_argv.index('-then')];original_frontend=original_argv[1:original_argv.index(original_sources[0])];assert len(original_sources)==10
result={'original_frontend':original_frontend,'original_sources':original_sources,'original_cwd':original_cmd['cwd'],'requirement_replacement':load(view/'requirement-replacement.json'),'source_inputs':source_inputs,'changes':changes,'matched_effective_contracts':{k:allrows['imported'][k]for k in CANDIDATES},'comparison_effective_contracts':allrows['reference'],'all_effective_interfaces':len(allrows['imported']),'unchanged_interfaces_equal':True,'candidate_functions':CANDIDATES,'primary_functions':PRIMARY,'helper_candidate_functions':HELPERS,'frontend':frontend,'sources':sources,'cwd':cmd['cwd'],'sidecar':str(view/'contracts.acsl'),'sidecar_sha256':h(view/'contracts.acsl'),'dependencies':deps,'root':str(root),'view':str(view),'original':str(view/'original/CycloneTCP'),'logical_dependency_groups':logical,'normalization_scope':'Logical project identities compared with every actual lexical/resolved path retained; multiple debug.h aliases must have identical bytes. Reference-only target/helper and actual clock/mutex C annotations account for exactly the two allowed source digest differences; logical alias records are deterministically sorted without removing duplicates.','body_audit':{'path':str(a.out/'body-audit.json'),'sha256':h(a.out/'body-audit.json')},'reviewed':False,'accepted':False,'certified':False};save(a.out/'consumption.json',result)
save(a.out/'result.json',{'interfaces':len(allrows['imported']),'source_inputs':len(source_inputs),'actual_dependency_sets':{k:len(v)for k,v in deps.items()},'logical_identities':len(logical['reference']),'exact_body_count':len(bodies['reference'])-len(different),'normalized_print_difference_count':len(different),'helper_candidates':HELPERS,'commands_rerun':0,'consumption_sha256':h(a.out/'consumption.json'),'scope':'Standalone read-only consumption of completed zero-goal generated inputs; no dependence on historical failed-output paths or parse/compiler/proof rerun.'});print(json.dumps(load(a.out/'result.json')))
