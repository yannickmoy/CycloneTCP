#!/usr/bin/env python3
"""One-shot integration of the explicitly authorized repair source baseline."""
import difflib
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'fixes/approved-baseline-20261228'
sys.path.insert(0, str(ROOT / 'proof/frama-c'))
import approved_baseline as baseline
import verify


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    OUT.mkdir(exist_ok=False)
    saved = OUT / 'before-tools'
    for name in ['proof/frama-c/approved_baseline.py', 'proof/frama-c/verify.py',
                 'proof/frama-c/core/verify_core.py', 'proof/frama-c/core/targets.json',
                 'proof/frama-c/codebase/targets.json',
                 'proof/frama-c/codebase/eva-first-investigation-queue.json']:
        dest = saved / name
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ROOT / name, dest)
    changed = subprocess.check_output(['git', 'diff', '--name-only', baseline.BASE,
        '--', '*.c', '*.h', ':(exclude)proof/**', ':(exclude)fixes/**'], cwd=ROOT,
        text=True).splitlines()
    patch = []
    records = {}
    for name in changed:
        old = baseline.expected_source(ROOT, name)
        current = (ROOT / name).read_text(errors='surrogateescape')
        if verify.tokens(old) == verify.tokens(current):
            continue
        path = OUT / 'previous-approved' / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(old, errors='surrogateescape')
        patch.extend(difflib.unified_diff(old.splitlines(True), current.splitlines(True),
            fromfile='a/' + name, tofile='b/' + name))
        records[name] = {'previous_approved_sha256': sha(path),
                         'repaired_source_sha256': sha(ROOT / name)}
    assert records
    patch_path = OUT / 'implementation.patch'
    patch_path.write_text(''.join(patch), errors='surrogateescape')
    dependencies = {}
    for name in ['../Common/debug.c', '../CycloneCRYPTO/encoding/oid.c',
                 '../CycloneCRYPTO/encoding/oid.h']:
        dest = OUT / 'expected-dependencies' / name.removeprefix('../')
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ROOT / name, dest)
        dependencies[name] = {'reference': str(dest.relative_to(ROOT)), 'sha256': sha(dest)}
    (OUT / 'sources.json').write_text(json.dumps({'sources': records,
        'dependencies': dependencies, 'patch_sha256': sha(patch_path),
        'authorization': 'User explicitly authorized direct production/library fixes and fixes/ records.',
        'proof_acceptance': False}, indent=2) + '\n')
    target = ROOT / 'proof/frama-c/approved_baseline.py'
    text = target.read_text()
    addition = ('REPAIR_PATCH = ' + repr(str(patch_path.relative_to(ROOT))) + '\n'
        'REPAIR_PATCH_SHA256 = ' + repr(sha(patch_path)) + '\n'
        'REPAIR_FILES = ' + repr(tuple(records)) + '\n'
        'FILES += tuple(name for name in REPAIR_FILES if name not in FILES)\n'
        'DEPENDENCY_SOURCES = ' + repr(dependencies) + '\n'
        'INPUTS += [REPAIR_PATCH] + [v["reference"] for v in DEPENDENCY_SOURCES.values()]\n')
    assert 'REPAIR_PATCH =' not in text
    text = text.replace('CONFIG_SHA256 = {', addition + 'CONFIG_SHA256 = {', 1)
    point = '    if name in FILES:\n        return corrected_sources'
    check = ('    repair_bytes = (root / REPAIR_PATCH).read_bytes()\n'
             '    if hashlib.sha256(repair_bytes).hexdigest() != REPAIR_PATCH_SHA256:\n'
             '        raise RuntimeError("Authorized implementation repair patch differs from its pinned digest")\n')
    assert point in text
    text = text.replace(point, check + point, 1)
    text = text.replace('spi_shift_bytes + mqtt_bytes)[name]',
                        'spi_shift_bytes + mqtt_bytes + repair_bytes)[name]', 1)
    text += '''

def expected_dependency_source(root, name):
    """Pinned authorized dependency source; annotations remain freely comparable."""
    entry = DEPENDENCY_SOURCES[name]
    data = (root / entry['reference']).read_bytes()
    if hashlib.sha256(data).hexdigest() != entry['sha256']:
        raise RuntimeError('Authorized dependency reference differs: ' + name)
    return data.decode('utf-8', errors='surrogateescape')
'''
    target.write_text(text)
    target = ROOT / 'proof/frama-c/verify.py'
    text = target.read_text()
    text = text.replace("changed - {'cpu_endian.c', 'cpu_endian.h'}",
                        "changed - {'cpu_endian.c', 'cpu_endian.h', 'debug.c'}")
    text = text.replace('Common has modified tracked files outside the endian contracts',
                        'Common has modified tracked files outside approved dependencies')
    line = "        original = output(['git', '-C', str(common), 'show', COMMON_BASE + ':' + name])"
    assert line in text
    text = text.replace(line, '''        original = (approved_baseline.expected_dependency_source(ROOT, '../Common/debug.c')
                    if name == 'debug.c' else
                    output(['git', '-C', str(common), 'show', COMMON_BASE + ':' + name]))''', 1)
    line = '    check_common_source(common)\n'
    assert line in text
    text = text.replace(line, line + '''    for name in approved_baseline.DEPENDENCY_SOURCES:
        source = ROOT / name
        if source.is_symlink() or not source.is_file():
            raise RuntimeError('Approved dependency replaced or removed: ' + name)
        expected = approved_baseline.expected_dependency_source(ROOT, name)
        if tokens(expected) != tokens(source.read_text(errors='surrogateescape')):
            raise RuntimeError('Executable tokens changed in dependency: ' + name)
''', 1)
    text = text.replace('# These verified dependency contracts may change comments, never C tokens.',
        '# Endian changes remain annotation-only; debug.c has a pinned authorized repair.')
    target.write_text(text)
    print(json.dumps({'changed_executable_files': len(records),
        'dependency_references': len(dependencies), 'patch_sha256': sha(patch_path)}), flush=True)


if __name__ == '__main__':
    main()
