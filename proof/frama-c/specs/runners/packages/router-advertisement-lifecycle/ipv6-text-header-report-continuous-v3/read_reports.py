"""Read both source-bound variants separately; never synthesize a proof union."""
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
    common = {'phase': phase, 'name': name, 'log_sha256': stage['analysis_log_sha256']}
    labels = {'negativeTextPointer': 'address_storage', 'negativeTextWords': 'initialized_words',
              'negativeTextOutput': 'output_storage', 'negativeHeaderPointer': 'header_storage',
              'negativeHeaderInitialization': 'initialized_header'}
    if name in labels:
        label = labels[name]
        callee = 'ipv6AddrToString' if name.startswith('negativeText') else 'ipv6DumpHeader'
        intended = [r for r in rows if r['function'] == name and r['property kind'] == 'precondition of ' + callee and label + ':' in r['property']]
        bad = [r for r in intended if r['status'] == 'Invalid or unreachable']
        source_bound = any(r['file'] == 'ipv6-text-header-entry.c' and 'ipv6-text-header-entry.c:' + r['line'] + ':' in first for r in bad)
        effective = stage['analysis_status'] == {'returncode': 0} and bool(bad) and source_bound and ('function ' + callee + ': precondition') in first and label in first
        return common | {'label': label, 'effective': bool(effective), 'intended_rows': intended,
            'first_alarm': first, 'qualification': 'Only the intended first source-bound requirement rejection is effective. Candidate-domain rejection need not be an actual C storage defect.'}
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
    setup = 'byte-setup1' if phase.startswith('byte-') else 'setup2'
    source_bound = any(r['file'] == 'project.acsl' and str(e / setup / 'parse/resolved/project.acsl') + ':' + r['line'] + ':' in first for r in bad)
    effective = stage['analysis_status'] == {'returncode': 0} and bool(bad) and 'false_control' in first and ('function ' + function + ':') in first and source_bound and reachable
    return common | {'effective': bool(effective), 'intended_rows': bad, 'first_alarm': first,
        'own_final_state': block, 'nonbottom_target_exit': bool(reachable),
        'qualification': 'Earlier model/RTE alarms prevent efficacy even if the false post is later Invalid or unreachable. Native reachability remains separate.'}

def main():
    p = argparse.ArgumentParser()
    p.add_argument('--evidence', type=Path, required=True)
    p.add_argument('--out', type=Path, required=True)
    a = p.parse_args()
    e = a.evidence.resolve()
    a.out.mkdir()
    expected = {'assess1': 11, 'final1': 11, 'controls1': 9, 'callers1': 3,
                'byte-assess1': 2, 'byte-final1': 2, 'byte-controls1': 4, 'byte-callers1': 1}
    result = {'reviewed': False, 'accepted': False, 'certified': False,
              'phases': {}, 'controls': [], 'no_aggregate_proof_claim': True}
    for phase, count in expected.items():
        assert json.loads((e / (phase + '-full/freeze.json')).read_text())['unchanged']
        assert json.loads((e / (phase + '-full/status.json')).read_text())['exit'] == 0
        stages = json.loads((e / phase / 'stages.json').read_text())
        assert len(stages) == count and len({r['name'] for r in stages}) == count, phase
        assert all(r['wrapper_exit'] == 0 for r in stages), phase
        result['phases'][phase] = [read_stage(e / phase / r['name'], r) for r in stages]
    for phase in ['controls1', 'byte-controls1']:
        result['controls'].extend(control(e, phase, row) for row in result['phases'][phase])
    result['logger_model_boundaries'] = []
    result['initialization_model_failures'] = []
    for phase, targets in [('assess1', ['ipv6AddrToString', 'ipv6DumpHeader']),
                           ('final1', ['ipv6AddrToString', 'ipv6DumpHeader']),
                           ('byte-assess1', ['ipv6DumpHeader']), ('byte-final1', ['ipv6DumpHeader'])]:
        for target in targets:
            stage = e / phase / ('context-' + target)
            text = (stage / 'analysis.log').read_text(errors='replace')
            result['logger_model_boundaries'].append({'phase': phase, 'target': target,
                'generated_stdio_specs': {fn: ('Neither code nor specification for function ' + fn) in text for fn in ['fprintf', 'sprintf']},
                'variadic_From_fixed_arguments_only': 'variadic call detected. Using only 2 argument(s).' in text,
                'analysis_log_sha256': sha(stage / 'analysis.log'),
                'qualification': 'Actual stdout/formatting dependencies, alias preservation and physical I/O termination are not closed by generated stdio interfaces. No initialized-output bridge.'})
    for phase, stages in result['phases'].items():
        for stage in stages:
            file = e / phase / stage['name'] / 'analysis.log'
            text = file.read_text(errors='replace')
            failures = [line for line in text.splitlines() if 'Duplicate definition' in line and 'IsInit_' in line]
            if failures:
                result['initialization_model_failures'].append({'phase': phase, 'stage': stage['name'],
                    'lines': failures, 'analysis_status': stage['analysis_status'], 'log_sha256': sha(file)})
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
                     for phase in ['controls1', 'byte-controls1']},
        'qualification': 'Counts are stage-scoped runs across distinct contract variants, not a union of primary theorems.'}
    result['final_primary_modes'] = {}
    result['final_mode_origins'] = {}
    for name, phase in [('ipv6AddrToString', 'final1'), ('ipv6DumpHeader', 'byte-final1')]:
        result['final_primary_modes'][name] = {mode: next(row for row in result['phases'][phase] if row['name'] == mode + '-' + name)['wp'] for mode in ['context', 'independent']}
        result['final_mode_origins'][name] = {'phase': phase,
            'scope': 'Initial unchanged formatter contract/body/profile' if phase == 'final1' else 'Distinct fixed-header-byte contract; no byte-to-typed initialization implication assumed'}
    result['historical_header_final_modes'] = {mode: next(row for row in result['phases']['final1'] if row['name'] == mode + '-ipv6DumpHeader')['wp'] for mode in ['context', 'independent']}
    result['refinement_qualification'] = 'Header only: two whole-FAM-object memory requirements replaced by fixed-size byte ranges. Formatter final records retain their original variant; no whole-project or cross-variant proof union. Exact unchanged support identity is audited separately; those helper runs are not new follow-up runs.'
    (a.out / 'reports.json').write_text(json.dumps(result, indent=2) + '\n')
    os.sync()
    print(json.dumps({'summary': result['summary'], 'controls': result['control_summary']}, indent=2))

if __name__ == '__main__':
    main()
