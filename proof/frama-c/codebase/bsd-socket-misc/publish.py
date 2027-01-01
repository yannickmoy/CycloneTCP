#!/usr/bin/env python3
"""Publish specs_source.py into the canonical sidecars and rebind the catalog.

Production C/H is never written: executable tokens, clean-source hashes and the
blank-line anchors stay as they are. Use --root to rehearse on a copy and
--annotated DIR to also emit the reconstructed annotated frontends.
"""
import argparse, json, sys
from pathlib import Path
import specs_source as S

ap = argparse.ArgumentParser(description=__doc__)
ap.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[4])
ap.add_argument('--annotated', type=Path)
a = ap.parse_args()
root = a.root.resolve()
sys.path.insert(0, str(root / 'proof/frama-c/specs/tools'))
import import_contracts as M

catalog = root / 'proof/frama-c/specs/contracts/catalog.json'
data = json.loads(catalog.read_text())
for entry in data['entries']:
    if entry['repository'] != 'CycloneTCP' or entry['source'] not in S.CONTRACTS:
        continue
    name = entry['source']
    clean = M.read(root / name)
    assert M.sha(M.encoded(clean)) == entry['source_sha256'], 'stale source ' + name
    path = catalog.parent / entry['template']
    old = M.read(path)
    M.annotated_source(entry, clean, old)          # old binding must be intact
    bodies = M.template_bodies(old, entry['contracts'])
    for i, c in enumerate(entry['contracts']):
        bodies[i] = S.CONTRACTS[name].get(c['function'], bodies[i])
    text = M.template([dict(function=c['function'], body=b) for c, b in zip(entry['contracts'], bodies)])
    restored = clean
    shift = lambda pos: pos
    layer = entry.get('annotation_layer')
    if layer:
        parts = []; deltas = []
        for i, s in enumerate(layer['sites']):
            begin = f'// BEGIN ANNOTATION {i}\n' + s['importer_prefix']
            end = f'\n// END ANNOTATION {i}\n'
            body = S.LOOPS.get(name, {}).get(i, old.split(begin, 1)[1].split(end, 1)[0])
            raw = '/*@' + body + '*/' if s['style'] == 'block' else '//@' + body
            prev = old.split(begin, 1)[1].split(end, 1)[0]
            deltas.append((s['start'], len(body) - len(prev)))
            s['raw_sha256'] = M.sha(M.encoded(raw))
            parts.append((s, raw)); text += '' if i else M.body_annotations.TEMPLATE_MARKER
            text += ('\n' if i else '') + begin + body + end
        # anchors are expressed in the layer-restored view: move them by the edit sizes
        offset = 0; starts = []
        for (s, raw), (_, d) in zip(parts, deltas):
            starts.append((s['start'] + offset, d))
            offset += len(s['prefix'] + raw + s['suffix']) - (s['end'] - s['start']) - d
        for anchor in entry['anchors']:
            move = sum(d for p, d in starts if p < anchor['start'])
            anchor['start'] += move; anchor['end'] += move
        for s, raw in reversed(parts):
            restored = restored[:s['start']] + s['prefix'] + raw + s['suffix'] + restored[s['end']:]
        layer['restored_source_sha256'] = M.sha(M.encoded(restored))
    full = restored
    for anchor, body in reversed(list(zip(entry['anchors'], bodies))):
        assert full[anchor['start']:anchor['end']] == anchor['replacement'], name
        raw = '/*@' + body + '*/' if anchor['style'] == 'block' else '//@' + body
        full = full[:anchor['start']] + anchor['prefix'] + raw + anchor['suffix'] + full[anchor['end']:]
    found = M.extract(full)
    assert [c['function'] for c in found] == [c['function'] for c in entry['contracts']]
    entry['contracts'] = [{k: v for k, v in c.items() if k not in ('body', 'raw')} for c in found]
    entry['template_sha256'] = M.sha(M.encoded(text))
    entry['annotated_source_sha256'] = M.sha(M.encoded(full))
    assert M.annotated_source(entry, clean, text) == full
    path.write_bytes(M.encoded(text))
    if a.annotated:
        dest = a.annotated / name
        dest.parent.mkdir(parents=True, exist_ok=True)
        if dest.is_symlink(): dest.unlink()
        dest.write_bytes(M.encoded(full))
    print('published', name, entry['template_sha256'][:12])
M.validate_catalog_shape(data)
M.write_json(catalog, data)
