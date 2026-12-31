"""Read-only final scope aggregation; no solver/native invocation or acceptance."""
from pathlib import Path
import argparse,hashlib,json,re
p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();e=a.evidence.resolve();assert not a.out.exists();a.out.mkdir(parents=True)
def load(p):return json.loads(Path(p).read_text())
def h(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
v=load(e/'validation01/result.json');n=load(e/'native-audit01/result.json');at=load(e/'native-attribution01/result.json');assert len(v['stages'])==52 and n['commands']==100 and len(at['controls'])==20
assert at['audit_sha256']==h(e/'native-audit01/result.json')
# The frozen reader's lexical cut flags do not recognize wrapped alarms.
# Retain its complete result and derive a separate conservative CSV qualification.
cut_kinds={'initialization','mem_access','pointer_value','pointer_alignment','signed_overflow','unsigned_overflow','division_by_zero','loop invariant'}
classification={};overrides=[]
for name,stage in v['stages'].items():
 if stage['kind']!='finite-eva-from':continue
 csv=e/'formal01'/name/'properties.csv';assert h(csv)==stage['properties']['raw_sha256']
 rows=[r for r in stage['properties']['rows'] if r[5] in ['Unknown','Invalid or unreachable'] and (r[4].startswith('precondition') or r[4] in cut_kinds)]
 old_flag=stage['from_scope']['pruning_or_unknown_cuts'];new_flag=old_flag or bool(rows)
 item={'csv_path':str(csv),'csv_sha256':h(csv),'raw_nonpositive_precondition_or_rte_rows':rows,'old_lexical_cut_flag':old_flag,'conservative_csv_or_lexical_cut_flag':new_flag,'from_rows':stage.get('from_rows',[]),'negative_controls':{fn:{'old_effective_invalid':c['effective_invalid'],'conservative_effective_invalid':c['effective_invalid'] and not bool(rows)} for fn,c in stage.get('negative_controls',{}).items() if c['selected_entry']},'scope':'Unknown and Invalid-or-unreachable rows are nonpositive observations, not a proof of an invalid execution. Dead rows remain in the original full table. This classification does not establish reached-path or helper closure.'}
 if new_flag and not old_flag:
  overrides.append(name);log=e/'formal01'/name/'proof.log';assert h(log)==stage['status']['log_sha256'];windows=[];pending=None
  with log.open() as stream:
   for line_number,line in enumerate(stream,1):
    if 'function ' in line and ': precondition ' in line:pending={'line':line_number,'lines':[line]}
    elif pending is not None:
     pending['lines'].append(line)
     if 'got status ' in line or line.startswith('[') or len(pending['lines'])>=256:
      if re.search(r'got\s+status\s+(?:invalid|unknown)', ''.join(pending['lines'])):windows.append(pending)
      pending=None
  item['wrapped_raw_alarms']={'path':str(log),'sha256':h(log),'windows':windows}
 classification[name]=item
supplement={'validation_path':str(e/'validation01/result.json'),'validation_sha256':h(e/'validation01/result.json'),'overridden_stages':overrides,'stages':classification,'scope':'Separate read-only CSV and wrapped-warning qualification. Original validator and result bytes are unchanged; no proof/native execution or status rewriting.'}
(a.out/'property-cut-supplement.json').write_text(json.dumps(supplement,indent=2)+'\n')
wps={k:x['wp']for k,x in v['stages'].items()if 'wp'in x};complete={k:w for k,w in wps.items()if w['completed']};empty={k:w for k,w in wps.items()if not w['completed'] and w['report_present'] and w['parse_error'] is None and v['stages'][k]['status']['returncode']==0 and v['stages'][k]['status']['timeout'] is False and load(e/'formal01'/k/'report.json')==[]};incomplete={k:w for k,w in wps.items()if not w['completed'] and k not in empty}
base=(Path(__file__).resolve().parent/'DRAFT_SCOPE.md').read_text();base=base.replace('General closure is PENDING final strict report audit.','General helper/model/caller closure remains unresolved; completed target schedules are conditional on their exact imported/library hypotheses.')
base+='\nFinal audited schedule census: '+str(len(complete))+' completed nonempty WP exports, '+str(len(empty))+' empty diagnostics and '+str(len(incomplete))+' other incomplete/failed exports. These are counts of schedules, not disjoint goal totals or a certificate.\n\n'
for name in ['wp-ntpDumpTimestamp','wp-ntpDumpExtension','wp-short-extension','wp-ntpDumpPacket','wp-ntpDumpExtensions']:
 w=wps[name];base+=f"{name}: completed={w['completed']}; passed/total={w.get('passed')}/{w.get('total')}; RTE={w.get('rte_passed')}/{w.get('rte_total')}; announced={w['announced']}.\n\n"
base+='Helper schedules remain separate: '+', '.join(name+'='+str(w.get('passed'))+'/'+str(w.get('total'))+' (completed='+str(w['completed'])+')' for name,w in wps.items() if v['stages'][name]['kind']=='independent-helper-wp')+'.\n\n'
for name,w in incomplete.items():
 stage=v['stages'][name];base+='Incomplete '+name+': rc='+str(stage['status']['returncode'])+', timeout='+str(stage['status']['timeout'])+', exported='+str(w['report_present'])+', log SHA256='+stage['status']['log_sha256']+'. Exact error lines: '+repr(stage['log']['errors'])+'. No inferred goal results.\n\n'
for name,stage in v['stages'].items():
 if stage['kind']!='finite-eva-from':continue
 for fn,control in stage.get('negative_controls',{}).items():
  if control['selected_entry']:base+='Finite false control '+fn+': effective_invalid='+str(control['effective_invalid'])+', recognized target exit='+str(control['recognized_nonbottom_exit'])+', earlier/parallel cut='+str(control['earlier_or_parallel_requirement_or_runtime_cut'])+'. Raw property and named alarm remain bound separately.\n\n'
q=load(e/'FORMAL_CAPTURE_QUALIFICATION02.json');assert len(q['actual_content_omissions'])==1
base+='Capture qualification: the baseline-generated net_config.h is absent from the formal generic outer enumeration and earlier zero-goal setup/comparison outer enumerations. The immutable formal driver explicitly rehashed every consumed dependency against the pinned consumption manifest before its first analyzer; final validation rehashed the same dictionary afterward and found no changes. These separate precheck/postcheck bindings are retained, and are not described as retrospective outer enumeration. Native preparation/execution did prospectively capture this header.102 apparent formal path omissions are prepared symlink spellings whose resolved contents were captured. PROFILE_CAPTURE_CENSUS01 and FORMAL_CAPTURE_QUALIFICATION02 preserve the exact distinction.\n\n'
base+='The first native postprocessor also rehashed its actual consumed headers/source against the closed native manifest, but its own outer enumeration omitted net_config.h and the two private modified C/H view paths. NATIVE_READER_CAPTURE_QUALIFICATION records this separate reader-scope limitation. The subsequent exact control-attribution check and final readers use explicit baseline/view/consumption input roots. No native-execution input gap is inferred or concealed.\n\n'
base+='No substantive source, helper or model refinement was applied in this task. Empty scheduler exports and open generic array/library/parameter-helper obligations were retained; no success-provider specification or initialization bridge was introduced. The next structural logger and IPv4 header logger have source-only successor preparations and require a fresh claim/profile check before analysis.\n'
base+='Native oracle qualification: timestamp matrix inputs are constructed by the actual htonl helper, while expected decimal values and field/label ordering are explicit. This is logger/helper roundtrip evidence, not an independent native conformance test of swapInt32. The separate2/2 actual-body endian WP schedules remain distinct. Extension inputs use separate byte-oriented put16 construction. NATIVE_ORACLE_SCOPE.json retains the precise limitation; no native rerun or old-result rewrite was performed.\n\n'
base+='Postprocessing qualification: the original validator retained all literal property rows, but its single-line warning scanner missed wrapped precondition alarms in '+str(len(overrides))+' finite contexts: '+', '.join(overrides)+'. property-cut-supplement.json preserves the original flags and provides a separate conservative CSV-or-lexical classification, exact nonpositive rows and wrapped raw alarm windows. These are nonpositive contexts; no From or successful-target claim follows. Effective false-control classifications are also checked against this CSV qualification. No analysis or native run was repeated.\n\n'
base+='Report lineage: final-report02 correctly retained raw statuses but grouped successful empty scheduler JSON exports with other incomplete reports because no numeric zero-goal announcement was present. This final report instead requires rc0/no timeout and the actual empty JSON array, bound to its retained raw hash. The preceding report and its capture remain unchanged. The wrapped-alarm window bound is also expanded to retain the long structural-payload precondition in full; only whitespace in the status phrase is normalized for detection, while raw lines are retained.\n\n'
(a.out/'SCOPE.md').write_text(base)
inputs=[e/'validation01/result.json',e/'native-audit01/result.json',e/'native-attribution01/result.json',e/'FORMAL_CAPTURE_QUALIFICATION.json',e/'FORMAL_CAPTURE_QUALIFICATION02.json',e/'NATIVE_READER_CAPTURE_QUALIFICATION.json',e/'PROFILE_CAPTURE_CENSUS01.json',e/'NATIVE_ORACLE_SCOPE.json',Path(__file__).resolve().parent/'DRAFT_SCOPE.md']
(a.out/'result.json').write_text(json.dumps({'inputs':{str(x):h(x)for x in inputs},'complete_nonempty_wp':len(complete),'empty_wp':len(empty),'empty_export_evidence':{k:{'path':str(e/'formal01'/k/'report.json'),'sha256':h(e/'formal01'/k/'report.json'),'status':v['stages'][k]['status']} for k in empty},'superseded_report':{'path':str(e/'final-report02/result.json'),'sha256':h(e/'final-report02/result.json'),'reason':'Empty diagnostic classification; exact WP verdicts unchanged.'},'incomplete_wp':len(incomplete),'scope_sha256':h(a.out/'SCOPE.md'),'property_cut_supplement':{'path':str(a.out/'property-cut-supplement.json'),'sha256':h(a.out/'property-cut-supplement.json'),'overridden_stages':overrides},'dependency_postcheck':v['dependency_postcheck'],'reviewed':False,'accepted':False,'certified':False},indent=2)+'\n');print(json.dumps({'completed':len(complete),'empty':len(empty),'incomplete':len(incomplete)}))
