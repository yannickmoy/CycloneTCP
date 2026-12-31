"""One-shot unreviewed delivery, with raw modes and model boundaries separate."""
from pathlib import Path
import argparse
import datetime
import json
import os
from raw_reader import sha

p = argparse.ArgumentParser()
p.add_argument('--evidence', type=Path, required=True)
a = p.parse_args()
e, root = a.evidence.resolve(), Path.cwd()
rp = Path(__file__).resolve().parent.parent
candidate = rp.parents[2] / 'contracts/packages/router-advertisement-lifecycle/ipv6-text-header-continuous-v1'
byte_candidate=candidate.parent/'ipv6-text-header-byte-header-continuous-v1'
for name in ['tests1', 'reader1', 'nativecheck1', 'audit1']:
    assert json.loads((e / (name + '-full/freeze.json')).read_text())['unchanged']
    assert json.loads((e / (name + '-wrapper-status.json')).read_text()) == {'exit': 0}
    if name != 'tests1':
        assert json.loads((e / (name + '-raw/freeze.json')).read_text())['unchanged']
assert not (e / 'completion-manifest.json').exists()
reports = json.loads((e / 'reader1/reports.json').read_text())
audit = json.loads((e / 'audit1/audit.json').read_text())
native = json.loads((e / 'nativecheck1/native.json').read_text())
identities = ['ipv6/ipv6.c:ipv6AddrToString:1', 'ipv6/ipv6.c:ipv6DumpHeader:1']

def ref(path):
    return {'path': str(path), 'sha256': sha(path)}

scope = [
    'Actual IPv6 enabled DEBUG trace5/Linux profile, measured40-byte packed header and16-byte address,64-bit size_t and little-endian native ABI. Disabled trace profiles are separate.',
    'Formatter requires readable initialized eight16-bit words and either NULL selecting the actual static40-byte array, or a writable40-byte output region. Output bytes need not initially be initialized. No separation requirement is introduced; aliases are permitted by the candidate, with unresolved model/callee obligations retained.',
    'Formatter attempts termination/no-exit and pointer-return selection/non-NULL posts. Three real loops have bound/variant annotations; output effects remain unbounded. No exact RFC formatting, initialized-string, length, source-preservation or whole write-frame theorem is claimed.',
    'Initial Header used whole-object validity/initialization on the actual packed struct with a flexible payload array at byte40. Both initial modes aborted in duplicate IsInit/undefined-array-size translation. The separate final Header theorem requires readable initialized fixed bytes0..39; no byte-to-typed initialization or semantic-equivalence bridge is assumed. Its payload remains unused; no output/input-preservation or bounded write-frame claim.',
    'Actual noRTOS suspend/resume and endian16 bodies are independently selected. Original swapInt32 is exposed because the whole endian translation unit triggers the importer library-override guard; independent support checks do not imply a call from either primary.',
    'Header is an actual formatter caller. Separate modular wrappers exercise explicit/static-zero formatting and an initialized header. No packet-processing public caller or general network-path closure is inferred.',
    'Native real sprintf/fprintf/noRTOS/endian16 bodies:19 direct formatter plus2 direct header positive calls and2 reached false aborts per view. Static reuse, canaries, readonly input, asymmetric network bytes, exact header text and a real /dev/full error are finite GCC/Linux/UBSan observations. Four nested formatter calls are a source-derived count, not dynamic coverage instrumentation.'
]
limitations = [
    'Both final modes and actual-body From/Eva retain all observed stdio, variadic, initialization, alignment, packed/union and unsupported-check diagnostics. No successful logger/provider or initialized-result bridge is supplied. Context completion does not close real libc effects or physical I/O termination.',
    'Full7-column CSV rows, continuations, duplicates, statuses and From rows remain lossless. Selected goal closure, helper closure and complete API correctness are different claims. Empty or missing exports are not certificates.',
    'Public target prototypes remain unannotated in the consumed private view; effective imported C-definition contracts are checked. Original noRTOS header is unannotated while private C-definition candidates are independently checked. Original endian declaration/definition contracts are unchanged.',
    'False-control efficacy requires its named rejected post and own nonbottom target exit, or a separately identified modular false goal. Earlier alarms, Unknown requirements and missing reports remain ineffective. Finite reached controls do not establish consistency for every allowed alias or initialized-memory model.',
    'negativeTextOutput tests the conservative40-byte output requirement with a3-byte array sufficient for its actual all-zero rendering. Candidate-precondition rejection is not an actual buffer-overflow witness. No separation precondition exists, so no artificial false-separation test is invented.',
    'Baseline15s timeouts are diagnostic. Its outer capture changed only two private Git indexes; exact original source/profile qualification is preserved. No baseline proof claim or retrospective capture enlargement.',
    'setup1 failed before analysis because whole-unit endian inclusion needed an explicit swapInt32 original-definition override. Its closed unchanged capture, exact correction map and setup2 success are preserved. No target/helper executable, model, contract or fixture change was used for this tooling correction.',
    'Native extraction retains actual declarations/global prefixes and verbatim selected bodies; function-local static buffer stays inside the formatter. Five selected definitions are linkage inventory, not universal execution coverage. Full original/candidate preprocessing tokens are compared separately from raw byte differences.',
    'One separate Header refinement changed only two memory requirements and explanatory comment; original bodies, helpers, loops, profile and fixtures stayed unchanged. Four initial final helper reports are reused only by exact source/profile/merged-contract identity, with original hashes/argv and no new helper count. Formatter final mode remains original; Header final mode is the byte variant. Initial native observations were not rerun or promoted to the byte theorem.',
    'The unexecuted byte-preflight reader originally expected uint8 spelling; actual parsed ACSL prints unsigned char const. A separately preserved exact reader correction checks the two canonical byte ranges. No proof/native rerun or target contract correction followed that reader change.',
    'The byte-header modular initialized-struct caller fails before export with Undefined array-size (uint8[]), exit1; it has no completed proof report. The initial caller remains separately3/4, with open initialized_header requirement. Successful target byte schedules do not close this ordinary storage/model boundary.',
    'No production fix, Bytes acceptance or canonical promotion. Future consumers must match source/profile/contracts and retain all open stdio/helper/model cuts. Coordinator review and acceptance remain pending.'
]
result = {
    'schema': 'continuous-functional-investigation-v1',
    'reviewed': False, 'accepted': False, 'certified': False, 'worker_self_reviewed': True,
    'primary_identities': identities, 'selected_primary_count': 2,
    'fully_closed_primary_count': 0, 'unresolved_primary_identities': identities,
    'source_root': str(root), 'source_snapshot': ref(root.parent / 'SOURCE_SNAPSHOT.json'),
    'initial_interfaces': ref(candidate / 'interfaces.json'),'final_header_interfaces':ref(byte_candidate/'interfaces.json'),'final_mode_origins':reports['final_mode_origins'],'historical_header_final_modes':reports['historical_header_final_modes'],
    'reports': ref(e / 'reader1/reports.json'), 'source_audit': ref(e / 'audit1/audit.json'),
    'native': native, 'summary': reports['summary'], 'controls': reports['control_summary'],
    'final_primary_modes': reports['final_primary_modes'],'caller_modes':{phase:[{'name':row['name'],'wp':row['wp'],'analysis_status':row['analysis_status']} for row in reports['phases'][phase]] for phase in ['callers1','byte-callers1']},
    'stdio_model_boundaries': reports['logger_model_boundaries'],
    'refinements_used': 1, 'source_versions_vs_main': audit['current_main_source_differences'],
    'confirmed_implementation_fixes': [], 'scope': scope, 'limitations': limitations,
    'replay': {
        'formal': str(rp / 'ipv6-text-header-execution-continuous-v2/execute.py'),
        'native': str(rp / 'ipv6-text-header-native-execution-continuous-v2/execute.py'),'header_followup':str(rp/'ipv6-text-header-byte-refinement-continuous-v1/execute.py'),
        'read_only': str(Path(__file__).parent / 'execute_post.py')},
    'raw_stage_identity_policy': 'Exact argv/cwd, nonempty successful schedule, unique(goal,behavior) and full4field identity, passed iff Valid, raw7column CSV and continuations/duplicates; solver variance is not acceptance.'
}
(e / 'result.json').write_text(json.dumps(result, indent=2) + '\n')
lines = ['# IPv6 address formatter and header dump investigation', '',
    'Local self-reviewed investigation; **reviewed=false, accepted=false, certified=false**. Two selected primaries; zero fully closed general APIs. Supporting helpers are separate.', '',
    '| Primary | Mode | Valid/total | Classification |', '|---|---|---|---|']
for name, modes in reports['final_primary_modes'].items():
    for mode, row in modes.items():
        lines.append(f"| {name} | {mode} | {row['passed']}/{row['total']} | {row['classification']} |")
lines += ['', '## Scope', ''] + ['- ' + x for x in scope]
lines += ['', '## Qualifications', ''] + ['- ' + x for x in limitations]
lines += ['', f"Controls: {reports['control_summary']['effective']} effective, {reports['control_summary']['ineffective']} ineffective; exact first alarm and own target-exit evidence retained.", '',
    'Captured policy31, feature15 and reader tests passed. No implementation repair proposed.', '',
    'Prepared successors: Hop-by-Hop/Fragment formatting, then extension-header skipping and option parsing.']
(e / 'HANDOFF.md').write_text('\n'.join(lines) + '\n')
publication = {
    'reviewed': False, 'accepted': False, 'certified': False,
    'interfaces': ref(candidate / 'interfaces.json'),'header_variant_interfaces':ref(byte_candidate/'interfaces.json'),'header_effective_binding':ref(e/'byte-preflight1/result.json'),
    'contracts': {x.stem: sha(x) for x in candidate.glob('*.acsl.in')},
    'effective_binding': ref(e / 'preflight1/result.json'),
    'canonical_action': 'Pending coordinator review; lane candidate is not integrated canonical reuse.',
    'consumers': ['ipv6AddrToString', 'ipv6DumpHeader', 'constructed helper/explicit/static/header/control wrappers'],
    'affected_ordinary_consumers': ['ipv6DumpHeader', 'IPv6 packet-processing callers excluded from this investigation'],
    'ordinary_consumers_revalidated': False,
    'helper_qualification': 'Actual header consumer attempted; its formatter/logger cuts remain open. No packet-processing validation.'
}
(e / 'publication-consumption.json').write_text(json.dumps(publication, indent=2) + '\n')
paths, links = set(), {}
roots = [e] + list(rp.glob('ipv6-text-header-*')) + [candidate,byte_candidate,
    rp / 'original-body-adapter-continuous-v3', rp / 'original-body-reuse-continuous-v6',
    rp / 'continuous-runtime-v3', rp / 'continuous-source-v4']
for directory in roots:
    for file in directory.rglob('*'):
        if file.is_symlink():
            links[str(file)] = os.readlink(file)
        if file.is_file() and '__pycache__' not in file.parts:
            paths.add(file)
paths.add(root.parent / 'SOURCE_SNAPSHOT.json')
files = {str(x): sha(x) for x in sorted(paths)}
manifest = {'schema': 'immutable-local-submission-v1', 'reviewed': False, 'accepted': False,
    'certified': False, 'created_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'files': files, 'symlinks': links, 'result_sha256': sha(e / 'result.json'),
    'handoff_sha256': sha(e / 'HANDOFF.md'),
    'qualifications': 'Original source snapshots and raw evidence retained externally. Installed runtime hashes are recorded; no claim that installed runtime bytes are archived copies.'}
(e / 'completion-manifest.json').write_text(json.dumps(manifest, indent=2) + '\n')
os.sync()
for path, digest in files.items():
    assert sha(path) == digest, path
for path, target in links.items():
    assert os.readlink(path) == target, path
receipt = {'files': len(files), 'symlinks': len(links),
    'manifest_sha256': sha(e / 'completion-manifest.json'),
    'handoff_sha256': sha(e / 'HANDOFF.md'), 'result_sha256': sha(e / 'result.json'),
    'all_entries_rehashed': True}
(e / 'seal-verification.json').write_text(json.dumps(receipt, indent=2) + '\n')
os.sync()
print(json.dumps(receipt, indent=2))
