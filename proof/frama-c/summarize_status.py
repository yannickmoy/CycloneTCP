#!/usr/bin/env python3
"""Summarize curated historical evidence and count source annotations; run no proofs."""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[2]
BASE = '28b61194d167b9abc157fdcb62e0adb4c5b36db5'
RECORD_DIR = ROOT / 'proof/frama-c/codebase'
TOKENS = re.compile(
    r'"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'|/\*.*?\*/|//[^\n]*', re.S)
CLAUSES = re.compile(
    r'(?<![\w\\])(?:loop\s+(?:invariant|assigns|variant)|'
    r'complete\s+behaviors|disjoint\s+behaviors|requires|ensures|assigns|'
    r'terminates|assumes|assert|behavior|allocates|frees|decreases|exits|'
    r'breaks|continues|returns|axiom|axiomatic|lemma|predicate|logic|ghost|split)\b')


def git(*args):
    return subprocess.check_output(['git', *args], cwd=ROOT, text=True)


def annotations():
    # This pinned upstream has no ACSL comment markers, so current counts are additions.
    baseline = subprocess.run(
        ['git', 'grep', '-l', '-F', '-e', '/*@', '-e', '//@', BASE,
         '--', '*.c', '*.h', ':!proof'], cwd=ROOT, capture_output=True)
    if baseline.returncode != 1:
        raise RuntimeError('Expected the pinned upstream to contain no ACSL comments')
    counts = Counter()
    files = {}
    for name in git('ls-files', '-z').split('\0'):
        if not name.endswith(('.c', '.h')) or name.startswith('proof/'):
            continue
        data = (ROOT / name).read_bytes()
        blocks = [m.group() for m in TOKENS.finditer(data.decode('latin1'))
                  if m.group().startswith(('/*@', '//@'))]
        if not blocks:
            continue
        clauses = Counter()
        for block in blocks:
            body = re.sub(r'//[^\n]*', '', block[3:])
            found = [' '.join(m.group().split()) for m in CLAUSES.finditer(body)]
            if not found:
                raise RuntimeError('Unclassified annotation in ' + name)
            clauses.update(found)
        counts.update(clauses)
        files[name] = {
            'sha256': hashlib.sha256(data).hexdigest(),
            'comments': len(blocks),
            'comment_lines': sum(len(b.splitlines()) for b in blocks),
            'categories': dict(sorted(clauses.items())),
        }
    return {
        'baseline': BASE,
        'method': 'Lexical clause/declaration keyword occurrences inside ACSL comments; '
                  'tracked production .c/.h only, before preprocessing. Includes '
                  'header contracts, all conditional branches and unproved candidates. '
                  'Excludes proof/, generated RTEs, external dependencies and models. '
                  'Behavior declarations and the Eva split directive are counted separately.',
        'files': files,
        'annotated_files': len(files),
        'comments': sum(f['comments'] for f in files.values()),
        'comment_lines': sum(f['comment_lines'] for f in files.values()),
        'categories': dict(sorted(counts.items())),
        'total': sum(counts.values()),
    }


def summarize():
    records = {}
    latest = {}

    def read(name):
        raw = (RECORD_DIR / name).read_bytes()
        records[name] = hashlib.sha256(raw).hexdigest()
        return json.loads(raw)

    def overlay(results, name, section):
        for identity, result in results.items():
            latest[identity] = {**result, 'summary_record': name,
                                'summary_section': section}

    name = 'eva-local-results.json'
    initial = read(name)
    overlay(initial['carried_proofs'], name, 'carried_proofs')
    overlay(initial['results'], name, 'results')
    for name, section in [
        ('newly-compilable-results.json', 'historical_baseline'),
        ('newly-compilable-results.json', 'annotated_source_replay'),
        ('runtime-fix-results.json', 'proof'),
        ('ipv6-getter-preconditions-results.json', 'proof'),
        ('ip-wall-timeout-results.json', None),
    ]:
        record = read(name)
        overlay((record[section] if section else record)['results'], name,
                section + '.results' if section else 'results')
    # These are fresh regressions of already-counted core functions, not new IDs.
    name = 'socket-refined-contracts-results.json'
    if (RECORD_DIR / name).exists():
        regression = read(name)['core_regression']['results']
        overlay({f"{r['file']}:{function}:1": r for function, r in regression.items()},
                name, 'core_regression.results')
    assert len(latest) == initial['inventory_count']
    independent = {k for k, r in latest.items()
                   if r['status'] in ('proved', 'carried_full_contract_proof')}
    combined = {k for k, r in latest.items() if k not in independent
                and r.get('context_proof', {}).get('status') == 'context_proved'}
    sdk = read('sdk-profiles.json')
    parsed_files = {f for f, r in sdk['profiles'].items()
                    if r['observed_native_exit_code'] == 0
                    and r['observed_parse_exit_code'] == 0}
    compile_only = {k for k, r in latest.items()
                    if r['status'] == 'native_compile_error'
                    and k.split(':')[0] in parsed_files}
    assert len(compile_only) == sdk['counts']['native_and_parse_success_present_functions']
    unresolved = Counter('parsed_no_proof_attempt' if k in compile_only else r['status']
                         for k, r in latest.items() if k not in independent)
    groups = {}
    for folder in sorted({k.split('/')[0] for k in latest}):
        ids = {k for k in latest if k.startswith(folder + '/')}
        groups[folder] = {'inventory': len(ids), 'independent_wp': len(ids & independent),
                          'combined_only': len(ids & combined),
                          'neither_independent_nor_combined': len(ids - independent - combined)}

    def entry(identity):
        r = latest[identity]
        return {'id': identity, 'record': r['summary_record'],
                'section': r['summary_section'], 'recorded_status': r['status']}

    return {
        'source_head': git('rev-parse', 'HEAD').strip(),
        'scope': 'Cumulative source-bound records, not a fresh verification of HEAD '
                 'or a composed whole-codebase certificate. Later targeted records '
                 'replace earlier outcomes only for their selected identities.',
        'input_record_sha256': records,
        'inventory_count': len(latest),
        'independent_wp_count': len(independent),
        'combined_only_count': len(combined),
        'without_independent_count': len(latest) - len(independent),
        'neither_independent_nor_combined_count': len(latest) - len(independent | combined),
        'independent_wp': [entry(k) for k in sorted(independent)],
        'combined_only': [entry(k) for k in sorted(combined)],
        'eva_only_harness_ids': initial['previous_harness_only_ids_retried'],
        'unresolved_outcomes': dict(sorted(unresolved.items())),
        'directories': groups,
        'annotations': annotations(),
    }


def function_index(data):
    lines = ['# Functions with recorded proofs', '',
             'Generated by `summarize_status.py`; see the [repository summary](../../README.md).',
             '', data['scope'], '',
             'Each identity is `file:function:variant`. Record links lead to the curated',
             'source/configuration hashes and acceptance results; they are not fresh',
             'certificates for current files. WP counts include Qed and external provers.',
             'Combined results assume the recorded generated entry context and function',
             'preconditions; wrapper-call obligations are separate.', '']
    for title, key in [('Independent WP', 'independent_wp'),
                       ('Additional Eva+WP entry-context results', 'combined_only')]:
        lines += ['## ' + title, '', '| Function identity | Evidence |', '|---|---|']
        for r in data[key]:
            lines.append(f"| `{r['id']}` | [{r['record']}](codebase/{r['record']}) "
                         f"→ `{r['section']}` |")
        lines.append('')
    lines += ['## Eva-only TCP harness results', '',
              'RTE results in the documented harness, excluding frame and termination',
              'obligations; these remain outside both WP categories above.', '']
    lines += ['- `' + identity + '`' for identity in data['eva_only_harness_ids']]
    lines += ['', 'See [scope and evidence](codebase/EVA_LOCAL_REPLAY.md).', '']
    return '\n'.join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--json', type=Path, help='Write the summary JSON')
    parser.add_argument('--functions', type=Path, help='Write the Markdown function index')
    args = parser.parse_args()
    data = summarize()
    if args.json:
        args.json.write_text(json.dumps(data, indent=2) + '\n')
    if args.functions:
        args.functions.write_text(function_index(data))
    print(json.dumps({key: data[key] for key in (
        'inventory_count', 'independent_wp_count', 'combined_only_count',
        'without_independent_count', 'unresolved_outcomes')}, indent=2))
    print('Annotation categories:', json.dumps(data['annotations']['categories'], sort_keys=True))


if __name__ == '__main__':
    main()
