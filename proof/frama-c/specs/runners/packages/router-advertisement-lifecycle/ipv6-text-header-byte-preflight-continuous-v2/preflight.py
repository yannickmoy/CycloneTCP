"""Source/contract/helper reuse audit for a separate fixed-byte header variant."""
from pathlib import Path
import argparse
import hashlib
import importlib.util
import json
import os

p = argparse.ArgumentParser()
p.add_argument('--evidence', type=Path, required=True)
p.add_argument('--out', type=Path, required=True)
a = p.parse_args()
e = a.evidence.resolve()
rp = Path(__file__).resolve().parent.parent
a.out.mkdir()
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
old = json.loads((e / 'setup2/effective-bindings.json').read_text())
new = json.loads((e / 'byte-setup1/effective-bindings.json').read_text())
assert set(old) == set(new)
assert {k for k in old if old[k]['contract'] != new[k]['contract']} == {'ipv6DumpHeader'}
assert 'header_storage' in new['ipv6DumpHeader']['contract'] and 'initialized_header' in new['ipv6DumpHeader']['contract']
assert new['ipv6DumpHeader']['contract'].count('(unsigned char const *)ipHeader') == 2
assert new['ipv6DumpHeader']['contract'].count('(0 .. sizeof(struct _Ipv6Header) - 1)') == 2
assert json.loads((e / 'byte-setup1/parse/analysis.status.json').read_text()) == {'returncode': 0}

def load(name, file):
    spec = importlib.util.spec_from_file_location(name, file)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

adapter = load('adapter', rp / 'original-body-adapter-continuous-v3/lane_importer.py')
upstream = adapter.upstream()
guard = load('guard', rp / 'ipv6-text-header-native-continuous-v1/source_guard.py')
old_prepared = e / 'generation1/prepared'
new_prepared = e / 'byte-generation1/prepared'
old_record = json.loads((old_prepared / 'preparation.json').read_text())
new_record = json.loads((new_prepared / 'preparation.json').read_text())
assert old_record['copied_sources'] == new_record['copied_sources']
source_checks = []
for rel, record in old_record['copied_sources'].items():
    before = old_prepared / 'project' / rel
    after = new_prepared / 'project' / rel
    assert sha(record['source']) == record['sha256']
    if rel == 'CycloneTCP/ipv6/ipv6.c':
        guard.checked_tokens(Path(record['source']).read_text(), after.read_text(), rel, upstream.c_tokens)
        text = before.read_text()
        substitutions = [
            (r'   requires header_storage: \valid_read(ipHeader);', r'   requires header_storage: \valid_read((const uint8_t *)ipHeader + (0..sizeof(Ipv6Header)-1));'),
            (r'   requires initialized_header: \initialized(ipHeader);', r'   requires initialized_header: \initialized((const uint8_t *)ipHeader + (0..sizeof(Ipv6Header)-1));'),
            ('   // Explicit stronger whole packed header domain; real logger/formatter effects.', '   // Fixed-size byte domain excludes flexible payload; Typed field-init cuts remain.')]
        for left, right in substitutions:
            assert text.count(left) == 1, left
            text = text.replace(left, right)
        assert text.encode() == after.read_bytes(), rel
    else:
        assert before.read_bytes() == after.read_bytes(), rel
    source_checks.append({'path': rel, 'before': sha(before), 'after': sha(after), 'original': record['sha256']})
helpers = []
for name in ['osSuspendAllTasks', 'osResumeAllTasks', 'swapInt16', 'swapInt32']:
    assert old[name] == new[name], name
    stage = e / 'final1' / ('independent-' + name)
    assert json.loads((stage / 'analysis.status.json').read_text()) == {'returncode': 0}
    goals = json.loads((stage / 'report.json').read_text())
    assert goals and all(g['function'] == name and isinstance(g['passed'], bool) and g['passed'] == (g['verdict'] == 'valid') and g['passed'] for g in goals)
    assert len({(g['goal'], g.get('behavior', '')) for g in goals}) == len(goals)
    helpers.append({'function': name, 'initial_final_report': str(stage / 'report.json'),
        'report_sha256': sha(stage / 'report.json'), 'actual_argv_sha256': sha(stage / 'analysis.argv.json'),
        'effective_contract_equal': True, 'goals': len(goals),
        'qualification': 'Exact unchanged actual source/profile/C-definition contract; source-bound final support evidence only, not canonical acceptance or a new helper run.'})
plans = json.loads((e / 'byte-plans1/schedule.json').read_text())
assert sum(len(rows) for rows in plans['phases'].values()) == 9
for row in json.loads((e / 'byte-plans1/analysis-lineage.json').read_text()):
    assert sha(row['old']) == sha(row['new']) == row['sha256']
for name in ['assess1', 'native1', 'final1', 'controls1', 'callers1', 'byte-generation1', 'byte-setup1', 'byte-plans1']:
    assert json.loads((e / (name + '-full/freeze.json')).read_text())['unchanged'], name
    assert json.loads((e / (name + '-full/status.json')).read_text())['exit'] == 0, name
result = {'reviewed': False, 'accepted': False, 'certified': False,
    'source_checks': source_checks, 'helper_identity_reuse': helpers,
    'initial_binding_sha256': sha(e / 'setup2/effective-bindings.json'),
    'byte_binding_sha256': sha(e / 'byte-setup1/effective-bindings.json'),
    'change_map_sha256': sha(e / 'byte-generation1/contract-change-map.json'),
    'schedule_sha256': sha(e / 'byte-plans1/schedule.json'),
    'qualification': 'Two memory requirements and explanatory comment only. No C/header/helper/loop/entry/model/limit change. Byte validity/initialization is a distinct model/domain, not an assumed typed-field initialization equivalence.'}
(a.out / 'result.json').write_text(json.dumps(result, indent=2) + '\n')
os.sync()
print('Fixed-byte source/helper/schedule preflight passed', flush=True)
