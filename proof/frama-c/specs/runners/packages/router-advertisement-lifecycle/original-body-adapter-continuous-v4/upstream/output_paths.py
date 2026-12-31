"""Pure argument checks for the external-contract runner's isolated outputs.

``rewrite(analysis, out, specs)`` resolves known output arguments inside the
fresh run directory. ``validate(frontend, out, specs)`` rejects output/state
arguments in frontend options. Both accept split and equals forms, return a
new list, and perform no writes. The caller must exclusively create a fresh
run directory, call these before launching any process, and pin the resulting
argv. This is not a filesystem sandbox or a complete arbitrary-plugin option
parser. In particular custom preprocessors, plugin code and environment output
settings require separate controls. Never infer input or proof validity here.
"""
from pathlib import Path
import re

# Frama-C 33.0 (Arsenic) kernel/WP/Eva/Report help. Inputs such as -wp-report (templates),
# -wp-driver and -wp-why3-config deliberately do NOT occur in this set.
PATH_OPTIONS = frozenset({
    '-ocode', '-time', '-audit-prepare', '-journal-name',
    '-cache', '-state', '-session', '-config',
    '-wp-session', '-wp-out', '-wp-cache-dir', '-wp-report-json',
    '-wp-deprecated-report-json', '-wp-report-basename',
    '-report-csv', '-report-output', '-report-output-errors',
    '-report-output-reviews', '-report-output-unclassified',
    '-eva-traces-dot', '-eva-flamegraph', '-eva-report-red-statuses',
    '-eva-statistics-file',
})
# A saved state or argument file can bypass fresh-source/argument validation.
FORBIDDEN = frozenset({'-load', '-save', '-commands-file'})
FRONTEND_FORBIDDEN = frozenset({
    '-wp', '-eva', '-then', '-then-on', '-then-last', '-then-replace',
    '-config', '-remove-unused-specified-functions',
})
RESERVED = frozenset({
    'source-view', 'resolved', 'normalized.c', 'run.json',
    'inputs-before.json', 'inputs-after.json',
    'runtime-before.json', 'runtime-after.json',
    'analysis-inputs-before.json', 'analysis-inputs-after.json',
    'normalize.log', 'normalize.argv.json', 'normalize.status.json',
    'analysis.log', 'analysis.argv.json', 'analysis.status.json',
    'normalized-project.c', 'stripped-project.c', 'normalize-audit.json',
    'project-audit.json', 'stripped-audit.json', 'analysis-audit.json',
    'normalize-project.log', 'normalize-project.argv.json', 'normalize-project.status.json',
    'check-stripped.log', 'check-stripped.argv.json', 'check-stripped.status.json',
})
_LOG = re.compile(r'-[A-Za-z][A-Za-z0-9-]*-log\Z')
_SESSION = re.compile(r'-[A-Za-z][A-Za-z0-9-]*-session\Z')
_LOG_KEYS = re.compile(r'[adefipruw]*\Z')


def _roots(out, specs):
    root = Path(out).resolve()
    canonical = Path(specs).resolve()
    if root == canonical or canonical in root.parents:
        raise ValueError('Run output must be outside specs: ' + str(root))
    return root, canonical


def _path(value, flag, root, specs):
    if not value or value.startswith('-'):
        raise ValueError('Missing or unsupported output path for ' + flag)
    requested = Path(value)
    candidate = requested if requested.is_absolute() else root / requested
    resolved = candidate.resolve()
    if resolved == specs or specs in resolved.parents:
        raise ValueError('Output points into specs: ' + str(candidate))
    if root not in resolved.parents:
        raise ValueError('Output must be below the fresh run directory: ' + str(candidate))
    if resolved.relative_to(root).parts[0] in RESERVED:
        raise ValueError('Output collides with runner input/provenance: ' + str(candidate))
    if candidate.exists() or candidate.is_symlink():
        raise ValueError('Output already exists: ' + str(candidate))
    if flag == '-wp-report-basename' and any(resolved.parent.glob(resolved.name + '.*')):
        raise ValueError('Report basename would reuse existing output: ' + str(candidate))
    return str(resolved)


def _rewrite(args, out, specs, frontend):
    root, canonical = _roots(out, specs)
    args = list(args)
    result = []
    i = 0
    while i < len(args):
        token = args[i]
        flag, equal, value = token.partition('=')
        output = flag in PATH_OPTIONS or bool(_SESSION.fullmatch(flag))
        log = bool(_LOG.fullmatch(flag))
        if flag in FORBIDDEN:
            raise ValueError('Fresh analysis forbids saved-state/indirect arguments: ' + flag)
        if frontend and (output or log or flag in FRONTEND_FORBIDDEN):
            raise ValueError('Output/state/analysis option is not a frontend argument: ' + flag)
        if not (output or log):
            result.append(token)
            i += 1
            continue
        if not equal:
            i += 1
            if i == len(args) or args[i].startswith('-'):
                raise ValueError('Missing output value for ' + flag)
            value = args[i]
        if log:
            pieces = []
            for item in value.split(','):
                keys, sep, filename = item.partition(':')
                if not sep or not _LOG_KEYS.fullmatch(keys):
                    raise ValueError('Unsupported log destination syntax: ' + item)
                pieces.append(keys + ':' + _path(filename, flag, root, canonical))
            mapped = ','.join(pieces)
        else:
            mapped = _path(value, flag, root, canonical)
        # Preserve argument ordering and split/equals spelling.
        result.extend([flag + '=' + mapped] if equal else [flag, mapped])
        i += 1
    return result


def rewrite(args, out, specs):
    """Return analysis argv with output paths confined to unused paths in out."""
    return _rewrite(args, out, specs, frontend=False)


def validate(args, out, specs, *, frontend=True):
    """Validate frontend argv (default), or rewrite analysis with frontend=False."""
    return _rewrite(args, out, specs, frontend=frontend)
