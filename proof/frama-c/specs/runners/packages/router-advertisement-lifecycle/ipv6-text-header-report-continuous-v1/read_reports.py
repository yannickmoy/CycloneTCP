"""Read exact source-bound reports without synthesizing proof schedules."""
from pathlib import Path
import argparse,json,re,os,collections
from raw_reader import read_stage,sha

def first_alarm(log):
 m=re.search(r'\[eva:alarm\]([\s\S]*?)(?=\n\[|\Z)',log)
 return m.group(0) if m else ''
def target_exit(log,name):
 m=re.search(r'\[eva:final-states\][ \t]*(?:\n[ \t]*)?Values at end of function '+re.escape(name)+r':',log)
 b=re.split(r'\n\[',log[m.end():],maxsplit=1)[0] if m else ''
 return bool(m) and not re.search(r'BOTTOM|bottom|⊥|UNREACHABLE|unreachable|NON TERMINATING FUNCTION',b),b

def main():
 p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();e=a.evidence.resolve();a.out.mkdir()
 expected={'assess1':11,'final1':11,'controls1':9,'callers1':3}
 result={'reviewed':False,'accepted':False,'certified':False,'phases':{},'controls':[],'no_aggregate_proof_claim':True}
 for phase,n in expected.items():
  freeze=json.loads((e/(phase+'-full/freeze.json')).read_text());assert freeze['unchanged'];rows=json.loads((e/phase/'stages.json').read_text());assert len(rows)==n and len({r['name'] for r in rows})==n,(phase,len(rows));assert all(r['wrapper_exit']==0 for r in rows)
  result['phases'][phase]=[read_stage(e/phase/r['name'],r) for r in rows]
 labels={'negativeTextPointer':'address_storage','negativeTextWords':'initialized_words','negativeTextOutput':'output_storage','negativeHeaderPointer':'header_storage','negativeHeaderInitialization':'initialized_header'}
 for s in result['phases']['controls1']:
  name=s['name'];d=e/'controls1'/name;log=(d/'analysis.log').read_text(errors='replace');first=first_alarm(log);rows=s['reports'].get('eva-properties.csv',{}).get('selected_rows',[])
  if name in labels:
   label=labels[name];callee='ipv6AddrToString' if name.startswith('negativeText') else 'ipv6DumpHeader';intended=[r for r in rows if r['function']==name and r['property kind']=='precondition of '+callee and label+':' in r['property']];bad=[r for r in intended if r['status']=='Invalid or unreachable'];source_bound=any(r['file']=='ipv6-text-header-entry.c' and 'ipv6-text-header-entry.c:'+r['line']+':' in first for r in bad);effective=s['analysis_status']=={'returncode':0} and bool(bad) and source_bound and ('function '+callee+': precondition') in first and label in first
   result['controls'].append({'name':name,'label':label,'effective':effective,'intended_rows':intended,'first_alarm':first,'log_sha256':s['analysis_log_sha256'],'qualification':'Intended first alarm required. Earlier alarms, Unknown or missing CSV remain ineffective.'})
  elif name.startswith('false-wp-'):
   goals=[k for k in s['wp']['keys'] if 'false_control' in k[0] or 'false_control' in k[2]];opened=[g for g in s['wp']['open'] if 'false_control' in g['goal'] or 'false_control' in g['property']];result['controls'].append({'name':name,'effective':s['wp']['classification']=='completed_nonempty' and bool(goals) and len(opened)==len(goals),'named_false_goals':goals,'named_open_goals':opened,'qualification':'Modular false-post rejection; actual-body reachability is checked separately by Eva/native.'})
  elif name.startswith('false-eva-'):
   fn=name[len('false-eva-'):];bad=[r for r in rows if r['function']==fn and r['property kind']=='postcondition' and 'false_control' in r['property'] and r['status']=='Invalid or unreachable'];reachable,block=target_exit(log,fn);result['controls'].append({'name':name,'effective':s['analysis_status']=={'returncode':0} and bool(bad) and 'false_control' in first and ('function '+fn+':') in first and any(r['file']=='project.acsl' and str(e/'setup2/parse/resolved/project.acsl')+':'+r['line']+':' in first for r in bad) and reachable,'intended_rows':bad,'first_alarm':first,'own_final_state':block,'nonbottom_target_exit':reachable,'qualification':'No transfer from another control or native profile; earlier alarms prevent efficacy.'})
  else:raise AssertionError(name)
 result['logger_model_boundaries']=[]
 for phase in ['assess1','final1']:
  for target in ['ipv6AddrToString','ipv6DumpHeader']:
   stage=e/phase/('context-'+target);text=(stage/'analysis.log').read_text(errors='replace');missing={fn:('Neither code nor specification for function '+fn) in text for fn in ['fprintf','sprintf']};variadic='variadic call detected. Using only 2 argument(s).' in text
   result['logger_model_boundaries'].append({'phase':phase,'target':target,'generated_stdio_specs':missing,'variadic_From_fixed_arguments_only':variadic,'analysis_log_sha256':sha(stage/'analysis.log'),'qualification':'Contextual completion and termination/no-exit obligations remain dependent on generated stdio specification. No actual string/output dependency or arbitrary-alias preservation theorem. Conservative negativeTextOutput rejects a3-byte region sufficient for its actual all-zero rendering; candidate restriction is not a storage-defect witness.'})
 result['summary']={phase:{'completed_nonempty':sum(s['wp']['classification']=='completed_nonempty' for s in stages),'empty':sum(s['wp']['classification']=='empty_not_certificate' for s in stages),'missing_requested':sum(s['wp']['classification']=='missing_export' for s in stages),'csv_files':sum(len(s['reports']) for s in stages),'literal_rows':sum(r['literal_rows'] for s in stages for r in s['reports'].values())} for phase,stages in result['phases'].items()}
 result['control_summary']={'effective':sum(c['effective'] for c in result['controls']),'ineffective':sum(not c['effective'] for c in result['controls'])}
 result['final_primary_modes']={name:{mode:next(s for s in result['phases']['final1'] if s['name']==mode+'-'+name)['wp'] for mode in ['context','independent']} for name in ['ipv6AddrToString','ipv6DumpHeader']}
 (a.out/'reports.json').write_text(json.dumps(result,indent=2)+'\n');os.sync();print(json.dumps({'summary':result['summary'],'controls':result['control_summary']},indent=2))
if __name__=='__main__':main()
