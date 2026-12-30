"""Compose five reviewed-shape private formatter repairs into fresh current sources."""
from pathlib import Path
import argparse
import difflib
import hashlib
import json
import os
import re
import shutil

TARGET = Path('dns_sd/dns_sd_responder_misc.c')
REPAIRS = {
    'dns-sd-ptr-encoder-error': 'dnsSdResponderFormatPtrRecord',
    'dns-sd-enum-ptr-encoder-error': 'dnsSdResponderFormatServiceEnumPtrRecord',
    'dns-sd-srv-encoder-error': 'dnsSdResponderFormatSrvRecord',
    'dns-sd-txt-encoder-error': 'dnsSdResponderFormatTxtRecord',
    'dns-sd-nsec-capacity-and-encoder': 'dnsSdResponderFormatNsecRecord',
}
TOKENS = re.compile(r'"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'|/\*.*?\*/|//[^\n]*|.', re.S)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def function(text, name):
    starts = list(re.finditer(r'^error_t\s+' + re.escape(name) + r'\s*\([^;{}]*\)\s*\{', text, re.M))
    if len(starts) != 1:
        raise ValueError('Ambiguous formatter definition: ' + name)
    match = starts[0]
    opening = match.end() - 1
    depth = 0
    for token in TOKENS.finditer(text, opening):
        if token[0] == '{':
            depth += 1
        elif token[0] == '}':
            depth -= 1
            if depth == 0:
                return match.start(), token.end()
    raise ValueError('Unclosed formatter: ' + name)


def source_files(root):
    for directory, dirs, names in os.walk(root):
        dirs[:] = sorted(n for n in dirs if n not in ('proof', 'fixes', '.git') and not n.startswith('.'))
        for name in sorted(names):
            path = Path(directory) / name
            if path.suffix in ('.c', '.h'):
                yield path


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2) + '\n')


def compose(root, fixes, out):
    if out.exists():
        raise ValueError('Use fresh external composition output')
    specs = Path(__file__).resolve().parents[3]
    if out == specs or specs in out.parents or out == root or root in out.parents:
        raise ValueError('Composition outputs must be external')
    out.mkdir(parents=True)
    current = (root / TARGET).read_bytes()
    text = current.decode()
    changes = []
    records = []
    for directory, name in REPAIRS.items():
        d = fixes / directory
        before = (d / 'before.c').read_bytes()
        after = (d / 'after.c').read_bytes()
        if before != current:
            raise ValueError('Main no longer matches independent common-before: ' + directory)
        a, b = function(text, name)
        changed_text = after.decode()
        c, e = function(changed_text, name)
        replacement = changed_text[c:e]
        if text[:a] + replacement + text[b:] != changed_text:
            raise ValueError('Repair changes more than its named formatter: ' + directory)
        patches = list(d.glob('*.patch'))
        if len(patches) != 1:
            raise ValueError('Ambiguous executable patch: ' + directory)
        changes.append((a, b, replacement))
        records.append(dict(name=name, directory=str(d), before_sha256=sha(before), after_sha256=sha(after),
                            patch_sha256=sha(patches[0].read_bytes()),
                            original_function_sha256=sha(text[a:b].encode()),
                            repaired_function_sha256=sha(replacement.encode())))
    aggregate = text
    for a, b, replacement in sorted(changes, reverse=True):
        aggregate = aggregate[:a] + replacement + aggregate[b:]
    (out / 'aggregate.c').write_text(aggregate)
    (out / 'aggregate.patch').write_text(''.join(difflib.unified_diff(text.splitlines(True), aggregate.splitlines(True),
                                           'a/' + TARGET.as_posix(), 'b/' + TARGET.as_posix())))
    captured = {}
    for name in ('CycloneTCP', 'Common', 'CycloneCRYPTO', 'CycloneSSL'):
        original_root = root if name == 'CycloneTCP' else root.parent / name
        for source in source_files(original_root):
            rel = source.relative_to(original_root)
            data = source.read_bytes()
            captured[str(source)] = sha(data)
            for variant in ('original', 'aggregate'):
                destination = out / 'sources' / variant / name / rel
                destination.parent.mkdir(parents=True, exist_ok=True)
                destination.write_bytes(aggregate.encode() if variant == 'aggregate' and name == 'CycloneTCP' and rel == TARGET else data)
    for path, digest in captured.items():
        if sha(Path(path).read_bytes()) != digest:
            raise ValueError('Live source changed during snapshot: ' + path)
    write(out / 'source-snapshot.json', captured)
    result = dict(main_root=str(root), main_before_sha256=sha(current), aggregate_sha256=sha(aggregate.encode()),
                  aggregate_patch_sha256=sha((out / 'aggregate.patch').read_bytes()), changed_functions=records,
                  source_files=len(captured), method='Independent whole-function replacement with exact whole-file single-function-delta check per repair',
                  source_snapshot_stable=True, main_modified=False, reviewed=False, accepted=False, certified=False)
    write(out / 'COMPOSITION.json', result)
    write(out / 'SNAPSHOT_MANIFEST.json', {str(p.relative_to(out)): sha(p.read_bytes())
          for p in sorted((out / 'sources').rglob('*')) if p.is_file()})
    print(json.dumps({k: v for k, v in result.items() if k != 'changed_functions'}), flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, required=True)
    parser.add_argument('--fixes', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    compose(args.root.resolve(), args.fixes.resolve(), args.out.resolve())
