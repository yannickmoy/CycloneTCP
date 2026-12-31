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
candidate = rp.parents[2] / 'contracts/packages/router-advertisement-lifecycle/ipv6-header-format-continuous-v1'
for name in ['tests1', 'reader1', 'nativecheck1', 'audit3']:
    assert json.loads((e / (name + '-full/freeze.json')).read_text())['unchanged']
    assert json.loads((e / (name + '-wrapper-status.json')).read_text()) == {'exit': 0}
    if name != 'tests1':
        assert json.loads((e / (name + '-raw/freeze.json')).read_text())['unchanged']
assert not (e / 'completion-manifest.json').exists()
reports = json.loads((e / 'reader1/reports.json').read_text())
audit = json.loads((e / 'audit3/audit.json').read_text())
native = json.loads((e / 'nativecheck1/native.json').read_text())
identities = ['ipv6/ipv6.c:ipv6FormatHopByHopOptHeader:1','ipv6/ipv6.c:ipv6FormatFragmentHeader:1']

def ref(path):
    return {'path': str(path), 'sha256': sha(path)}

scope = [
    'Actual IPv6 enabled DEBUG5/Linux64 little-endian profile. Measured hop2+router-alert4+option2 and fragment8; size_t8, ChunkDesc16, NetBuffer base8. Other feature/ABI profiles are separate.',
    'Both primary candidates cover offset<8 with readable initialized offset only: readonly offset and NULL unused buffer/nextHeader are permitted. They attempt ERROR_INVALID_PARAMETER, no writes and precise result From. Scalars fragId/fragOffset unrestricted on that branch.',
    'Active domain is explicitly first-chunk-only: writable offset and nextHeader, initialized reached offset/nextHeader/count/first address+length, positive count, old offset<=first length and whole first payload writable. Payload bytes, maxChunkCount, size and unreached suffix metadata need not initialize. Guarded separation among outputs, payload and reached descriptor fields excludes legitimate active aliases.',
    'Active posts attempt offset-=8, exact next-header/network-order fields and eight output bytes, bounded output frame, termination/noexit. Actual offset update precedes At and byte writes; returned-local initialization/pointer and packed-storage obligations stay visible.',
    'Fresh netBufferAt helper contract replaces its broader C/H requirements with a nonempty first-chunk scope and exact first.address+offset result. Actual original loop and returned_chunk_range assertion remain. Endian16/32 original bodies/interfaces are independently selected. Every open helper/model obligation remains a caller cut; no successful pointer provider or initialization bridge.',
    'Separate modular early/active wrappers and actual-body later-chunk challenge. Direct ordinary caller ipv6SendPacket is attempted with its real source and current imported dependencies; no general send/network/callback closure.',
    'Native each view:180 primary calls (168 restricted early/first/partial,12 broader),69 direct At calls,3 false aborts. Actual malloc fixture storage, real original At/endian bodies and UBSan; no replaced buffer provider. Unwritten payload/reached metadata and readonly early fixtures remain distinct from all-initialized runs.'
]
limitations = [
    'Independent and Eva-context modes are separate source-bound attempts. Scope excludes legitimate later-chunk and active alias calls, even if a restricted schedule closes. No full API certificate, Bytes acceptance or assumed result initialization.',
    'Original At void-pointer arithmetic, original returned_chunk_range assertion, Typed packed/FAM/initialization and unsupported-check warnings are retained. Actual Eva/From and modular posts may have different residues; finite helper/native success never closes formal cuts.',
    'All seven CSV fields, continuations/duplicates, exact actual argv and full four-field goal keys retained. Missing/empty exports remain nonpositive. From dependencies are finite actual-body evidence, not universal caller closure.',
    'Control efficacy is source/first-alarm-bound, and false Eva posts additionally require their own nonbottom target exit. Earlier alarms, Unknown requirements and missing reports are ineffective. The empty-At negative rejects a legitimate input to the original general helper under its deliberately narrower candidate; not an actual C defect.',
    'Formal false/negative fixtures cast NetBuffer1 to NetBuffer; retain captured Typed/GCC layout/provenance qualification. Positive formal entries use real malloc FAM storage with the actual NULL branch. Native positive fixtures use malloc FAM descriptors; no unconditional successful allocation assumption.',
    'Native broader twelve comprise six later-chunk, four offset/payload alias and two logical-short physically-ample cases. These are separate finite observations; the logical-short inputs do not establish production logical-offset invariants or network reachability. Five selected actual definitions/three prefixes are linkage inventory, not universal execution coverage.',
    'Baseline15s timeouts diagnostic; outer baseline changed exactly two private Git indexes, qualified by closed source/profile audit. No source/model/config change was ignored. All later captures must close unchanged.',
    'Calibration1 failed before analysis because newly produced plan was not in before-manifest; calibration2 failed before analysis on equals-form JSON input. Preserved failures, metadata-only split-input correction and successful calibration3; actual executed Frama argv contains one equals-form output-filter flag. No completed proof/native stage was retried.',
    'Original preparation scope/schedule metadata said ordinary SendDatagram; source review corrected actual scheduled selector to direct ipv6SendPacket before substantive work. Original indirect-caller wording remains historical, not the executed selection. Two RTE/WP selectors and schedule filename/name changed; all target/helper/profile/fixture bytes remained fixed.',
    'Candidate C/H contracts and effective merged definitions are checked; original source bodies remain intact through original-body importer materialization. Canonical support interfaces not independently selected are assumptions, not inherited certificates. Candidate publication is pending coordinator review; no shared canonical update.',
    'Actual From checks retain Unknown indirect dependencies, including the primary early-return behaviors. False-post Eva controls with an earlier From or pointer/range alarm are ineffective; named modular WP false goals and native abort reachability remain separate. Per-function/per-stage From status tables are recorded without summing contexts.',
    'Two read-only source audits failed: audit1 decoded an unchanged legacy driver comment as UTF-8; audit2 used a nonexistent calibration1-full receipt instead of the original combined checks1 capture. Both closed unchanged failures are retained. Audit3 accepts exact byte identity first, token-compares every changed source, and binds the actual three checks1 stages and pre-analysis failure log. No proof, native, policy/feature or report-reader run was repeated.',
    'Formal active entries use byte-array storage viewed through production packed structures; they are Typed/ABI harness observations, not a portable effective-type theorem. Native active fixtures instead use actual malloc payload and flexible-array descriptor storage. No initialization or alias bridge is inferred between these contexts.',
    'No implementation repair is proposed from these restricted/native logical-storage cases. All review/acceptance/certification flags remain false.'
]
result = {
    'schema': 'continuous-functional-investigation-v1',
    'reviewed': False, 'accepted': False, 'certified': False, 'worker_self_reviewed': True,
    'primary_identities': identities, 'selected_primary_count': 2,
    'fully_closed_primary_count': 0, 'unresolved_primary_identities': identities,
    'source_root': str(root), 'source_snapshot': ref(root.parent / 'SOURCE_SNAPSHOT.json'),
    'interfaces':ref(candidate/'interfaces.json'),'helper_modes':reports['helper_modes'],
    'reports': ref(e / 'reader1/reports.json'), 'source_audit': ref(e / 'audit3/audit.json'),
    'native': native, 'summary': reports['summary'], 'controls': reports['control_summary'],
    'final_primary_modes': reports['final_primary_modes'],'caller_modes':{phase:[{'name':row['name'],'wp':row['wp'],'analysis_status':row['analysis_status']} for row in reports['phases'][phase]] for phase in ['callers1']},
    'model_failures':reports['model_failures'],
    'from_statuses_by_function_and_stage':{phase:{stage['name']:{report_name:{fn:dict(Counter(row['status'] for row in report['selected_rows'] if row['function']==fn and row['property kind']=='from clause')) for fn in ['ipv6FormatHopByHopOptHeader','ipv6FormatFragmentHeader','netBufferAt','swapInt16','swapInt32']} for report_name,report in stage['reports'].items()} for stage in stages} for phase,stages in reports['phases'].items()},

    'refinements_used': 0, 'source_versions_vs_main': audit['current_main_source_differences'],
    'confirmed_implementation_fixes': [], 'scope': scope, 'limitations': limitations,
    'replay': {'fixed_phase_controller':str(rp/'ipv6-header-format-run-continuous-v3/execute.py'),'read_only':str(Path(__file__).parent/'execute_post.py')},
    'raw_stage_identity_policy': 'Exact argv/cwd, nonempty successful schedule, unique(goal,behavior) and full4field identity, passed iff Valid, raw7column CSV and continuations/duplicates; solver variance is not acceptance.'
}
(e / 'result.json').write_text(json.dumps(result, indent=2) + '\n')
lines = ['# IPv6 Hop-by-Hop and Fragment header formatting investigation', '',
    'Local self-reviewed investigation; **reviewed=false, accepted=false, certified=false**. Two selected primaries; zero fully closed general APIs. Supporting helpers are separate.', '',
    '| Primary | Mode | Valid/total | Classification |', '|---|---|---|---|']
for name, modes in reports['final_primary_modes'].items():
    for mode, row in modes.items():
        lines.append(f"| {name} | {mode} | {row['passed']}/{row['total']} | {row['classification']} |")
lines += ['', '## Scope', ''] + ['- ' + x for x in scope]
lines += ['', '## Qualifications', ''] + ['- ' + x for x in limitations]
lines += ['', f"Controls: {reports['control_summary']['effective']} effective, {reports['control_summary']['ineffective']} ineffective; exact first alarm and own target-exit evidence retained.", '',
    'Captured policy31, feature15 and reader tests passed. No implementation repair proposed.', '',
    'Prepared successors: extension-header skipping/option parsing, then Hop-by-Hop/Destination option-header parsing.']
(e / 'HANDOFF.md').write_text('\n'.join(lines) + '\n')
publication = {
    'reviewed':False,'accepted':False,'certified':False,
    'interfaces':ref(candidate/'interfaces.json'),'contracts':{x.stem:sha(x) for x in candidate.glob('*.acsl.in')},
    'effective_binding':ref(e/'initial-source-review.json'),
    'canonical_action':'Pending coordinator review; lane candidate is not integrated canonical reuse.',
    'consumers':['ipv6FormatHopByHopOptHeader','ipv6FormatFragmentHeader','constructed helper/early/active/control wrappers'],
    'affected_ordinary_consumers':['ipv6SendPacket','other netBufferAt callers excluded from restricted helper domain'],
    'ordinary_consumers_revalidated':False,
    'helper_qualification':'Fresh restricted At independently attempted; all open helper/interface/model obligations retained. No transfer to general At callers.'
}
(e / 'publication-consumption.json').write_text(json.dumps(publication, indent=2) + '\n')
paths, links = set(), {}
roots = [e] + list(rp.glob('ipv6-header-format-*')) + [candidate,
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
