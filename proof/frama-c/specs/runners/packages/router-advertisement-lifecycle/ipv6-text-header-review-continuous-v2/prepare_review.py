"""Read-only initial source/binding review; exact bytes precede strict token checks."""
from pathlib import Path
import argparse, hashlib, importlib.util, json, os

p = argparse.ArgumentParser()
p.add_argument('--evidence', type=Path, required=True)
a = p.parse_args()
e = a.evidence.resolve()
rp = Path(__file__).resolve().parent.parent
cp = rp.parents[2] / 'contracts/packages/router-advertisement-lifecycle/ipv6-text-header-continuous-v1'
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()

def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

adapter = load('adapter', rp / 'original-body-adapter-continuous-v3/lane_importer.py')
upstream = adapter.upstream()
guard = load('guard', rp / 'ipv6-text-header-native-continuous-v1/source_guard.py')
prepared = e / 'generation1/prepared'
record = json.loads((prepared / 'preparation.json').read_text())
checks = []
for rel, row in record['copied_sources'].items():
    source = Path(row['source'])
    candidate = prepared / 'project' / rel
    assert sha(source) == row['sha256'], source
    if source.read_bytes() == candidate.read_bytes():
        check = {'exact_bytes_equal': True}
    elif rel == 'CycloneTCP/ipv6/ipv6.c':
        check = guard.checked_tokens(source.read_text(), candidate.read_text(), rel, upstream.c_tokens)
    else:
        assert upstream.c_tokens(source.read_text()) == upstream.c_tokens(candidate.read_text()), rel
        check = {'strict_utf8_tokens_equal': True}
    checks.append({'source': rel, 'original_sha256': sha(source), 'candidate_sha256': sha(candidate), 'check': check})

review = {
    'checks': checks,
    'preflight_sha256': sha(e / 'preflight1/result.json'),
    'setup_bindings_sha256': sha(e / 'setup2/effective-bindings.json'),
    'profile': json.loads((e / 'generation1/profile.json').read_text()),
    'public_header_qualification': 'Target public prototype remains unannotated; effective C-definition contract checked. NoRTOS original header unannotated; actual private C-definition candidates and original endian declarations/bodies independently scheduled.',
    'reader_correction': 'Unchanged legacy non-UTF-8 sources use exact byte equality. Changed files still require strict decoding and token checks. Inherited byte-first reader avoids decoding unchanged legacy comments; no predecessor failure is attributed to this package.',
    'reviewed': False, 'accepted': False, 'certified': False,
}
with (e / 'initial-source-review.json').open('x') as out:
    json.dump(review, out, indent=2)
    out.write('\n')
    out.flush()
    os.fsync(out.fileno())

pins = dict(json.loads((e / 'preparation-plan.json').read_text())['pins'])
for directory in list(rp.glob('ipv6-text-header-*')) + [cp]:
    if 'report-' in directory.name:
        continue
    for file in directory.rglob('*'):
        if file.is_file() and '__pycache__' not in file.parts:
            pins[str(file)] = sha(file)
for name in ['activation-dedup.json', 'baseline1-profile-qualification.json', 'preparation-plan.json',
             'setup2-correction-plan.json', 'initial-source-review.json', 'generation1/profile.json',
             'generation1/prepared/preparation.json', 'setup2/effective-bindings.json',
             'preflight1/result.json', 'plans1/schedule.json']:
    pins[str(e / name)] = sha(e / name)
for file in (e / 'plans1').glob('*.json'):
    pins[str(file)] = sha(file)
for name in ['generation1', 'setup2', 'plans1', 'calibration1', 'preflight1', 'baseline-qualification1']:
    assert json.loads((e / (name + '-full/freeze.json')).read_text())['unchanged'], name
    assert json.loads((e / (name + '-full/status.json')).read_text())['exit'] == 0, name
bindings = json.loads((e / 'preflight1/result.json').read_text())
assert len(bindings['bindings']) == 6 and len(bindings['schedule']) == 35
manifest = {
    'reviewed': False, 'accepted': False, 'certified': False,
    'worker_preflight_reviewed': True,
    'pins': pins,
    'bindings_sha256': sha(e / 'preflight1/result.json'),
    'actual_profile': review['profile'],
    'phase_counts': {'assessment': 11, 'final': 11, 'controls': 9, 'callers': 3, 'native': 48},
    'primaries': ['ipv6/ipv6.c:ipv6AddrToString:1','ipv6/ipv6.c:ipv6DumpHeader:1'],
    'new_primary_domain': 'Formatter initialized eight words and nullable actual static output or writable40-byte region; no separation/output initialization/frame promise. Header explicitly stronger initialized whole packed40-byte domain. Actual formatter/logger effects unbounded.',
    'helper_boundary': 'Fresh actual noRTOS/endian16 bodies. Whole-unit swapInt32 override is explicitly exposed and independently checked as unused structural support, with no target-context claim. No successful stdio/provider or returned-initialization bridge.',
    'ordinary_caller': 'Actual ipv6DumpHeader consumes formatter contract and retains unresolved formatter/logger cuts; constructed callers are finite contexts, no packet-processing proof.',
    'provenance': 'Baseline source/profile and any private Git-index changes qualified exactly. Source snapshot excludes only live lane-state metadata separately pinned by dedup. Reader correction does not change sources or proof inputs.',
}
with (e / 'initial-review-map.json').open('x') as out:
    json.dump(manifest, out, indent=2)
    out.write('\n')
    out.flush()
    os.fsync(out.fileno())
os.sync()
print('SOURCE_PAIRS', len(checks), 'PINS', len(pins), 'MAP', sha(e / 'initial-review-map.json'))
