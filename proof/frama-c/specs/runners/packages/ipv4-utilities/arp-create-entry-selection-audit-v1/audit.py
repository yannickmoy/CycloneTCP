from pathlib import Path
import argparse,json,hashlib,importlib.util,sys,re,shlex,os
p=argparse.ArgumentParser()
for n in ['root','baseline','consumption','runtime_before','out']:p.add_argument('--'+n.replace('_','-'),type=Path,required=True)
a=p.parse_args();assert not a.out.exists();h=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest();load=lambda p:json.loads(Path(p).read_text());c=load(a.consumption);captured=load(a.runtime_before);sys.path.insert(0,str(a.root/'proof/frama-c/specs/tools'))
def module(n,p):
 s=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
m=module('checked_importer',a.root/'proof/frama-c/specs/tools/import_contracts.py');inv=module('inventory',a.root/'proof/frama-c/codebase/inventory.py');task=a.baseline/'ipv4__arp_cache.c/arpCreateEntry';commands={};bindings={}
def bind(p):
 p=Path(p).resolve();assert captured.get(str(p))==h(p),('Uncaptured selection input',p);bindings[str(p)]=h(p);return p
for n,p in [('wp',task/'command.txt'),('eva',task/'eva/arpCreateEntry/command.txt')]:
 bind(p);v=shlex.split(p.read_text());units=[]
 for x in v:
  if x.endswith('.c'):
   q=Path(x);q=q if q.is_absolute()else a.root/q;bind(q);units.append(str(q.resolve()))
 commands[n]={'argv':v,'units':units}
generated=bind(task/'interfaces/callee-contracts.c');sites=m.extract(generated.read_text());assert {x['function']for x in sites}=={'ipv4UpdateOutStats','netBufferFree','netBufferGetLength'};interfaces=[];source_map=dict((name,path)for path,name in re.findall(r'/\* ([A-Za-z0-9_/]+\.c): (\w+) \*/',generated.read_text()))
for x in sites:
 src=bind(a.root/source_map[x['function']]);matches=[s for s in m.extract(src.read_text())if s['function']==x['function']and s['definition']];assert len(matches)==1 and matches[0]['body']==x['body'];interfaces.append({'function':x['function'],'generated_raw':x['raw'],'generated_line':x.get('line'),'actual_source':str(src),'actual_source_sha256':h(src),'actual_body_contract':matches[0],'selected_actual_definition':source_map[x['function']]in ['ipv4/arp_cache.c','core/net_mem.c']})
normalized=bind(Path(c['view'])/'imported.c');text=normalized.read_text();defs=inv.definitions(text);graph={}
for f in defs:
 body=text[f['body_start']:f['end']];lex=re.compile(m.TOKENS.pattern[:-1]+r'[A-Za-z_]\w*|.',re.S);all_tokens=[t[0]for t in lex.finditer(body)];assert ''.join(all_tokens)==body;tokens=[t for t in all_tokens if not t.isspace()and not t.startswith(('/*','//'))]
 graph[f['name']]=sorted({tokens[i]for i in range(len(tokens)-1)if re.fullmatch(r'[A-Za-z_]\w*',tokens[i])and tokens[i+1]=='('and tokens[i]not in ['if','while','for','switch','sizeof','alignof','__alignof__']})
roots=['arpCreateEntry','arpChangeState','arpFlushQueuedPackets','osGetSystemTime','netLock','netUnlock','osAcquireMutex','osReleaseMutex','netBufferAlloc','netBufferFree','netBufferSetLength','memPoolAlloc','memPoolFree','osAllocMem','osFreeMem'];reachable=set();pending=roots[:]
while pending:
 n=pending.pop()
 if n in reachable:continue
 reachable.add(n);pending += graph.get(n,[])
omitted_names={x['function']for x in interfaces if not x['selected_actual_definition']};assert omitted_names=={'ipv4UpdateOutStats'} and not omitted_names&reachable
caller_roots=['arpAddStaticEntry','arpResolve','arpProcessReply'];caller_reachable=set();pending=caller_roots[:]
while pending:
 n=pending.pop()
 if n in caller_reachable:continue
 caller_reachable.add(n);pending += graph.get(n,[])
assert 'ipv4UpdateOutStats'in caller_reachable
selected=[str(bind(p))for p in c['sources']];omitted={label:[u for u in row['units']if u not in selected]for label,row in commands.items()};assert str(generated)in omitted['wp']and str(generated)in omitted['eva']
for p in [a.root/'proof/frama-c/strategies.c',a.root/'proof/frama-c/core/strategies.c']:assert str(p.resolve())in omitted['wp']and str(p.resolve())in omitted['eva']
result={'bindings':bindings,'baseline_commands':commands,'new_sources':c['sources'],'resolved_new_sources':selected,'omitted_baseline_units':omitted,'generated_interface_unit':{'path':str(generated),'sha256':h(generated),'sites':interfaces,'has_implementations':False},'lexical_direct_call_graph':graph,'selected_roots':roots,'reachable_direct_names':sorted(reachable),'ordinary_caller_roots':caller_roots,'ordinary_caller_reachable_direct_names':sorted(caller_reachable),'omitted_hypotheses_reached_by_ordinary_callers':sorted(omitted_names&caller_reachable),'public_effective_contracts_for_omitted':{n:c['comparison_effective_contracts'].get(n)for n in omitted_names},'unknown_or_library_boundaries':sorted(reachable-set(graph)),'normalized_source_sha256':h(normalized),'omitted_hypothesis_qualification':'The definition-derived ipv4UpdateOutStats contract is omitted with the generated declaration-only unit. Its body is not loaded. Primary Create and selected cleanup/helper closure do not reach it, but ordinary caller closure reaches it through arpSendQueuedPackets. The remaining public-header effective interface is recorded separately; this is a changed caller hypothesis set, not retaining all baseline clauses or proving general caller network paths. Two generated memory interfaces come from actual loaded C bodies plus original H. Exact generated/source clause bindings are preserved. No successful statistics/network provider or call-preservation bridge is introduced.','strategy_qualification':'Baseline uses the two checked strategy source units and tip+Memory selection; fresh schedule omits those units and uses qed/alt-ergo/z3/cvc5 at1s/par1. Baseline is15s diagnostic, not a certificate or matched-portfolio proof comparison.','clock_qualification':{'resolved':load(Path(c['view'])/'clock-resolution.json'),'scope':'Exact canonical model-header clock interface imported without including its proof-header helper providers. Actual os_port_none.c clock is newly available; baseline generated absent-provider defaults are diagnostic only. This selection audit is not helper proof.'},'entry_qualification':'Baseline Eva generated entry and saved state are excluded; new finite contexts and fresh combined/independent processes do not load old state. Actual os_port_none.c and core/net.c are newly included relative to baseline selected units. Baseline entry/coverage metadata is diagnostic only; actual command units, not generic coverage prose, determine helper availability. New actual noRTOS mutex clauses are resolved from the private canonical catalog; common_helpers.h is not included as a provider.','scope':'Read-only exact argv/source/annotation-selection audit and lexical direct-call accounting, not an indirect-call resolution theorem or helper proof. All original selected C/H/loop clauses remain; omitted generated annotation sources are explicitly distinguished.','reviewed':False,'accepted':False,'certified':False};a.out.parent.mkdir(parents=True,exist_ok=True)
with a.out.open('x')as f:json.dump(result,f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
print(json.dumps({'source_bindings':len(bindings),'generated_interfaces':len(interfaces),'reachable_direct_names':len(reachable),'omitted_primary_hypotheses_unreached':True,'omitted_caller_hypotheses_reached':sorted(omitted_names&caller_reachable)}))
