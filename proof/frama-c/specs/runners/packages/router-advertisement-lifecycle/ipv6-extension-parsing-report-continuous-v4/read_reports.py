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
    common = {'phase': phase, 'name': name, 'log_sha256': stage['analysis_log_sha256'],'input_guard_wrapper_exit':stage['wrapper_exit'],'provenance_qualification':('Old-runtime inner receipt stable; outer control capture later changed library.' if phase=='controls1' and stage['wrapper_exit']==0 else ('Input guard rejected changed library; diagnostic only.' if stage['wrapper_exit']!=0 else 'Fresh stable capture under the recorded phase runtime.'))}
    labels = {'negativeCountPointer': ('count_storage','ipv6SkipExtensionHeaders'),
              'negativeCountInit': ('count_initialized','ipv6ParseOptions'),
              'negativeSingle': ('single_chunk','ipv6SkipExtensionHeaders'),
              'negativePayload': ('reached_payload','ipv6SkipExtensionHeaders'),
              'negativeInitialized': ('reached_bytes_initialized','ipv6SkipExtensionHeaders'),
              'negativeOutputs': ('reached_outputs','ipv6SkipExtensionHeaders'),
              'negativeOutputSeparation': ('output_separation','ipv6SkipExtensionHeaders'),
              'negativeAction': ('no_icmp_actions','ipv6ParseOptions'),
              'negativeAncillarySeparation': ('ancillary_separation','ipv6ParseOptions'),
              'negativeWrap': ('guarded_no_wrap','netBufferAt')}
    if name in labels:
        label,callee=labels[name]
        intended=[r for r in rows if r['function']==name and r['property kind']=='precondition of '+callee and label+':' in r['property']]
        bad=[r for r in intended if r['status']=='Invalid or unreachable']
        source_bound=any(r['file']=='ipv6-extension-parsing-entry.c' and r['file']+':'+r['line']+':' in first for r in bad)
        effective=stage['wrapper_exit']==0 and stage['analysis_status']=={'returncode':0} and bool(bad) and source_bound and ('function '+callee+': precondition') in first and label in first
        return common | {'label':label,'effective':bool(effective),'intended_rows':intended,'first_alarm':first,
            'qualification':'Only intended first source-bound requirement rejection is effective. Single-chunk, full-byte initialization, no-ICMP and alias scope exclusions are not automatically required-storage or C defects.'}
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
    source_bound = any(r['file'] == 'project.acsl' and str(e / ('setup4/parse/resolved/project.acsl' if phase=='controls2' else 'setup3/parse/resolved/project.acsl')) + ':' + r['line'] + ':' in first for r in bad)
    effective = stage['wrapper_exit']==0 and stage['analysis_status'] == {'returncode': 0} and bool(bad) and 'false_control' in first and ('function ' + function + ':') in first and source_bound and reachable
    return common | {'effective': bool(effective), 'intended_rows': bad, 'first_alarm': first,
        'own_final_state': block, 'nonbottom_target_exit': bool(reachable),
        'qualification': 'Earlier model/RTE alarms prevent efficacy even if the false post is later Invalid or unreachable. Native reachability remains separate.'}

def exact_command(e,phase,row,planned):
    directory=e/phase/row['name']
    setup=json.loads((e/('setup4/parse/analysis.argv.json' if phase in ['controls2','callers1'] else 'setup3/parse/analysis.argv.json')).read_text())
    prefix=setup['argv'][:setup['argv'].index('-then')]
    for flag,name in [('-cache','cache'),('-state','state'),('-audit-prepare','analysis-audit.json')]:
        assert prefix.count(flag)==1; prefix[prefix.index(flag)+1]=str(directory/name)
    args=json.loads((e/'plans2'/planned['analysis']).read_text()); transformed=[];i=0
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
    expected = {'assess1':8,'assess2':2,'final1':11,'controls1':7,'controls2':11,'callers1':10}
    result = {'reviewed': False, 'accepted': False, 'certified': False,
              'phases': {}, 'controls': [], 'no_aggregate_proof_claim': True}
    for phase, count in expected.items():
        if phase == 'controls1':
            transition=json.loads((e/'runtime-recovery1/transition.json').read_text());result['runtime_transition']=transition
            before=json.loads((e/'controls1-full/inputs-before.json').read_text());after=json.loads((e/'controls1-full/inputs-after.json').read_text())
            assert set(before)==set(after) and {k for k in before if before[k]!=after[k]}=={transition['library']}
            assert before[transition['library']]==transition['old_sha256'] and after[transition['library']]==transition['new_sha256']
            assert json.loads((e/'controls1-full/status.json').read_text())['exit']==1
        elif phase != 'assess1':
            assert json.loads((e / (phase + '-full/freeze.json')).read_text())['unchanged']
            assert json.loads((e / (phase + '-full/status.json')).read_text())['exit'] == 0
        else:
            assert not (e/'assess1-full/inputs-after.json').exists()
            assert not (e/'assess1-full/freeze.json').exists()
            recovery=json.loads((e/'recovery-inspection2/inspection.json').read_text())
            assert recovery['historical_outer_closure_available'] is False
            assert recovery['current_inputs_equal_observation'] is True
            assert json.loads((e/'recovery-inspection2-full/freeze.json').read_text())['unchanged']
            result['interrupted_assessment']=recovery
            partial=e/'assess1/independent-ipv6SkipExtensionHeaders'
            assert not (partial/'analysis.status.json').exists()
            assert not (partial/'report.json').exists()
            result['interrupted_assessment']['qualification']='Eight completed inner source-reuse receipts, but no historical outer runtime closure. Ninth initial Skip stage interrupted/no export; two remaining Options stages run only once in assess2. Fresh final schedules are separate preplanned runs, never a synthetic union.'
        stages = json.loads((e / phase / 'stages.json').read_text())
        assert len(stages) == count and len({r['name'] for r in stages}) == count, phase
        assert [r['wrapper_exit'] for r in stages]==([0]*6+[1] if phase=='controls1' else [0]*count),phase
        result['phases'][phase] = [read_stage(e / phase / r['name'], r) for r in stages]
        key={'assess1':'assessment','assess2':'assessment-continuation','final1':'final','controls1':'controls','controls2':'controls-continuation','callers1':'callers'}[phase]
        planroot=e/'recovery-inspection2/plans' if phase=='assess2' else (e/'runtime-recovery1/plans' if phase=='controls2' else e/'plans2')
        planned=json.loads((planroot/'schedule.json').read_text())['phases'][key]
        if phase=='assess1': planned=planned[:8]
        if phase=='controls1': planned=planned[:7]
        assert [x['name'] for x in planned]==[x['name'] for x in stages]
        for row,recipe in zip(result['phases'][phase],planned): exact_command(e,phase,row,recipe)

    for phase in ['controls1','controls2']:
        result['controls'].extend(control(e, phase, row) for row in result['phases'][phase])
    result['runtime_by_phase']={phase:{'before':json.loads((e/(phase+'-full/inputs-before.json')).read_text()).get(result['runtime_transition']['library']), 'after':json.loads((e/(phase+'-full/inputs-after.json')).read_text()).get(result['runtime_transition']['library']) if (e/(phase+'-full/inputs-after.json')).exists() else None} for phase in expected}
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
                     for phase in ['controls1','controls2']},
        'qualification': 'Counts are stage-scoped controls, not proof counts or universal contract consistency.'}
    result['final_primary_modes']={name:{mode:next(row for row in result['phases']['final1'] if row['name']==mode+'-'+name)['wp'] for mode in ['context','independent']} for name in ['ipv6SkipExtensionHeaders','ipv6ParseOptions']}
    result['helper_modes']={name:{mode:next(row for row in result['phases']['final1'] if row['name']==mode+'-'+name)['wp'] for mode in (['independent'] if name=='swapInt32' else ['context','independent'])} for name in ['netBufferAt','netBufferGetLength','swapInt16','swapInt32']}
    result['refinement_qualification']='All formal and native false-post witnesses use early-return inputs; they do not establish consistency or satisfiability of the stronger active typed-byte domain. No substantive refinement. SQLite runtime change retained;11unstarted controls and10unstarted callers use fresh identical-source setup4. Seventh control failed its input guard and is ineffective. Assessment interruption retained with missing outer closure; two never-started stages continued separately; final modes remain distinct. Initial setup1 incomplete public ancillary type and setup2 undeclared swap32 original-body override were rejected before analysis; fresh setup3 passed. Definition requirements/posts and two original candidate loop annotations retained. Options public-header propagation is not installed; effective C-definition import checked.'
    (a.out / 'reports.json').write_text(json.dumps(result, indent=2) + '\n')
    os.sync()
    print(json.dumps({'summary': result['summary'], 'controls': result['control_summary']}, indent=2))

if __name__ == '__main__':
    main()
