#!/usr/bin/env python3
"""Discover published candidate variants without replacing a general API contract.

This catalog is a lookup layer, not a proof cache or an implicit profile selector.
Run the selected package's materializer and effective-interface checks before use.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re

SPECS = Path(__file__).resolve().parents[1]
ROOT = SPECS.parents[2]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def build(specs):
    baseline = json.loads((specs / 'contracts/catalog.json').read_text())
    bindings = {}
    for entry in baseline['entries']:
        for site in entry['contracts']:
            if site.get('definition'):
                bindings.setdefault(site['function'], set()).add(entry['repository'] + '/' + entry['source'])
    entries = []
    for path in sorted((specs / 'contracts/packages').rglob('*')):
        if not path.is_file() or not (path.name.endswith('.acsl.in') or path.suffix == '.acsl'):
            continue
        names = sorted(set(re.findall(r'^\s*function\s+([^:\n]+):', path.read_text(), re.M)))
        metadata = sorted(p for p in path.parent.glob('*.json') if p.stat().st_size < 1024 * 1024)
        entries.append({
            'variant': str(path.relative_to(specs)), 'sha256': sha(path), 'functions': names,
            'kind': 'profile_resolved_importer_template' if path.name.endswith('.in') else ('importer_candidate' if names else 'retained_logic_or_body_annotations'),
            'definition_lookup_candidates': {n: sorted(bindings.get(n, [])) for n in names},
            'metadata': [{'path': str(p.relative_to(specs)), 'sha256': sha(p)} for p in metadata],
            'status': 'candidate; explicit source/profile selection and effective consumption checks required',
            'reviewed': False, 'accepted': False, 'certified': False,
        })
    return {'schema_version': 1, 'source_catalog_sha256': sha(specs / 'contracts/catalog.json'),
            'entries': entries, 'variant_count': len(entries),
            'function_name_count': len({n for e in entries for n in e['functions']}),
            'scope': 'Candidate discovery only. Multiple revisions/profiles are alternatives, never automatically conjoined or substituted. Definition lookup is a candidate set, not resolved static/profile binding. Historical evidence and reusable source remain separate.'}


def verify(specs, catalog):
    seen = set()
    for entry in catalog['entries']:
        rel = Path(entry['variant'])
        if rel.is_absolute() or '..' in rel.parts or str(rel) in seen:
            raise ValueError('Unsafe/duplicate variant path')
        seen.add(str(rel))
        if sha(specs / rel) != entry['sha256']:
            raise ValueError('Changed candidate variant: ' + str(rel))
        if any(entry[k] for k in ('reviewed', 'accepted', 'certified')):
            raise ValueError('Discovery cannot promote a proof decision')
        for meta in entry['metadata']:
            p = Path(meta['path'])
            if p.is_absolute() or '..' in p.parts or sha(specs / p) != meta['sha256']:
                raise ValueError('Changed/unsafe candidate metadata')
    if len(seen) != catalog['variant_count']:
        raise ValueError('Variant census differs')
    if sha(specs / 'contracts/catalog.json') != catalog['source_catalog_sha256']:
        raise ValueError('Definition lookup catalog has changed; rebuild discovery index')
    return {'variants_checked': len(seen), 'proofs_accepted': 0}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--specs', type=Path, default=SPECS)
    sub = p.add_subparsers(dest='command', required=True)
    sub.add_parser('publish')
    sub.add_parser('verify')
    lookup = sub.add_parser('lookup')
    lookup.add_argument('function')
    args = p.parse_args(); specs = args.specs.resolve(); path = specs / 'contracts/investigations.json'
    if args.command == 'publish':
        data = build(specs)
        verify(specs, data)
        path.write_text(json.dumps(data, indent=2, sort_keys=True) + '\n')
        print(json.dumps({'variants': data['variant_count'], 'function_names': data['function_name_count']}))
    else:
        data = json.loads(path.read_text())
        checked = verify(specs, data)
        if args.command == 'verify': print(json.dumps(checked))
        else: print(json.dumps([e for e in data['entries'] if args.function in e['functions']], indent=2))


if __name__ == '__main__':
    main()
