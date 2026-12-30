"""Bind closed read-only integration inventories into a compact delivery index."""
from pathlib import Path
import argparse, hashlib, json, os, collections

def sha(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as f:
        for b in iter(lambda: f.read(1024 * 1024), b''): h.update(b)
    return h.hexdigest()
def read(p): return json.loads(Path(p).read_text())
def ref(p): return {'path': str(p), 'sha256': sha(p)}
def save(p, v):
    with Path(p).open('x') as f:
        json.dump(v, f, indent=2); f.write('\n'); f.flush(); os.fsync(f.fileno())

def main():
    p = argparse.ArgumentParser(); p.add_argument('--evidence', type=Path, required=True)
    p.add_argument('--main', type=Path, required=True); a = p.parse_args(); e = a.evidence
    assert read(e/'index04-status.json')['returncode'] == read(e/'payload01-status.json')['returncode'] == 0
    index = read(e/'index04/index.json'); pool = read(e/'payload01/result.json')
    assert index['counts']['packages'] == 66 and index['counts']['current_campaign'] == 57 and index['counts']['old_pending'] == 9
    assert not index['observation_changes'] and not pool['changes']
    seal = read(e/'index04/INDEX_SEAL.json')
    assert seal['index']['sha256'] == sha(e/'index04/index.json')
    for name, digest in seal['package_details'].items(): assert sha(e/'index04/packages'/name) == digest
    migration_path = a.main/'proof/frama-c/specs/runners/manifest.json'; migration = read(migration_path)['assets']
    assert sha(migration_path) == pool['migration_manifest_sha256']
    packages = []; roles = collections.Counter(); changed_payloads = {}; supplemental = {}; issues = []
    pool_by_id = {x['package']: x for x in pool['packages']}
    assert set(pool_by_id) == {x['id'] for x in index['packages']}
    for item in index['packages']:
        assert sha(item['result']['path']) == item['result']['sha256']
        assert sha(item['handoff']['path']) == item['handoff']['sha256']
        assert sha(item['details']['path']) == item['details']['sha256']
        detail = read(item['details']['path']); observed = pool_by_id[item['id']]
        assert sha(observed['detail']) == observed['sha256']
        inputs = read(observed['detail']); assert inputs['result_sha256'] == item['result']['sha256']
        groups = collections.Counter(); distinct = []
        for b in inputs['pool_bindings']:
            m = migration[b['legacy_key']]; digest = b['captured_original_sha256']
            if digest == m.get('original_sha256'): role = 'original'
            elif digest == m.get('shim_sha256'): role = 'compatibility_shim'
            elif digest == m.get('payload_sha256'): role = 'canonical_payload'
            else: role = 'distinct_historical_version'
            groups[role] += 1
            if role == 'distinct_historical_version': distinct.append({'legacy_key': b['legacy_key'], 'sha256': digest})
            if not b['canonical_current_matches']:
                changed_payloads[b['canonical']] = {'current_sha256': b['canonical_sha256'], 'historical_manifest_sha256': b['expected_canonical_sha256']}
        roles.update(groups)
        missing_meta = [m for m in detail['manifests'] if not m['exists'] or m.get('matches_expected') is False]
        missing_meta += [s for s in detail['supplemental_artifacts'] if s.get('matches_expected') is False]
        if missing_meta: issues.append({'package': item['id'], 'metadata_mismatches': missing_meta})
        for s in detail['supplemental_artifacts']: supplemental[s['path']] = s['sha256']
        packages.append({'id': item['id'], 'identities': item['identities'], 'result': item['result'], 'handoff': item['handoff'], 'seal_records': item['seal_records'], 'detail': item['details'], 'main_source_roots': item['main_source_roots'], 'private_source_roots': item['private_source_roots'], 'migration_status': item['migration_status'], 'main_sidecars': detail['main_sidecars'], 'source_file_comparisons': len(detail['source_comparison']), 'primary_source_variants': item['source_variants'], 'primary_header_variants': item['header_variants'], 'supplement_count': item['qualified_supplement_count'], 'missing_or_changed_code_assets': item['missing_or_changed_reusable_asset_count'], 'captured_runner_pool': {'detail': ref(observed['detail']), 'manifest_count': observed['capture_manifests'], 'manifest_mismatches': observed['mismatching_capture_manifests'], 'version_roles': dict(groups), 'distinct_historical_versions': distinct, 'scope': 'Broad input pool, not invocation evidence; recognized shims are migration lineage, not changed-original defects.'}})
    # These are supporting records, not additional primary investigations.
    support_paths = [
      Path('/home/moy/framac-proof-evidence/dns-sd-combined-integration-20261230/worker/publication01/SEAL.json'),
      Path('/home/moy/framac-proof-evidence/dns-sd-combined-integration-20261230/worker/publication01/result.json'),
      Path('/home/moy/framac-proof-evidence/dns-sd-combined-integration-20261230/worker/publication01/HANDOFF.md'),
      a.main/'proof/frama-c/specs/migration/IMPORTER_COMPATIBILITY.md',
      a.main/'proof/frama-c/codebase/parallel-model-coverage-qualification.json',
      Path('/home/moy/framac-proof-evidence/worker-igmp/router-advertisement-lifecycle/slaac-start-deinit-20261230/additional-tool-runtime-diagnostic.json'),
      Path('/home/moy/framac_parallel_llm_20261227_054649/worker-sntp/tmp/llmnr-send-query-provenance-supplement/supplement.json')]
    support = [ref(p) for p in support_paths if p.is_file()]
    for path in changed_payloads:
        assert Path(path).name in {'approved_baseline.py', 'verify.py'}, path
    flags = {'reviewed': False, 'accepted': False, 'certified': False}
    output = {'schema_version': 1, 'scope': 'Integration supplement, not duplicate coordinator registration or proof acceptance. All completed lane deliveries and nine historical pending packages are indexed. No proof/native rerun or raw evidence copy into Git.', 'counts': index['counts'], 'index': ref(e/'index04/index.json'), 'index_seal': ref(e/'index04/INDEX_SEAL.json'), 'pool_audit': ref(e/'payload01/result.json'), 'packages': packages, 'supporting_records': support, 'known_current_payload_revisions': changed_payloads, 'coordinator_revision_qualification': 'Coordinator confirmed intentional approved_baseline.py revisions for DHCPv6/DNS-SD/TFTP fixes and verify.py exclusion of top-level fixes/** from production census. Historical migration manifest is preserved; coordinator owns a separate current revision receipt.', 'metadata_issues': issues, 'historical_runtime_qualification': 'Earlier input captures retain their exact recorded source/share/tool scope. This inventory does not retroactively add omitted plugin, transitive runtime, Python/compiler-child or system-header coverage. Supporting runtime diagnostics are linked; later complete captures do not certify earlier captures.', 'portability_qualification': 'No hash-bound package code asset was missing or changed in this inventory. Twelve modern packages have discoverable main specs runners/sidecars. Fifty-four historical packages retain private source/evidence mixtures and authorized lazy migration. Existing common-runner payloads do not migrate private primary contracts, fixtures or scripts; no fresh replay or complete portable-closure claim.', 'source_qualification': 'Exact whole-file source/header hashes are authoritative version observations. Optional body digests in index04 are only a lightweight text-token heuristic, NOT a complete C lexer: adjacent operator token boundaries can collide after whitespace handling. Do not use those equality flags for semantics, applicability or proof transfer. This explicitly qualifies the earlier index wording that described lexical equality as stripping comments only. No final variant is guessed from directory names.', 'history': {'initial_inventory': ref(e/'index01/index.json'), 'failed_reader_selfcheck': ref(e/'index03-selfcheck-failure-diagnostic.json'), 'final_reader_controls': ref(e/'index04-selfcheck.json'), 'qualification': 'Final content checks perform actual rehashes, including a same-size/same-mtime rewrite control. Earlier cached discovery is preserved and superseded.'}, 'tool': ref(__file__), **flags}
    save(e/'DELIVERY.json', output)
    save(e/'SUPPLEMENT_ARTIFACTS.json', supplemental)
    lines = ['# SNTP lane integration index', '', 'This read-only index supplements coordinator registration. It does not accept proofs or replace newer primary records.', '', f"- {len(packages)} packages: 57 current-campaign deliveries and nine old pending handoffs; 78 primary occurrences, 77 unique identities.", '- Twelve modern packages have discoverable main `specs` sources. Fifty-four historical packages remain eligible for lazy migration; their source/evidence mixtures have not been copied into Git.', '- Hash-bound package code assets are present and unchanged. Source/header versions, all available primary variants, manifests, replay/scope documents and sibling provenance supplements remain linked.', '- Shared runner migration is reported as captured-pool availability. Recognized compatibility shims are separated from distinct historical versions; pool membership does not establish actual execution.', '- The coordinator confirmed intentional current revisions of `approved_baseline.py` and `verify.py`; the historical migration manifest is unchanged.', '- Exact source/header file hashes are authoritative. Optional body digests are heuristic only: the lightweight lexer can conflate adjacent operator boundaries, and its equality flags must not establish source applicability or proof transfer.', '- Earlier model/runtime/header capture limitations remain attached. No current-source proof, general helper closure, portable theorem or accepted contract is inferred.', '', 'The NTP pair is sealed separately: retained first formal attempt and native 4 × 365 cases plus 20 controls; captured 31 + 15 tests passed. Revision 2 ran no substantive proof stages because its configuration path was wrong. Its failed publication reader and corrected exact source-path comparison remain preserved.', '', 'Machine entrypoint: `DELIVERY.json`. Detailed metadata: `index04/index.json` and per-package files. Shared-runner pool: `payload01/result.json`. Dedicated support includes the five-formatter combined native integration, Importer compatibility, runtime provenance diagnostics and the old LLMNR preparation-header supplement.', '', 'No successors were activated. No proof/native rerun, central registry update, source repair or raw evidence migration was performed by this indexing task.', '']
    (e/'README.md').write_text('\n'.join(lines))
    save(e/'DELIVERY_SEAL.json', {'delivery': ref(e/'DELIVERY.json'), 'readme': ref(e/'README.md'), 'supplements': ref(e/'SUPPLEMENT_ARTIFACTS.json'), 'flags': flags})
    print(json.dumps({'counts': index['counts'], 'metadata_issues': len(issues), 'supplement_files': len(supplemental), 'changed_payloads': len(changed_payloads), 'delivery_sha256': sha(e/'DELIVERY.json'), 'seal_sha256': sha(e/'DELIVERY_SEAL.json')}))

if __name__ == '__main__': main()
