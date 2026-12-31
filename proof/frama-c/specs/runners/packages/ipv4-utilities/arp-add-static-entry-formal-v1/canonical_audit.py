from pathlib import Path
import argparse,json,hashlib,importlib.util,sys,re
p=argparse.ArgumentParser()
for n in ['root','catalog','consumption','candidate','out','comparison_tools']:p.add_argument('--'+n.replace('_','-'),type=Path,required=True)
a=p.parse_args();assert not a.out.exists();h=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest();c=json.loads(a.consumption.read_text());catalog=json.loads(a.catalog.read_text());target='arpAddStaticEntry';candidates=[target,'osGetSystemTime','osAcquireMutex','osReleaseMutex'];helpers=['arpCreateEntry','arpFindEntry','arpSendQueuedPackets','arpFlushQueuedPackets','arpChangeState','netBufferFree','netBufferSetLength','netBufferGetLength','netBufferAt','memPoolFree','osFreeMem','netBufferAlloc','memPoolAlloc','osAllocMem','osGetSystemTime','netLock','netUnlock','osAcquireMutex','osReleaseMutex','ipv4UpdateOutStats','ipv4IsBroadcastAddr','ethSendFrame','ethEncodeVlanTag','nicSendPacket','nicGetSwitchPort','nicGetVlanId','nicGetVmanId','nicGetLogicalInterface','nicGetPhysicalInterface','swapInt16'];callers=[];names={target,*helpers,*callers};bindings=[];seen=set()
for e in catalog['entries']:
 sites=[s for s in e['contracts']if s['function']in names]
 if not sites:continue
 source=a.root.parent/e['repository']/e['source'];template=a.catalog.parent/e['template'];assert h(source)==e['source_sha256']and h(template)==e['template_sha256'];text=source.read_text();raw=[]
 for site in sites:
  clause=text[site['start']:site['end']];assert hashlib.sha256(clause.encode()).hexdigest()==site['raw_sha256'];seen.add(site['function']);raw.append({'site':site,'raw_contract':clause})
 bindings.append({'source':str(source),'source_sha256':h(source),'template':str(template),'template_sha256':h(template),'contracts':raw})
assert target in seen and h(a.candidate)==c['sidecar_sha256'] and c['candidate_functions']==candidates
for group,dependencies in c['dependencies'].items():
 for f,d in dependencies.items():assert h(f)==d
sys.path.insert(0,str(a.root/'proof/frama-c/specs/tools'));spec=importlib.util.spec_from_file_location('checked_importer',a.root/'proof/frama-c/specs/tools/import_contracts.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);spec=importlib.util.spec_from_file_location('inventory',a.root/'proof/frama-c/codebase/inventory.py');inv=importlib.util.module_from_spec(spec);spec.loader.exec_module(inv)
v=Path(c['view']);parsed={}
for label in ['bare','reference','imported']:
 text=(v/(label+'.c')).read_text();rows=m.extract(text);assert len(rows)==len({x['function']for x in rows});parsed[label]={x['function']:re.sub(r'\s+',' ',x['body']).strip()for x in rows}
assert parsed['imported']==parsed['reference']==c['comparison_effective_contracts'];assert {k:v for k,v in parsed['bare'].items()if k not in candidates}=={k:v for k,v in parsed['imported'].items()if k not in candidates};assert parsed['bare'][target]!=parsed['imported'][target]
text=(v/'imported.c').read_text();defs=inv.definitions(text);assert names<={f['name']for f in defs};actual={f['name']:m.c_tokens(text[f['body_start']:f['end']])for f in defs if f['name']in names};assert actual[target].index('netLock(')<actual[target].index('arpFindEntry(')<actual[target].index('arpSendQueuedPackets(')<actual[target].index('arpCreateEntry(')<actual[target].index('arpChangeState(')<actual[target].index('netUnlock(');assert actual['osGetSystemTime']=='systime_ttime;time=systemTicks;returntime;}'
call_sites=[]
for src in a.root.rglob('*.c'):
 if 'proof'in src.parts or 'fixes'in src.parts:continue
 text=src.read_bytes().decode('latin1');defs=inv.definitions(text)
 for match in re.finditer(r'\b('+('|'.join(candidates))+r')\s*\(',text):
  owner=[f for f in defs if f['body_start']<match.start()<f['end']]
  if owner:
   assert len(owner)==1;call_sites.append({'source':str(src),'sha256':h(src),'caller':owner[0]['name'],'line':text[:match.start()].count('\n')+1,'callee':match[1]})
assert set(callers)<={x['caller']for x in call_sites};assert not [x for x in call_sites if x['callee']==target], 'New ordinary source caller requires explicit accounting';ba=json.loads(Path(c['body_audit']['path']).read_text());assert h(c['body_audit']['path'])==c['body_audit']['sha256']and set(candidates+helpers)-set(ba['selected_source_bound'])=={'netBufferAt'};assert 'netBufferAt' in {x['function']for x in ba['normalized_print_differences']}
r={'catalog':str(a.catalog),'catalog_sha256':h(a.catalog),'bindings':bindings,'candidate_sha256':h(a.candidate),'candidate_functions':candidates,'missing_catalog_function_contracts':sorted(names-seen),'actual_body_tokens':actual,'effective_contracts':{n:parsed['imported'].get(n)for n in names},'all_interfaces':len(parsed['imported']),'ordinary_source_call_sites':call_sites,'selected_ordinary_callers':callers,'selected_direct_target_callers':[],'selected_affected_helper_consumers':[],'direct_project_callees':['netLock','arpFindEntry','arpSendQueuedPackets','arpCreateEntry','arpChangeState','netUnlock'],'helper_closure':helpers,'additional_helper_binding':{'netBufferAt':'Actual definition and exact reference/imported printer pair are bound in full body audit, outside its narrower selected_source_bound list.'},'standard_library_hypotheses':['malloc','free','memcpy','memset and existing string models where reached'],'requirement_replacement':c['requirement_replacement'],'body_audit':c['body_audit'],'scope':'AddStatic guarded C-only candidate replaces exactly three original requirements with NULL-MAC disjuncts, plus initial result-set/invalid frame guarantee. Every helper/loop and public header is unchanged. Direct ordinary project callers absent in this source census; constructed entries are contexts only. Existing unreviewed alternate helper candidates are discoverable but not imported. General slot ownership, pending buffers, source aliases, frame and clock/callback rereads remain open. Actual ten-TU bodies analyzed; printer pairs remain explicitly source-bound.','reviewed':False,'accepted':False,'certified':False};a.out.write_text(json.dumps(r,indent=2)+'\n')
