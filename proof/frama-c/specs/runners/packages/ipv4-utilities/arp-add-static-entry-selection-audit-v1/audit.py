from pathlib import Path
import argparse,json,hashlib,importlib.util,sys,re,shlex,os
p=argparse.ArgumentParser()
for n in ['root','baseline','consumption','runtime_before','out']:p.add_argument('--'+n.replace('_','-'),type=Path,required=True)
a=p.parse_args();assert not a.out.exists();h=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest();load=lambda p:json.loads(Path(p).read_text());c=load(a.consumption);captured=load(a.runtime_before);sys.path.insert(0,str(a.root/'proof/frama-c/specs/tools'))
def module(n,p):
 s=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
m=module('checked_importer',a.root/'proof/frama-c/specs/tools/import_contracts.py');inv=module('inventory',a.root/'proof/frama-c/codebase/inventory.py');task=a.baseline/'ipv4__arp.c/arpAddStaticEntry';commands={};bindings={}
def bind(p):
 p=Path(p).resolve();assert captured.get(str(p))==h(p),('Uncaptured selection input',p);bindings[str(p)]=h(p);return p
for n,p in [('wp',task/'command.txt'),('eva',task/'eva/arpAddStaticEntry/command.txt')]:
 bind(p);v=shlex.split(p.read_text());units=[]
 for x in v:
  if x.endswith('.c'):
   q=Path(x);q=q if q.is_absolute()else a.root/q;bind(q);units.append(str(q.resolve()))
 commands[n]={'argv':v,'units':units}
generated=bind(task/'interfaces/callee-contracts.c');sites=m.extract(generated.read_text());assert {x['function']for x in sites}=={'arpChangeState','arpCreateEntry','arpFindEntry','arpFlushCache','arpFlushQueuedPackets','arpSendQueuedPackets','ipv4AddrToString','ipv4IsBroadcastAddr','ipv4IsTentativeAddr','ipv4SelectSourceAddr','netBufferFree','netBufferGetLength'};interfaces=[];source_map=dict((name,path)for path,name in re.findall(r'/\* ([A-Za-z0-9_/]+\.c): (\w+) \*/',generated.read_text()))
for x in sites:
 src=bind(a.root/source_map[x['function']]);matches=[s for s in m.extract(src.read_text())if s['function']==x['function']and s['definition']];assert len(matches)==1 and matches[0]['body']==x['body'];interfaces.append({'function':x['function'],'generated_raw':x['raw'],'generated_line':x.get('line'),'actual_source':str(src),'actual_source_sha256':h(src),'actual_body_contract':matches[0],'selected_actual_definition':source_map[x['function']]in ['ipv4/arp_cache.c','core/net_mem.c','ipv4/ipv4_misc.c']})
normalized=bind(Path(c['view'])/'imported.c');text=normalized.read_text();defs=inv.definitions(text);graph={}
for f in defs:
 body=text[f['body_start']:f['end']];lex=re.compile(m.TOKENS.pattern[:-1]+r'[A-Za-z_]\w*|.',re.S);all_tokens=[t[0]for t in lex.finditer(body)];assert ''.join(all_tokens)==body;tokens=[t for t in all_tokens if not t.isspace()and not t.startswith(('/*','//'))]
 graph[f['name']]=sorted({tokens[i]for i in range(len(tokens)-1)if re.fullmatch(r'[A-Za-z_]\w*',tokens[i])and tokens[i+1]=='('and tokens[i]not in ['if','while','for','switch','sizeof','alignof','__alignof__']})
roots=['arpAddStaticEntry','arpFindEntry','arpCreateEntry','arpSendQueuedPackets','arpFlushQueuedPackets','arpChangeState','osGetSystemTime','netLock','netUnlock','osAcquireMutex','osReleaseMutex','netBufferAlloc','netBufferFree','netBufferSetLength','netBufferGetLength','netBufferAt','memPoolAlloc','memPoolFree','osAllocMem','osFreeMem','ipv4UpdateOutStats','ipv4IsBroadcastAddr','ethSendFrame','ethEncodeVlanTag','ethUpdateOutStats','nicSendPacket','nicGetSwitchPort','nicGetVlanId','nicGetVmanId','nicGetLogicalInterface','nicGetPhysicalInterface','swapInt16'];reachable=set();pending=roots[:]
while pending:
 n=pending.pop()
 if n in reachable:continue
 reachable.add(n);pending += graph.get(n,[])
omitted_names={x['function']for x in interfaces if not x['selected_actual_definition']};assert omitted_names=={'ipv4AddrToString'}
caller_roots=[];caller_reachable=set();pending=caller_roots[:]
while pending:
 n=pending.pop()
 if n in caller_reachable:continue
 caller_reachable.add(n);pending += graph.get(n,[])
assert not caller_reachable;assert not (omitted_names & reachable), 'Omitted hypothesis is reachable in measured direct closure'
selected=[str(bind(p))for p in c['sources']];omitted={label:[u for u in row['units']if u not in selected]for label,row in commands.items()};assert str(generated)in omitted['wp']and str(generated)in omitted['eva']
for p in [a.root/'proof/frama-c/strategies.c',a.root/'proof/frama-c/core/strategies.c']:assert str(p.resolve())in omitted['wp']and str(p.resolve())in omitted['eva']
def logical_unit(path):
 p=Path(path)
 for forest in [a.root.parent,Path(c['view'])/'candidate']:
  try:return 'PROJECT/'+str(p.relative_to(forest))
  except ValueError:pass
 return 'EXTERNAL/'+str(p)
logical_selected={logical_unit(p)for p in selected};logical_omitted={label:[u for u in row['units']if logical_unit(u)not in logical_selected]for label,row in commands.items()}
assert logical_unit(a.root/'ipv4/arp.c')in {logical_unit(u)for u in commands['wp']['units']}
entry=bind(task/'eva/arpAddStaticEntry/entry.c');entry_text=entry.read_text();includes=re.findall(r'^#include \"([^\"]+)\"$',entry_text,re.M);assert includes==[str(a.root/'ipv4/arp.c')];included_source=bind(includes[0]);assert str(entry)in commands['eva']['units']
assert logical_unit(a.root/'ipv4/arp.c')in logical_selected
result={'bindings':bindings,'baseline_commands':commands,'new_sources':c['sources'],'resolved_new_sources':selected,'baseline_eva_entry_include':{'path':str(entry),'sha256':h(entry),'literal_includes':includes,'included_source_sha256':h(included_source),'scope':'Baseline Eva selects a generated entry TU that includes the original target C by exact literal absolute pathname; it does not list target C as a second argv TU. This source-binding audit is not a new parse or proof.'},'literal_omitted_baseline_paths':omitted,'logical_omitted_baseline_units':logical_omitted,'logical_new_units':sorted(logical_selected),'generated_interface_unit':{'path':str(generated),'sha256':h(generated),'sites':interfaces,'has_implementations':False},'lexical_direct_call_graph':graph,'selected_roots':roots,'reachable_direct_names':sorted(reachable),'ordinary_caller_roots':caller_roots,'ordinary_caller_reachable_direct_names':sorted(caller_reachable),'omitted_hypotheses_reached_by_ordinary_callers':sorted(omitted_names&caller_reachable),'public_effective_contracts_for_omitted':{n:c['comparison_effective_contracts'].get(n)for n in omitted_names},'unknown_or_library_boundaries':sorted(reachable-set(graph)),'normalized_source_sha256':h(normalized),'omitted_hypothesis_qualification':'The generated declaration-only unit contains12 source-bound interfaces. Eleven definition contracts are now supplied by selected actual ARP/cache/IPv4-misc/net_mem bodies. The ipv4AddrToString C definition contract is omitted with its unselected source, while the actual public header interface remains. It is not in this measured direct primary/helper closure; indirect callback closure remains unresolved. This is an explicit changed available hypothesis set, not literal baseline annotation identity. Primary target project-relative identity remains selected under the copied candidate path; raw argv path differences are recorded separately from logical omission. Full current C/H/loop and imported OS clauses are checked. Actual helper proof/From/caller closure remains separate.','strategy_qualification':'Baseline uses the two checked strategy source units and tip+Memory selection; fresh schedule omits those units and uses qed/alt-ergo/z3/cvc5 at1s/par1. Baseline is15s diagnostic, not a certificate or matched-portfolio proof comparison.','clock_qualification':{'resolved':load(Path(c['view'])/'clock-resolution.json'),'scope':'Exact canonical model-header clock interface imported without including its proof-header helper providers. Actual os_port_none.c clock is newly available; baseline generated absent-provider defaults are diagnostic only. This selection audit is not helper proof.'},'entry_qualification':'Baseline generated Eva entry and saved state are excluded; new finite contexts and fresh combined/independent processes do not load old state. Actual memory, OS, ARP, network, IPv4 stats, Ethernet, VLAN, NIC and endian units are newly available relative to baseline. Runtime callback bodies remain explicit boundaries. Actual argv decides availability; no generic coverage prose or successful providers. Canonical noRTOS clock/mutex clauses resolve against selected actual bodies without including common_helpers.h/snmp_boot_clock.h as providers.','scope':'Read-only exact argv/source/annotation-selection audit and lexical direct-call accounting, not an indirect-call resolution theorem or helper proof. All original helper and public H clauses remain; only the primary three C-only requirements are guarded by the candidate sidecar. Omitted generated annotation sources are explicitly distinguished.','reviewed':False,'accepted':False,'certified':False};a.out.parent.mkdir(parents=True,exist_ok=True)
with a.out.open('x')as f:json.dump(result,f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
print(json.dumps({'source_bindings':len(bindings),'generated_interfaces':len(interfaces),'reachable_direct_names':len(reachable),'omitted_primary_hypotheses_unreached':True,'omitted_caller_hypotheses_reached':sorted(omitted_names&caller_reachable)}))
