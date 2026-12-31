"""Read-only source-bound scope/capture aggregation; no analysis or acceptance."""
from pathlib import Path
import argparse,hashlib,json,collections
p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();e=a.evidence.resolve();assert not a.out.exists()
def load(p):return json.loads(Path(p).read_text())
def h(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
v=load(e/'validation01/result.json');n=load(e/'native-audit01/result.json');at=load(e/'native-attribution01/result.json');assert len(v['stages'])==36 and n['commands']==100 and len(at['controls'])==20
assert at['audit_sha256']==h(e/'native-audit01/result.json')
wps={k:x['wp'] for k,x in v['stages'].items() if 'wp' in x};complete={k:w for k,w in wps.items() if w['completed']};empty={k:w for k,w in wps.items() if not w['completed'] and w['report_present'] and w['parse_error'] is None and v['stages'][k]['status']['returncode']==0 and v['stages'][k]['status']['timeout'] is False and load(e/'formal01'/k/'report.json')==[]};incomplete={k:w for k,w in wps.items() if not w['completed'] and k not in empty}
consumption=load(e/'consumption02/consumption.json');before=load(e/'formal-full01/inputs-before.json');assert before==load(e/'formal-full01/inputs-after.json');resolved={str(Path(path).resolve()):digest for path,digest in before.items()};coverage=[]
for group,dependencies in consumption['dependencies'].items():
 for path,digest in dependencies.items():
  exact=before.get(path)==digest;content=resolved.get(str(Path(path).resolve()))==digest;assert exact or content,('Actual consumed dependency omitted',group,path)
  assert h(path)==digest;coverage.append({'group':group,'path':path,'resolved':str(Path(path).resolve()),'sha256':digest,'exact_path_captured':exact,'resolved_content_captured':content})
classification={}
for name,stage in v['stages'].items():
 if stage['kind']!='finite-eva-from':continue
 classification[name]={'completed':stage['status']['returncode']==0 and stage['status']['timeout'] is False,'from_rows':stage.get('from_rows',[]),'from_scope':stage.get('from_scope'),'csv_unresolved_cuts':stage.get('csv_unresolved_cuts',[]),'dead_properties':len(stage.get('dead_property_rows',[])),'negative_controls':{fn:c for fn,c in stage.get('negative_controls',{}).items() if c['selected_entry']},'target_end_blocks':stage['log']['target_end_blocks']}
base=(Path(__file__).parent/'DRAFT_SCOPE.md').read_text();base+='\nFinal audited schedule census: '+str(len(complete))+' completed nonempty WP exports, '+str(len(empty))+' successful empty diagnostics and '+str(len(incomplete))+' incomplete/failed exports. These are schedule counts, not disjoint goal totals.\n\n'
for name in ['wp-ntpDumpNtsAeadExtension','wp-short-structural','wp-malformed-structural','wp-ntpDumpExtension','wp-ntpDumpExtensions']:
 w=wps[name];base+=f"{name}: completed={w['completed']}; passed/total={w.get('passed')}/{w.get('total')}; RTE={w.get('rte_passed')}/{w.get('rte_total')}; announced={w['announced']}.\n\n"
for name,w in incomplete.items():
 s=v['stages'][name];base+='Incomplete '+name+': rc='+str(s['status']['returncode'])+', timeout='+str(s['status']['timeout'])+', exported='+str(w['report_present'])+', log SHA256='+s['status']['log_sha256']+'. Error lines: '+repr(s['log']['errors'])+'. No inferred verdicts.\n\n'
base+='Independent helper outcomes: '+', '.join(k+'='+str(w.get('passed'))+'/'+str(w.get('total')) for k,w in wps.items() if v['stages'][k]['kind']=='independent-helper-wp')+'. Empty scheduler schedules do not establish nonempty helper closure.\n\n'
for name,c in classification.items():
 for fn,q in c['negative_controls'].items():base+=f"Finite false control {fn}: effective_invalid={q['effective_invalid']}, target non-bottom exit={q['recognized_nonbottom_exit']}, unresolved input/runtime cut={q['earlier_or_parallel_requirement_or_runtime_cut']}. Named raw alarm and exact source/property remain separate.\n\n"
base+='Finite From observations (separate entry contexts, never added into a universal dependency proof):\n\n'
for name,c in classification.items():
 counts={fn:dict(collections.Counter(r[5] for r in c['from_rows'] if r[3]==fn)) for fn in sorted({r[3] for r in c['from_rows']})}
 c['from_status_counts_by_function']=counts
 base+=name+': '+repr(counts)+'; unresolved input/runtime cuts='+str(c.get('from_scope',{}).get('pruning_or_unknown_cuts'))+'.\n\n'
base+='Actual native programs: '+', '.join(x['name']+'='+str(x['total']) for x in n['positive'])+'. Twenty negative executions retain exact raw categories and first-frame attribution. No successful provider or executable source repair was needed or introduced.\n\n'
base+='The short/malformed assignments do not supply active logging preservation, general output equality or callback/library closure. General target/helper/ordinary-caller obligations remain unresolved where their separate schedules show open or missing results. No substantive contract/helper/model refinement was used after the initial frozen attempt. Reader draft revisions only clarified Dead versus Unknown/RTE property classification; preceding drafts and exact deltas remain source assets.\n\n'
base+='All '+str(len(coverage))+' actual preparation dependency bindings are checked against the prospective formal before/after manifest (exact lexical path or explicitly recorded resolved content). This is separate from semantic model validity. Prior publication anchors were supplemented during the run, while the activation already bound the immediate predecessor seal/result/handoff. No retroactive initial-capture claim is made.\n'
a.out.mkdir(parents=True);(a.out/'SCOPE.md').write_text(base)
inputs=[e/'validation01/result.json',e/'native-audit01/result.json',e/'native-attribution01/result.json',e/'consumption02/consumption.json',e/'formal-full01/inputs-before.json',e/'formal-full01/inputs-after.json',Path(__file__).parent/'DRAFT_SCOPE.md']
r={'inputs':{str(x):h(x) for x in inputs},'complete_nonempty_wp':len(complete),'empty_wp':len(empty),'incomplete_wp':len(incomplete),'scope_sha256':h(a.out/'SCOPE.md'),'dependency_capture_coverage':coverage,'finite_context_classification':classification,'overlap_pairs':v['overlaps'],'reviewed':False,'accepted':False,'certified':False}
(a.out/'result.json').write_text(json.dumps(r,indent=2)+'\n');print(json.dumps({'completed':len(complete),'empty':len(empty),'incomplete':len(incomplete),'actual_dependencies':len(coverage)}))
