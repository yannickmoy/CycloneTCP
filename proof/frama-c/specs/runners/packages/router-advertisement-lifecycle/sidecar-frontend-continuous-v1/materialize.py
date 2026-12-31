"""Checked disposable annotated frontend for legacy baseline/candidate tooling.

Only fresh external copies are modified. Schema2 source and sidecars remain
immutable, and every reconstruction uses the pinned importer's exact guard.
This operation produces no analyzer result or proof claim.
"""
from pathlib import Path
import argparse
import hashlib
import importlib.util
import json
import os
import shutil
import sys

p = argparse.ArgumentParser()
p.add_argument('--root', type=Path, required=True)
p.add_argument('--out', type=Path, required=True)
p.add_argument('--catalog-output', type=Path, required=True)
p.add_argument('--audit', type=Path, required=True)
a = p.parse_args()
root, out = a.root.resolve(), a.out.resolve()
here = Path(__file__).resolve().parent
adapter = here.parent / 'original-body-adapter-continuous-v4'
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()

def write(path, value):
    with path.open('x') as stream:
        json.dump(value, stream, indent=2)
        stream.write('\n')
        stream.flush()
        os.fsync(stream.fileno())

for path in [out, a.catalog_output, a.audit]:
    assert not path.exists() and 'specs' not in path.resolve().parts, path
pins = json.loads((adapter / 'upstream-lineage.json').read_text())['files']
for name, row in pins.items():
    assert sha(adapter / 'upstream' / name) == row['sha256'], name
sys.path.insert(0, str(adapter / 'upstream'))
spec = importlib.util.spec_from_file_location('frontend_importer', adapter / 'upstream/import_contracts.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
module.ROOT = root
catalog = root / 'proof/frama-c/specs/contracts/catalog.json'
data = json.loads(catalog.read_text())
assert data['schema_version'] == 2
module.check_catalog(argparse.Namespace(catalog=catalog))
original_manifest = root.parent / 'SOURCE_SNAPSHOT.json'
original = json.loads(original_manifest.read_text())
for rel, row in original['files'].items():
    assert sha(root.parent / rel) == row['sha256'], rel
a.audit.mkdir(parents=True)
write(a.audit / 'before.json', {'catalog': str(catalog), 'catalog_sha256': sha(catalog),
      'source_snapshot': str(original_manifest), 'source_snapshot_sha256': sha(original_manifest),
      'copied_files': len(original['files']), 'upstream_pins': pins})
shutil.copytree(root.parent, out, symlinks=True)
reconstructed = {}
for entry in data['entries']:
    rel = Path(entry['repository']) / entry['source']
    src, dst = root.parent / rel, out / rel
    before = src.read_bytes()
    assert dst.read_bytes() == before
    text = module.annotated_source(entry, module.read(src), module.read(catalog.parent / entry['template']))
    assert module.c_tokens(module.read(src)) == module.c_tokens(text)
    dst.write_bytes(module.encoded(text))
    assert sha(dst) == entry.get('annotated_source_sha256', entry['source_sha256'])
    reconstructed[str(rel)] = {'production_sha256': sha(src), 'frontend_sha256': sha(dst),
        'storage': entry.get('storage', 'inline'), 'sidecar': entry['template'],
        'sidecar_sha256': entry['template_sha256'], 'tokens_equal': True}
module.ROOT = out / 'CycloneTCP'
module.export_catalog(argparse.Namespace(destination=a.catalog_output))
module.check_catalog(argparse.Namespace(catalog=a.catalog_output / 'catalog.json'))
exported = json.loads((a.catalog_output / 'catalog.json').read_text())
assert len(exported['entries']) == len(data['entries'])
new_entries = {(x['repository'], x['source']): x for x in exported['entries']}
for entry in data['entries']:
    new = new_entries[(entry['repository'], entry['source'])]
    assert new['template_sha256'] == entry['template_sha256']
    assert new['contracts'] == entry['contracts']
files = {}
for rel, row in original['files'].items():
    assert sha(root.parent / rel) == row['sha256'], rel
    expected = reconstructed.get(rel, {}).get('frontend_sha256', row['sha256'])
    assert sha(out / rel) == expected, rel
    files[rel] = {'source': str(root.parent / rel), 'production_sha256': row['sha256'],
                  'sha256': expected, 'sidecar_reconstructed': rel in reconstructed}
# The copied raw snapshot receipt remains archived under its own new name.
(out / 'SOURCE_SNAPSHOT.json').rename(out / 'RAW_SOURCE_SNAPSHOT.json')
write(out / 'SOURCE_SNAPSHOT.json', {'files': files, 'count': len(files),
      'raw_snapshot': str(original_manifest), 'raw_snapshot_sha256': sha(original_manifest),
      'canonical_catalog': str(catalog), 'canonical_catalog_sha256': sha(catalog),
      'compatibility_catalog': str(a.catalog_output / 'catalog.json'),
      'compatibility_catalog_sha256': sha(a.catalog_output / 'catalog.json'),
      'qualification': 'Disposable checked annotated frontend for legacy tooling. Production sources untouched; exact sidecars and executable tokens preserved. No proof acceptance.',
      'reviewed': False, 'accepted': False, 'certified': False})
write(a.audit / 'result.json', {'sources': reconstructed, 'sources_count': len(reconstructed),
      'all_other_snapshot_files_unchanged': True, 'raw_source_after_unchanged': True,
      'frontend_snapshot_sha256': sha(out / 'SOURCE_SNAPSHOT.json'),
      'compatibility_catalog_sha256': sha(a.catalog_output / 'catalog.json'),
      'reviewed': False, 'accepted': False, 'certified': False})
os.sync()
print('CHECKED_FRONTEND', len(reconstructed), sha(a.audit / 'result.json'))
