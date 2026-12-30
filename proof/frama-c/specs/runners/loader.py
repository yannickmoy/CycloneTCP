"""Load canonical runner payloads while preserving legacy path/import semantics.

No I/O monkeypatches: callers needing source bytes should use source_path/text.
``__file__`` remains the legacy logical path; code filenames point at payloads.
"""
from __future__ import annotations
import hashlib
import json
from pathlib import Path
import sys
import types

RUNNERS = Path(__file__).resolve().parent
PROOF = RUNNERS.parent.parent
OUTPUT_OPTIONS = {'--out', '--output', '--output-dir', '--out-dir', '--workspace', '--report-dir'}

def _python_payload(key):
    path = Path(key)
    if path.is_absolute() or '..' in path.parts:
        raise ValueError(f'Unsafe runner key: {key}')
    payload = RUNNERS / 'payloads' / path
    if not payload.is_file() or payload.suffix != '.py':
        raise ValueError(f'Unknown runner: {key}')
    return payload

def _key(value):
    if hasattr(value, '__file__'):
        value = value.__file__
    path = Path(value)
    if path.is_absolute():
        for base in (RUNNERS / 'payloads', RUNNERS / 'assets', PROOF):
            try:
                return str(path.relative_to(base))
            except ValueError:
                pass
        return str(path)
    return str(path)

def source_path(value):
    """Return canonical bytes for a migrated legacy path or imported module."""
    key = _key(value)
    for kind in ('payloads', 'assets'):
        candidate = RUNNERS / kind / key
        if candidate.is_file():
            return candidate
    return PROOF / key

def source_text(value, encoding='utf-8'):
    return source_path(value).read_text(encoding=encoding)

canonical_source_path = source_path
canonical_source_text = source_text

def provenance(value):
    key = _key(value)
    payload = source_path(value)
    legacy = PROOF / key
    return {'legacy': str(legacy), 'canonical': str(payload),
            'payload_sha256': hashlib.sha256(payload.read_bytes()).hexdigest(),
            'legacy_sha256': hashlib.sha256(legacy.read_bytes()).hexdigest(),
            'kind': 'python' if payload.suffix == '.py' else 'data'}

def check_output_arguments(argv):
    """Reject explicit output locations within specs; inputs remain unrestricted.

Defaults use the preserved legacy HERE, outside specs. This is a CLI guard,
not a sandbox against arbitrary subprocess/filesystem behavior.
"""
    specs = RUNNERS.parent.resolve()
    for i, item in enumerate(argv):
        option, equals, attached = item.partition('=')
        if option not in OUTPUT_OPTIONS:
            continue
        value = attached if equals else argv[i+1] if i+1 < len(argv) else None
        if value is None:
            continue  # The runner's own parser reports the missing value.
        destination = Path(value).expanduser().resolve()
        if destination == specs or specs in destination.parents:
            raise ValueError(f'Generated outputs must be outside specs: {destination}')

def exec_legacy(namespace, key):
    """Execute in an existing legacy module namespace (CLI or import)."""
    payload = _python_payload(key)
    data = payload.read_bytes()
    legacy = PROOF / key
    # Keep module identity/spec/package supplied by Python's original loader.
    namespace['__file__'] = str(legacy)
    namespace['__runner_source_path__'] = source_path
    namespace['__runner_source_text__'] = source_text
    namespace['__runner_source__'] = str(payload)
    namespace['__runner_source_sha256__'] = hashlib.sha256(data).hexdigest()
    if namespace.get('__name__') == '__main__':
        check_output_arguments(sys.argv[1:])
    exec(compile(data, str(payload), 'exec', dont_inherit=True), namespace)

def run(key, arguments):
    """Run the new CLI with the same logical argv/import directory as legacy."""
    _python_payload(key)
    legacy = PROOF / key
    previous_argv, previous_path = sys.argv, sys.path[:]
    previous_main = sys.modules.get('__main__')
    module = types.ModuleType('__main__')
    module.__dict__.update(__file__=str(legacy), __package__=None,
                           __spec__=None, __cached__=None)
    try:
        sys.argv = [str(legacy), *arguments]
        sys.path.insert(0, str(legacy.parent))
        sys.modules['__main__'] = module
        exec_legacy(module.__dict__, key)
    finally:
        sys.argv = previous_argv
        sys.path[:] = previous_path
        if previous_main is None:
            sys.modules.pop('__main__', None)
        else:
            sys.modules['__main__'] = previous_main
