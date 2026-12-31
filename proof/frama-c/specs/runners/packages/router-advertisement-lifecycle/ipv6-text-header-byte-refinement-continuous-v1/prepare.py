"""One fixed-byte header contract variant; no body/model/init bridge change."""
from pathlib import Path
import argparse
import difflib
import hashlib
import json
import os
import subprocess

p = argparse.ArgumentParser()
p.add_argument('--root', type=Path, required=True)
p.add_argument('--evidence', type=Path, required=True)
p.add_argument('--contracts', type=Path, required=True)
p.add_argument('--out', type=Path, required=True)
a = p.parse_args()
root, e = a.root.resolve(), a.evidence.resolve()
rp = Path(__file__).resolve().parent.parent
old = rp.parents[2] / 'contracts/packages/router-advertisement-lifecycle/ipv6-text-header-continuous-v1'
for phase in ['assess1', 'native1', 'final1', 'controls1', 'callers1']:
    assert json.loads((e / (phase + '-full/freeze.json')).read_text())['unchanged'], phase
    assert json.loads((e / (phase + '-full/status.json')).read_text())['exit'] == 0, phase
profile = json.loads((e / 'generation1/profile.json').read_text())
assert profile['sizeof_ipv6_header'] == 40 and profile['IPV6_TRACE_LEVEL'] == 5
assert profile['sizeof_ipv6_addr'] == 16 and profile['IPV6_SUPPORT'] == 1
for path, digest in json.loads((e / 'initial-review-map.json').read_text())['pins'].items():
    assert hashlib.sha256(Path(path).read_bytes()).hexdigest() == digest, path
assert not a.contracts.exists() and not a.out.exists()
a.contracts.mkdir()
a.out.mkdir()
replacements = [
    (r'   requires header_storage: \valid_read(ipHeader);',
     r'   requires header_storage: \valid_read((const uint8_t *)ipHeader + (0..sizeof(Ipv6Header)-1));'),
    (r'   requires initialized_header: \initialized(ipHeader);',
     r'   requires initialized_header: \initialized((const uint8_t *)ipHeader + (0..sizeof(Ipv6Header)-1));'),
    ('   // Explicit stronger whole packed header domain; real logger/formatter effects.',
     '   // Fixed-size byte domain excludes flexible payload; Typed field-init cuts remain.')
]
changes = []
for source in sorted(old.iterdir()):
    if not source.is_file():
        continue
    before = source.read_bytes()
    after = before
    if source.name == 'ipv6DumpHeader.acsl.in':
        text = before.decode()
        for left, right in replacements:
            assert text.count(left) == 1, left
            text = text.replace(left, right)
        after = text.encode()
    elif source.name == 'interfaces.json':
        data = json.loads(before)
        matches = [row for row in data['annotation_edits'] if row['before'].endswith('void ipv6DumpHeader(const Ipv6Header *ipHeader)')]
        assert len(matches) == 1
        for left, right in replacements:
            assert matches[0]['after'].count(left) == 1, left
            matches[0]['after'] = matches[0]['after'].replace(left, right)
        after = (json.dumps(data, indent=2) + '\n').encode()
    destination = a.contracts / source.name
    destination.write_bytes(after)
    if before != after:
        delta = ''.join(difflib.unified_diff(before.decode().splitlines(True), after.decode().splitlines(True), fromfile=str(source), tofile=str(destination)))
        (a.out / (source.name + '.diff')).write_text(delta)
    changes.append({'file': source.name, 'before_sha256': hashlib.sha256(before).hexdigest(),
                    'after_sha256': hashlib.sha256(after).hexdigest(), 'unchanged': before == after})
assert {row['file'] for row in changes if not row['unchanged']} == {'interfaces.json', 'ipv6DumpHeader.acsl.in'}
mapping = {
    'reviewed': False, 'accepted': False, 'certified': False,
    'changes': changes, 'clause_mapping': [{'old': x, 'new': y} for x, y in replacements],
    'profile': profile,
    'trigger': 'Initial header independent/context exit4: Duplicate definition Definitions.Symbol:IsInit_S38__Ipv6Header; undefined uint8[] sizes. Original reports preserved.',
    'theorem_change': 'Fixed sizeof(Ipv6Header) byte validity/initialization replaces whole flexible-array struct requirements. No equivalence in the Typed initialization model is claimed. Physical fixed-header extent remains40; flexible payload is unused by this body.',
    'no_bridge': 'No typed-field initialization, object/provenance, alignment, callee frame, formatted-string or output preservation fact is assumed from byte initialization. Such implications remain generated obligations/model limitations.',
    'unchanged': ['actual C/H executable bodies', 'three formatter loop annotations', 'formatter/noRTOS/endian contracts', 'entry/native fixtures', 'profile/models/limits'],
    'scope_json_qualification': 'Copied scope.json is the historical initial-scope record; this mapping supersedes only its header-domain description for the new variant.',
    'native_qualification': 'No new native execution claimed. Initial candidate native results remain separately scoped; source/CPP identity is not proof of byte-to-typed initialization.',
    'schedule': 'Fresh header assessment context/independent, final context/independent, two missing-requirement Eva controls, falseHeader Eva/WP and modular dumpIpv6Header caller. Supporting helpers require exact identity comparison with initial final independent records; no generic inheritance.'
}
(a.contracts / 'byte-header-scope.json').write_text(json.dumps(mapping, indent=2) + '\n')
(a.out / 'contract-change-map.json').write_text(json.dumps(mapping, indent=2) + '\n')
cmd = ['python3', '-B', str(rp / 'original-body-adapter-continuous-v3/lane_importer.py'),
       'prepare', '--root', str(root), '--canonical-catalog', str(root / 'proof/frama-c/specs/contracts/catalog.json'),
       '--interfaces', str(a.contracts / 'interfaces.json'), '--out', str(a.out / 'prepared')]
(a.out / 'materialize-argv.json').write_text(json.dumps({'argv': cmd, 'cwd': str(root)}, indent=2) + '\n')
with (a.out / 'materialize.log').open('xb') as log:
    code = subprocess.run(cmd, cwd=root, stdout=log, stderr=subprocess.STDOUT).returncode
(a.out / 'status.json').write_text(json.dumps({'exit': code}) + '\n')
os.sync()
assert code == 0, code
print('Fixed-byte candidate generated; no analysis executed', flush=True)
