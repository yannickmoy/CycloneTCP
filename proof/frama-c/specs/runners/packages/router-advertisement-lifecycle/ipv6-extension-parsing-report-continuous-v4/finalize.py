"""One-shot unreviewed delivery, with raw modes and model boundaries separate."""
from pathlib import Path
import argparse
import datetime
from collections import Counter
import json
import os
from raw_reader import sha

p = argparse.ArgumentParser()
p.add_argument('--evidence', type=Path, required=True)
a = p.parse_args()
e, root = a.evidence.resolve(), Path.cwd()
rp = Path(__file__).resolve().parent.parent
candidate = rp.parents[2] / 'contracts/packages/router-advertisement-lifecycle/ipv6-extension-parsing-continuous-v2'
for name in ['tests1', 'reader1', 'nativecheck1', 'audit1']:
    assert json.loads((e / (name + '-full/freeze.json')).read_text())['unchanged']
    assert json.loads((e / (name + '-wrapper-status.json')).read_text()) == {'exit': 0}
    if name != 'tests1':
        assert json.loads((e / (name + '-raw/freeze.json')).read_text())['unchanged']
assert not (e / 'completion-manifest.json').exists()
reports = json.loads((e / 'reader1/reports.json').read_text())
audit = json.loads((e / 'audit1/audit.json').read_text())
native = json.loads((e / 'nativecheck1/native.json').read_text())
identities = ['ipv6/ipv6.c:ipv6SkipExtensionHeaders:1','ipv6/ipv6.c:ipv6ParseOptions:1']

def ref(path):
    return {'path': str(path), 'sha256': sha(path)}

scope = ['Actual IPv6 enabled DEBUG5/Linux64 little-endian profile. Measured hop2/router-alert4/option2/fragment8, size_t8, ChunkDesc16 and NetBuffer base8. Other feature/ABI profiles remain separate.', 'Fresh single-chunk helper scope: readable initialized count<=1; only first length initialized when count1. maxChunkCount, size, inactive payload and suffix fields remain unused unless a reached At succeeds. At no-wrap requirement is guarded by offset<first length; count0 accepts arbitrary offset/length and NULL unused storage.', 'Skip admits first-40-byte At failure with unused NULL output pointers and arbitrary offsets. Active first header requires fully byte-initialized first payload (stronger than reached fields), writable mutually separated outputs even if a later error occurs. Output alias with already-consumed payload or descriptor is admitted. General multi-chunk chains are excluded.', 'Skip follows actual extension/fragment/AH length fields, bounded progress and success offset/type posts. This is functional length traversal only. Later error frames and exact sequence content are not comprehensively specified; actual At returned-local initialization/pointer and packed-storage cuts remain open.', 'Options admits empty/unavailable cases with unused interface, ancillary and payload bytes. Active domain requires fully initialized payload and every option byte<128, deliberately stronger than checking reached action types; this excludes all ICMP-producing actions. Real unknown skip/discard handling and second At remain present.', 'Options non-NULL ancillary requires a writable routerAlert field separated from payload/metadata even when no RouterAlert is reached. Actual type read precedes extent rejection; RouterAlert writes precede later length rereads. Guarded function frames are present, but a guarded loop frame is not supplied; resulting cuts remain unresolved.', 'Fresh At/GetLength contracts replace broader interfaces for this single-chunk domain; original bodies, loop annotations and returned_chunk_range assertion remain. Endian16/32 actual bodies selected independently. Canonical support interfaces not independently closed remain assumptions, not inherited certificates.', 'Ordinary HopByHop/Destination option-header and ICMP error callers are independently attempted with actual bodies. Constructed segmented challenge and finite broader native observations do not establish ordinary/public/network closure.', 'Native per view:138 primary calls, 131 within intended candidate domain and7 outside, plus23 direct helper calls and7 abort controls. Broader cases include an admitted descriptor alias; outside cases include reached-only initialization, oversized descriptor count early break, segmented buffer and output overlap. Actual original helpers and UBSan run separately from formal proof.']
limitations = ['No fully closed general API certificate is claimed. Independent modular and actual-body Eva-to-WP modes are separate; open helper contracts and model cuts condition caller results. Missing/empty/failed reports never count as proof.', 'Initial assessment launcher exited143 with unknown cause. Eight completed inner source-reuse stages survive, ninth Skip stage has no report/status and two Options stages had never started. Historical outer runtime after-manifest/freeze is missing; a later independently frozen equality inspection does not restore that interval.', 'Only the two unstarted Options assessment stages ran in assess2. The original planned fresh final11 schedules are distinct; no synthetic union or replay of completed initial stages. Detached durable supervision changes orchestration only, preserving100-second analyzer/1-second prover/par1 limits.', 'Recovery inspection1 captured a narrower input enumeration than the old before-manifest reader consumed; its result is diagnostic only. Inspection2 explicitly captures every old before-manifest input, reports later equality and closes unchanged. Neither retroactively supplies old outer closure.', 'Baseline15-second timeouts are diagnostic. Baseline outer capture changed exactly two private Git indexes, while separate source/profile audit verifies other inputs. Setup1 failed on incomplete ancillary type in the public header; setup2 failed on missing explicit original-body swap32 override. Fresh setup3 passed; no target body was changed.', 'Options effective contract is attached to the C definition after the ancillary type is complete; disposable header fallback is removed. No installed public-header contract propagation or canonical acceptance is claimed. At/GetLength/Skip C/H matches and effective imported definitions are audited.', 'Typed packed/FAM/void-pointer/initialization and unsupported checks remain visible. At original returned_chunk_range assertion and Why3 translation failures are preserved. No Bytes acceptance, initialized-return bridge, successful ICMP provider or general buffer theorem.', 'Formal byte-array/NetBuffer1 casts carry Typed/GCC layout and effective-type qualifications. Native active descriptors and payloads use real malloc storage, with actual NULL branches. These fixtures are finite captured-ABI observations, not portable provenance theorems.', 'Controls require intended first source-bound alarms; false Eva additionally requires its own nonbottom target exit. Earlier alarms, Unknown requirements or missing exports are ineffective. Stronger candidate-domain rejections are not automatically C defects. Native false aborts do not upgrade formal control efficacy.', 'All seven CSV fields and literal continuations/duplicates are retained, as are exact actual argv and unique two/four-field goal identities. From status is finite actual-body evidence and remains separate per stage/function.', 'Five selected native definitions/three source prefixes are linkage inventory, not universal execution coverage. Real ICMP backend is excluded by abort-only direct and reached controls; no successful network/backend behavior is substituted. No production reachability or protocol-validity claim follows from broader byte cases.', 'No substantive contract refinement or implementation repair was made. Original and candidate executable source tokens remain equal. All review/acceptance/certification flags remain false; source versions compared with main only as an audit-time observation.']

limitations.append('All false-post Eva/native witnesses exercise early-return inputs; they do not establish active typed-domain satisfiability or consistency. Installed SQLite changed during controls1: six closed old-runtime inner checks remain qualified, seventh has rejected input freeze and is not retried. Eleven unstarted controls and ten ordinary callers use fresh setup4 with identical contracts/C/H under the new runtime. Final independent/context and native schedules retain their original old-runtime identities, with no transfer across versions.')

limitations.append('Comparison against current main is deferred while the coordinator migrates embedded production contracts. An empty main-difference list does not assert equality. This package remains bound to its unchanged source-10 snapshot and original-body importer bindings; later integration must compare the settled main tree.')
result = {
    'schema': 'continuous-functional-investigation-v1',
    'reviewed': False, 'accepted': False, 'certified': False, 'worker_self_reviewed': True,
    'primary_identities': identities, 'selected_primary_count': 2,
    'fully_closed_primary_count': 0, 'unresolved_primary_identities': identities,
    'source_root': str(root), 'source_snapshot': ref(root.parent / 'SOURCE_SNAPSHOT.json'),
    'interfaces':ref(candidate/'interfaces.json'),'helper_modes':reports['helper_modes'],
    'reports': ref(e / 'reader1/reports.json'), 'source_audit': ref(e / 'audit1/audit.json'),
    'native': native, 'summary': reports['summary'], 'controls': reports['control_summary'],
    'final_primary_modes': reports['final_primary_modes'],'caller_modes':{phase:[{'name':row['name'],'wp':row['wp'],'analysis_status':row['analysis_status']} for row in reports['phases'][phase]] for phase in ['callers1']},
    'model_failures':reports['model_failures'],'control_domain_qualification':'All false-post Eva/native witnesses exercise early-return inputs. They establish those controls are reachable there, not active typed-domain satisfiability or consistency.','interrupted_assessment':reports['interrupted_assessment'],'runtime_transition':reports['runtime_transition'],'runtime_by_phase':reports['runtime_by_phase'],
    'from_statuses_by_function_and_stage':{phase:{stage['name']:{report_name:{fn:dict(Counter(row['status'] for row in report['selected_rows'] if row['function']==fn and row['property kind']=='from clause')) for fn in ['ipv6SkipExtensionHeaders','ipv6ParseOptions','netBufferAt','netBufferGetLength','swapInt16','swapInt32']} for report_name,report in stage['reports'].items()} for stage in stages} for phase,stages in reports['phases'].items()},

    'refinements_used': 0, 'source_versions_vs_main': audit['current_main_source_differences'],'source_main_comparison_status':audit['current_main_comparison_status'],
    'confirmed_implementation_fixes': [], 'scope': scope, 'limitations': limitations,
    'replay': {'fixed_phase_controller':str(rp/'ipv6-extension-parsing-run-continuous-v3/execute.py'),'runtime_continuation_controller':str(rp/'ipv6-extension-parsing-run-continuous-v4/execute.py'),'direct_formal_phase':str(rp/'ipv6-extension-parsing-formal-continuous-v3/phase.py'),'read_only':str(Path(__file__).parent/'execute_post.py')},
    'raw_stage_identity_policy': 'Exact argv/cwd, nonempty successful schedule, unique(goal,behavior) and full4field identity, passed iff Valid, raw7column CSV and continuations/duplicates; solver variance is not acceptance.'
}
(e / 'result.json').write_text(json.dumps(result, indent=2) + '\n')
lines = ['# IPv6 extension skipping and option parsing investigation', '',
    'Local self-reviewed investigation; **reviewed=false, accepted=false, certified=false**. Two selected primaries; zero fully closed general APIs. Supporting helpers are separate.', '',
    '| Primary | Mode | Valid/total | Classification |', '|---|---|---|---|']
for name, modes in reports['final_primary_modes'].items():
    for mode, row in modes.items():
        lines.append(f"| {name} | {mode} | {row['passed']}/{row['total']} | {row['classification']} |")
lines += ['', '## Scope', ''] + ['- ' + x for x in scope]
lines += ['', '## Qualifications', ''] + ['- ' + x for x in limitations]
lines += ['', f"Controls: {reports['control_summary']['effective']} effective, {reports['control_summary']['ineffective']} ineffective; exact first alarm and own target-exit evidence retained.", '',
    'Captured policy31, feature15 and reader tests passed. No implementation repair proposed.', '',
    'Prepared successors: Hop-by-Hop/Destination option-header parsing, then RoutingHeader/CheckFragHeaderChain.']
(e / 'HANDOFF.md').write_text('\n'.join(lines) + '\n')
publication = {
    'reviewed':False,'accepted':False,'certified':False,
    'interfaces':ref(candidate/'interfaces.json'),'contracts':{x.stem:sha(x) for x in candidate.glob('*.acsl.in')},
    'effective_binding':ref(e/'initial-source-review.json'),
    'canonical_action':'Pending coordinator review; lane candidate is not integrated canonical reuse.',
    'consumers':['ipv6SkipExtensionHeaders','ipv6ParseOptions','constructed helper/early/active/control wrappers'],
    'affected_ordinary_consumers':['ipv6ParseHopByHopOptHeader','ipv6ParseDestOptHeader','icmpv6SendErrorMessage','general netBufferAt/GetLength callers excluded from single-chunk scope'],
    'ordinary_consumers_revalidated':False,
    'helper_qualification':'Fresh restricted At/GetLength independently attempted; all open helper/interface/model obligations retained. No transfer to general buffer callers.'
}
(e / 'publication-consumption.json').write_text(json.dumps(publication, indent=2) + '\n')
paths, links = set(), {}
roots = [e] + list(rp.glob('ipv6-extension-parsing-*')) + [candidate,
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
