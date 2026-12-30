#!/usr/bin/env python3
"""Plan/apply/verify/rollback checked runner relocation. Evidence stays outside specs."""
from __future__ import annotations
import argparse
import ast
import hashlib
import json
import os
from pathlib import Path
import shutil
import stat

TOPS = ('', 'codebase', 'core', 'tcp')
TOOL_FILES = ('loader.py', 'run.py', 'migrate.py', 'README.md', 'test_loader.py')

def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def write(path, obj):
    Path(path).write_text(json.dumps(obj, indent=2, sort_keys=True) + '\n')

def shim(key):
    depth = len(Path(key).parts)-1
    return ('#!/usr/bin/env python3\n'
            '# Compatibility entry point; maintained source is in specs/runners/payloads.\n'
            '# Keep this path for historical CLI/import consumers; use source_path for inspection.\n'
            '__import__("runpy").run_path(str(__import__("pathlib").Path(__file__).absolute()'
            f'.parents[{depth}] / "specs/runners/loader.py"))["exec_legacy"](globals(), {key!r})\n')


def payload_source(path):
    """Explicit compatibility rewrites for readers of another runner's source.

    Original bytes are separately archived. Only the read receiver is changed;
    arbitrary filesystem reads are never monkeypatched.
    """
    raw = path.read_bytes()
    try:
        text = raw.decode('utf-8'); tree = ast.parse(text)
    except (UnicodeError, SyntaxError):
        return raw, []
    bindings = {}
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign):
            value = ast.unparse(node.value)
            if '.py' in value and 'read_' not in value:
                for name in node.targets:
                    if isinstance(name, ast.Name): bindings[name.id] = value
    edits = []
    lines = raw.splitlines(keepends=True)
    for node in ast.walk(tree):
        if not (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)
                and node.func.attr in ('read_text', 'read_bytes')):
            continue
        receiver = node.func.value
        expr = ast.unparse(receiver)
        indirect = isinstance(receiver, ast.Name) and receiver.id in bindings
        own_source = expr in ('Path(__file__)', 'pathlib.Path(__file__)')
        literal_py = any(isinstance(x, ast.Constant) and isinstance(x.value, str)
                         and x.value.endswith('.py') for x in ast.walk(receiver))
        if not (indirect or own_source or literal_py): continue
        start = sum(map(len, lines[:receiver.lineno-1])) + receiver.col_offset
        end = sum(map(len, lines[:receiver.end_lineno-1])) + receiver.end_col_offset
        original = raw[start:end].decode('utf-8')
        replacement = "globals().get('__runner_source_path__', lambda value: value)(" + original + ")"
        edits.append({'start': start, 'end': end, 'line': node.lineno,
                      'before': original, 'after': replacement,
                      'reason': 'canonical payload source read rather than legacy compatibility shim'})
    changed = raw
    for edit in sorted(edits, key=lambda x:x['start'], reverse=True):
        changed = changed[:edit['start']] + edit['after'].encode() + changed[edit['end']:]
    ast.parse(changed.decode('utf-8'))
    return changed, edits

def configured_data(path):
    name = path.name
    if not any(name.endswith(s) for s in ('-selection.json', '-targets.json', '-contexts.json')):
        return False
    try:
        value = json.loads(path.read_text())
    except (ValueError, UnicodeError):
        return False
    if not isinstance(value, list) or not value:
        return False
    if name.endswith('-selection.json'):
        return all(isinstance(x, str) and '.c:' in x and x.rsplit(':', 1)[-1].isdigit() for x in value)
    if name.endswith('-targets.json'):
        return all(isinstance(x, dict) and isinstance(x.get('file'), str) and isinstance(x.get('name'), str) and not any(k in x for k in ('goals', 'verdict', 'report', 'stdout', 'stderr')) for x in value)
    return all(isinstance(x, dict) and isinstance(x.get('file'), str) and isinstance(x.get('fn'), str) and not any(k in x for k in ('goals', 'verdict', 'report', 'stdout', 'stderr')) for x in value)

def plan(proof, out):
    out.mkdir()
    assets = {}
    exclusions = []
    pointers = []
    risks = []
    for subdir in TOPS:
        for path in sorted((proof/subdir).iterdir()):
            if not path.is_file() or path.is_symlink():
                continue
            key = str(path.relative_to(proof))
            if path.suffix == '.py':
                kind = 'python'
                payload = 'payloads/' + key
                try:
                    tree = ast.parse(path.read_text())
                    for node in ast.walk(tree):
                        if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
                            expr = ast.unparse(node.func.value)
                            if node.func.attr in ('read_text', 'read_bytes', 'open', 'getsource') and ('__file__' in expr or '.py' in expr or node.func.attr == 'getsource'):
                                risks.append({'file': key, 'line': node.lineno, 'operation': node.func.attr, 'receiver': expr})
                except (SyntaxError, UnicodeError) as error:
                    risks.append({'file': key, 'existing_parse_failure': str(error), 'preserved_unmodified': True})
            elif configured_data(path):
                kind = 'data'
                payload = 'assets/' + key
            else:
                classification = 'contract/template dependency; not relocated by this runner-only plan' if path.suffix in ('.c','.h','.acsl','.patch','.conf') else 'report/evidence/central-or-unclassified metadata; preserved in place'
                row = {'path': key, 'sha256': digest(path), 'classification': classification}
                (pointers if path.suffix in ('.c','.h','.acsl','.patch','.conf') else exclusions).append(row)
                continue
            record = {'kind': kind, 'canonical': payload, 'original_sha256': digest(path),
                      'mode': stat.S_IMODE(path.stat().st_mode), 'legacy': key}
            if kind == 'python':
                payload_bytes, edits = payload_source(path)
                record['payload_sha256'] = hashlib.sha256(payload_bytes).hexdigest()
                record['source_read_edits'] = edits
                record['shim_sha256'] = hashlib.sha256(shim(key).encode()).hexdigest()
            else:
                record['alias_target'] = os.path.relpath(proof/'specs/runners'/payload, path.parent)
            assets[key] = record
    for path in sorted((proof/'config').glob('*')):
        if path.is_file():
            pointers.append({'path': str(path.relative_to(proof)), 'sha256': digest(path), 'classification': 'shared frontend config dependency; preserved pending explicit owner coordination'})
    result = {'schema_version': 1, 'proof_root': str(proof), 'assets': assets,
              'dependency_pointers': pointers, 'excluded': exclusions,
              'source_inspection_risks': risks,
              'scope': 'Top-level maintained assets only. Explicit source-reader compatibility edits are mapped; their original bytes are archived. No recursive output/archive/private evidence migration.',
              'historical_evidence': 'Old paths now contain shims/data aliases after apply. Original Python bytes survive exactly in unchanged payloads or originals/ for explicitly adjusted source readers; old path hashes are historical, not recertified.',
              'tools': {name: digest(Path(__file__).with_name(name)) for name in TOOL_FILES},
              'reviewed': False, 'accepted': False, 'certified': False}
    write(out/'plan.json', result)
    print(json.dumps({'python': sum(x['kind']=='python' for x in assets.values()), 'data': sum(x['kind']=='data' for x in assets.values()), 'dependencies': len(pointers), 'excluded': len(exclusions), 'risks': len(risks), 'plan': str(out/'plan.json')}))

def check_plan(plan_path, proof):
    data = json.loads(plan_path.read_text())
    if str(proof) != data['proof_root']:
        raise ValueError('Plan belongs to another checkout; generate a fresh plan.')
    for key, record in data['assets'].items():
        if Path(key).is_absolute() or '..' in Path(key).parts or record['legacy'] != key:
            raise ValueError(f'Unsafe asset key: {key}')
        if record['canonical'] != ('payloads/' if record['kind']=='python' else 'assets/')+key:
            raise ValueError(f'Unexpected canonical mapping: {key}')
    return data

def apply(plan_path, proof, out, tools):
    data = check_plan(plan_path, proof)
    destination = proof/'specs/runners'
    if destination.exists():
        raise ValueError(f'Destination already exists: {destination}')
    for key, record in data['assets'].items():
        if (proof/key).is_symlink() or digest(proof/key) != record['original_sha256']:
            raise ValueError(f'Changed source before apply: {key}')
    for name, expected in data['tools'].items():
        if digest(tools/name) != expected:
            raise ValueError(f'Changed migration tool: {name}')
    out.mkdir()
    destination.mkdir(parents=True)
    journal = {'plan': str(plan_path), 'plan_sha256': digest(plan_path), 'completed': [], 'phase': 'copy-payloads'}
    write(out/'journal.json', journal)
    # Install every byte-preserved payload and loader before replacing any old entry.
    for name in TOOL_FILES:
        shutil.copy2(tools/name, destination/name)
    for key, record in data['assets'].items():
        target = destination/record['canonical'];target.parent.mkdir(parents=True, exist_ok=True)
        if record['kind'] == 'python':
            payload_bytes, edits = payload_source(proof/key)
            assert edits == record['source_read_edits']
            target.write_bytes(payload_bytes);target.chmod(record['mode'])
            assert digest(target) == record['payload_sha256']
            if edits:
                original = destination/'originals'/key;original.parent.mkdir(parents=True,exist_ok=True)
                shutil.copy2(proof/key,original)
        else:
            shutil.copy2(proof/key, target)
            assert digest(target) == record['original_sha256']
    manifest = {k: data[k] for k in ('schema_version','assets','dependency_pointers','scope','historical_evidence')}
    write(destination/'manifest.json', manifest)
    journal['phase'] = 'replace-legacy';write(out/'journal.json', journal)
    for key, record in data['assets'].items():
        legacy = proof/key
        if digest(legacy) != record['original_sha256']:
            raise ValueError(f'Concurrent modification; partial migration retained: {key}')
        temp = legacy.with_name(legacy.name+'.migration-tmp')
        if temp.exists() or temp.is_symlink():
            raise ValueError(f'Temporary path already exists: {temp}')
        if record['kind'] == 'python':
            temp.write_text(shim(key));temp.chmod(record['mode'])
        else:
            temp.symlink_to(record['alias_target'])
        os.replace(temp, legacy)
        journal['completed'].append(key)
        write(out/'journal.json', journal)
    journal['phase'] = 'complete';write(out/'journal.json', journal)
    verify(proof, out/'verification.json')

def verify(proof, output):
    root = proof/'specs/runners';data = json.loads((root/'manifest.json').read_text());result={}
    for key, record in data['assets'].items():
        canonical=root/record['canonical'];legacy=proof/key
        assert digest(canonical)==record.get('payload_sha256',record['original_sha256']),key
        if record.get('source_read_edits'):
            assert digest(root/'originals'/key)==record['original_sha256'],key
        if record['kind']=='python':
            assert not legacy.is_symlink() and digest(legacy)==record['shim_sha256'],key
        else:
            assert legacy.is_symlink() and os.readlink(legacy)==record['alias_target'] and digest(legacy)==record['original_sha256'],key
        result[key]={'canonical_sha256':digest(canonical),'legacy_sha256':digest(legacy),'kind':record['kind']}
    write(output,{'assets':result,'payloads_match_recorded_revisions':True,'reviewed':False,'accepted':False,'certified':False})

def rollback(proof, out):
    root=proof/'specs/runners';data=json.loads((root/'manifest.json').read_text());out.mkdir()
    # Refuse to discard later edits to either copy. No forced rollback.
    verify(proof,out/'before.json')
    for key, record in data['assets'].items():
        temp=(proof/key).with_name(Path(key).name+'.rollback-tmp');assert not temp.exists()
        original=root/'originals'/key if record.get('source_read_edits')else root/record['canonical']
        shutil.copy2(original,temp);temp.chmod(record['mode']);os.replace(temp,proof/key)
    write(out/'restored.json',{key:digest(proof/key)for key in data['assets']})
    # Keep canonical files and manifest as rollback history; no destructive rm.

def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('action',choices=['plan','apply','verify','rollback']);parser.add_argument('--proof-root',type=Path,required=True);parser.add_argument('--out',type=Path,required=True);parser.add_argument('--plan',type=Path);parser.add_argument('--tools',type=Path,default=Path(__file__).resolve().parent);args=parser.parse_args();proof=args.proof_root.resolve();out=args.out.resolve()
    if proof/'specs'==out or proof/'specs'in out.parents:
        parser.error('Migration evidence/output must be outside specs')
    if out.exists():parser.error('Output already exists; preserve the prior attempt')
    if args.action=='plan':plan(proof,out)
    elif args.action=='apply':
        if not args.plan:parser.error('--plan is required')
        apply(args.plan.resolve(),proof,out,args.tools.resolve())
    elif args.action=='verify':out.mkdir();verify(proof,out/'verification.json')
    else:rollback(proof,out)

if __name__=='__main__':main()
