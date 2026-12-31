"""Read separate source-bound modes; never synthesize a proof union."""
from pathlib import Path
import argparse
import json
import os
import re
from raw_reader import read_stage, sha

def first_alarm(log):
    match = re.search(r'\[eva:alarm\]([\s\S]*?)(?=\n\[|\Z)', log)
    return match.group(0) if match else ''

def target_exit(log, name):
    match = re.search(r'\[eva:final-states\][ \t]*(?:\n[ \t]*)?Values at end of function ' + re.escape(name) + ':', log)
    block = re.split(r'\n\[', log[match.end():], maxsplit=1)[0] if match else ''
    return bool(match) and bool(block.strip()) and not re.search(r'BOTTOM|bottom|⊥|UNREACHABLE|unreachable|NON TERMINATING FUNCTION', block), block

def control(e, phase, stage):
    name = stage['name']
    log = (e / phase / name / 'analysis.log').read_text(errors='replace')
    first = first_alarm(log)
    rows = stage['reports'].get('eva-properties.csv', {}).get('selected_rows', [])
    common = {'phase': phase, 'name': name, 'log_sha256': stage['analysis_log_sha256'],'input_guard_wrapper_exit':stage['wrapper_exit'],'provenance_qualification':('Fresh stable capture; failed input guard remains diagnostic.' if stage['wrapper_exit']!=0 else 'Fresh stable capture under the recorded phase runtime.')}
    labels = {'negativeOffset': ('offset_storage','ipv6ParseHopByHopOptHeader'),
              'negativeOffsetInit': ('offset_initialized','ipv6ParseDestOptHeader'),
              'negativeCount': ('count_storage','ipv6ParseHopByHopOptHeader'),
              'negativeCountInit': ('count_initialized','ipv6ParseDestOptHeader'),
              'negativeSingle': ('single_chunk','ipv6ParseHopByHopOptHeader'),
              'negativeReachedLength': ('reached_length_initialized','ipv6ParseHopByHopOptHeader')}
    if name in labels:
        label,callee=labels[name]
        intended=[r for r in rows if r['function']==name and r['property kind']=='precondition of '+callee and label+':' in r['property']]
        bad=[r for r in intended if r['status']=='Invalid or unreachable']
        source_bound=any(r['file']=='ipv6-options-header-entry.c' and r['file']+':'+r['line']+':' in first for r in bad)
        effective=stage['wrapper_exit']==0 and stage['analysis_status']=={'returncode':0} and bool(bad) and source_bound and ('function '+callee+': precondition') in first and label in first
        return common | {'label':label,'effective':bool(effective),'intended_rows':intended,'first_alarm':first,
            'qualification':'Only intended first source-bound requirement rejection is effective. Single-chunk and guarded metadata/typed-field requirements are not automatically required-storage or C defects.'}
    if name.startswith('false-wp-'):
        goals = [key for key in stage['wp']['keys'] if 'false_control' in key[0] or 'false_control' in key[2]]
        opened = [g for g in stage['wp']['open'] if 'false_control' in g['goal'] or 'false_control' in g['property']]
        effective = stage['wp']['classification'] == 'completed_nonempty' and bool(goals) and len(opened) == len(goals)
        return common | {'effective': bool(effective), 'named_false_goals': goals, 'named_open_goals': opened,
            'qualification': 'Modular false-post rejection. Actual-body reachability and candidate consistency are separate checks; no transfer from another variant.'}
    assert name.startswith('false-eva-'), name
    function = name[len('false-eva-'):]
    bad = [r for r in rows if r['function'] == function and r['property kind'] == 'postcondition' and 'false_control' in r['property'] and r['status'] == 'Invalid or unreachable']
    reachable, block = target_exit(log, function)
    source_bound = any(r['file'] == 'project.acsl' and str(e / 'setup2/parse/resolved/project.acsl') + ':' + r['line'] + ':' in first for r in bad)
    effective = stage['wrapper_exit']==0 and stage['analysis_status'] == {'returncode': 0} and bool(bad) and 'false_control' in first and ('function ' + function + ':') in first and source_bound and reachable
    return common | {'effective': bool(effective), 'intended_rows': bad, 'first_alarm': first,
        'own_final_state': block, 'nonbottom_target_exit': bool(reachable),
        'qualification': 'Earlier model/RTE alarms prevent efficacy even if the false post is later Invalid or unreachable. Native reachability remains separate.'}

def exact_command(e,phase,row,planned):
    directory=e/phase/row['name']
    setup=json.loads((e/'setup2/parse/analysis.argv.json').read_text())
    prefix=setup['argv'][:setup['argv'].index('-then')]
    for flag,name in [('-cache','cache'),('-state','state'),('-audit-prepare','analysis-audit.json')]:
        assert prefix.count(flag)==1; prefix[prefix.index(flag)+1]=str(directory/name)
    args=json.loads((e/'plans1'/planned['analysis']).read_text()); transformed=[];i=0
    output={'-report-csv','-wp-report-json','-wp-session','-wp-out','-ocode'}
    while i<len(args):
        flag=args[i]
        if flag=='-eva-msg-key':
            assert args[i+1]=='-initial-state';transformed.append('-eva-msg-key=-initial-state');i+=2
        elif flag in output:
            value=Path(args[i+1]);assert not value.is_absolute() and '..' not in value.parts
            transformed += [flag,str(directory/value)];i+=2
        else: transformed.append(flag);i+=1
    assert row['actual_command']=={'argv':prefix+['-then']+transformed,'cwd':setup['cwd']},(phase,row['name'],'actual argv mismatch')
    row['exact_planned_command_verified']=True

def main():
    p = argparse.ArgumentParser()
    p.add_argument('--evidence', type=Path, required=True)
    p.add_argument('--out', type=Path, required=True)
    a = p.parse_args()
    e = a.evidence.resolve()
    a.out.mkdir()
    expected = {'assess1':10,'final1':10,'controls1':12,'callers1':9}
    result = {'reviewed':False,'accepted':False,'certified':False,'phases':{},'controls':[],'no_aggregate_proof_claim':True}
    schedule=json.loads((e/'plans1/schedule.json').read_text())['phases']
    for phase,count in expected.items():
        assert json.loads((e/(phase+'-full/freeze.json')).read_text())['unchanged']
        assert json.loads((e/(phase+'-full/status.json')).read_text())['exit']==0
        stages=json.loads((e/phase/'stages.json').read_text())
        assert len(stages)==count and len({r['name'] for r in stages})==count
        assert all(r['wrapper_exit']==0 for r in stages)
        result['phases'][phase]=[read_stage(e/phase/r['name'],r) for r in stages]
        key={'assess1':'assessment','final1':'final','controls1':'controls','callers1':'callers'}[phase]
        planned=schedule[key];assert [r['name'] for r in stages]==[r['name'] for r in planned]
        for row,recipe in zip(result['phases'][phase],planned):exact_command(e,phase,row,recipe)
    result['controls']=[control(e,'controls1',r) for r in result['phases']['controls1']]
    result['model_failures'] = []
    for phase,stages in result['phases'].items():
        for stage in stages:
            text=(e/phase/stage['name']/'analysis.log').read_text(errors='replace')
            lines=[line for line in text.splitlines() if any(x in line for x in ['Duplicate definition','Undefined array-size','Unsupported','Missing RTE guards','unbound variable in of_term','Missing assigns clause'])]
            if lines: result['model_failures'].append({'phase':phase,'stage':stage['name'],'lines':lines,'analysis_status':stage['analysis_status'],'log_sha256':stage['analysis_log_sha256']})
    result['summary'] = {phase: {
        'completed_nonempty': sum(row['wp']['classification'] == 'completed_nonempty' for row in stages),
        'empty': sum(row['wp']['classification'] == 'empty_not_certificate' for row in stages),
        'missing_requested': sum(row['wp']['classification'] == 'missing_export' for row in stages),
        'csv_files': sum(len(row['reports']) for row in stages),
        'literal_rows': sum(report['literal_rows'] for row in stages for report in row['reports'].values())}
        for phase, stages in result['phases'].items()}
    result['control_summary'] = {'effective': sum(c['effective'] for c in result['controls']),
        'ineffective': sum(not c['effective'] for c in result['controls']),
        'by_phase': {phase: {'effective': sum(c['effective'] for c in result['controls'] if c['phase'] == phase),
                            'ineffective': sum(not c['effective'] for c in result['controls'] if c['phase'] == phase)}
                     for phase in ['controls1']},
        'qualification': 'Counts are stage-scoped controls, not proof counts or universal contract consistency.'}
    result['final_primary_modes']={name:{mode:next(row for row in result['phases']['final1'] if row['name']==mode+'-'+name)['wp'] for mode in ['context','independent']} for name in ['ipv6ParseHopByHopOptHeader','ipv6ParseDestOptHeader']}
    result['helper_modes']={name:{mode:next(row for row in result['phases']['final1'] if row['name']==mode+'-'+name)['wp'] for mode in (['context','independent'] if name=='netBufferAt' else ['independent'])} for name in ['netBufferAt','osSuspendAllTasks','osResumeAllTasks','swapInt16','swapInt32']}
    result['refinement_qualification']='No substantive refinement. Original noRTOS C/H contracts were absent, so setup1 guard rejected before analysis; candidate2 adds fresh independently scheduled empty-body contracts. Calibration1 omitted adapter capture rejected before analysis; redundant config launch failed E2BIG without child; calibration2 adds missing exact inputs. Native active/alias backing changed64 to128 before execution, keeping old fixture and logical64; no64-byte safety claim. False-post witnesses exercise early returns only; no blanket typed-domain consistency claim. Successful second-At/logger/Options/ICMP paths remain outside primary scope; ordinary caller separate.'
    (a.out / 'reports.json').write_text(json.dumps(result, indent=2) + '\n')
    os.sync()
    print(json.dumps({'summary': result['summary'], 'controls': result['control_summary']}, indent=2))

if __name__ == '__main__':
    main()
