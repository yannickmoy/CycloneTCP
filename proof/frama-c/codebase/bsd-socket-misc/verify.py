#!/usr/bin/env python3
"""Final LEANin runs for core/bsd_socket_misc.c through the checked ACSL importer.

Prepares one checked source view, then runs fresh, independent processes into --out,
one per memory model (bytes, typed) in each mode:
  wp-<model>/      WP only, from source (no Eva in the process)
  eva-wp-<model>/  Eva on contexts/bsd_socket_misc.c, then WP in the same process
  lemmas/          proof of the arithmetic lemmas the function proofs rely on
and writes gui/<mode>-<function>.json for LEANin/scripts/gui.py.
"""
import argparse, hashlib, json, os, re, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROOF = HERE.parents[1]
ROOT = PROOF.parents[1]
BYTES = ['socketCmsgFirstHdr', 'socketCmsgNextHdr']
TYPED = ['socketFdZero', 'socketFdSet', 'socketFdClr', 'socketFdIsSet',
         'socketSetErrnoCode', 'socketTranslateErrorCode']
ALL = BYTES + TYPED
# One process per memory model: WP 33 aborts when a second model is used in the
# same process ("Duplicate definition (MemMemory.ADDR_BUILTIN:shift_sint8)").
MODELS = {'Bytes': BYTES, 'Typed': TYPED}


def wp(names, model, tag, why3, timeout, out):
    return ['-then', '-wp', '-wp-rte', '-wp-fct', ','.join(names),
            '-rte-initialized', ','.join(names), '-warn-invalid-pointer',
            '-wp-split', '-wp-cache', 'none', '-wp-par', '2', '-wp-timeout', str(timeout),
            '-wp-prover', 'tip,alt-ergo,z3,cvc5', '-wp-script', 'dry',
            '-wp-session', str(out / ('session-' + tag)),
            '-wp-why3-config', str(why3), '-wp-model', model,
            '-wp-report-json', str(out / ('wp-' + tag + '.json'))]


def analysis(mode, model, why3, timeout, out, only=None):
    args = ['-then', '-acsl-import', str(HERE / 'mask_lemmas.acsl')]
    if mode == 'eva-wp':
        names = ','.join(ALL)
        args += ['-main', 'bsdSocketMiscEntry',
                 '-then', '-rte', '-rte-select', names, '-rte-initialized', names, '-warn-invalid-pointer',
                 '-then', '-no-rte', '-eva', '-eva-precision', '4', '-eva-min-loop-unroll', '42',
                 '-eva-no-skip-stdlib-specs', '-eva-no-remove-redundant-alarms',
                 '-then', '-no-eva']
        if not only:
            args += ['-report', '-report-csv', str(out / 'eva.tsv'), '-then', '-no-report']
    if only:
        return args + wp([only], 'Bytes' if only in BYTES else 'Typed', 'gui', why3, timeout, out)
    args += wp(MODELS[model], model, 'session', why3, timeout, out)
    return args + ['-then', '-no-wp', '-report', '-report-csv', str(out / 'properties.tsv')]


def lemmas(why3, timeout, out):
    """-wp-fct leaves lemmas out, yet function proofs assume them: prove them here."""
    return ['-then', '-acsl-import', str(HERE / 'mask_lemmas.acsl'), '-then', '-wp',
            '-wp-prop', 'cmsg_mask_aligned,cmsg_mask_slack', '-wp-model', 'Bytes', '-wp-cache', 'none',
            '-wp-par', '2', '-wp-timeout', str(timeout), '-wp-prover', 'tip,alt-ergo,z3,cvc5',
            '-wp-script', 'dry', '-wp-session', str(out / 'session'), '-wp-why3-config', str(why3),
            '-wp-report-json', str(out / 'wp-session.json')]


def typedefs(text):
    """Simple typedef map from the full normalized C (libc included)."""
    table = {}
    for m in re.finditer(r'^typedef\s+([\w\s]+?)\s+(\w+)\s*;', text, re.M):
        if m[1] != m[2]: table[m[2]] = ' '.join(m[1].split())
    return table


def expand(M, text, table):
    """Expand typedef names to a fixed point, inside ACSL comments only."""
    name = re.compile(r'(?<![\w.>])(' + '|'.join(sorted(map(re.escape, table), key=len, reverse=True)) + r')\b')
    out = []; last = 0
    for start, end, raw in M.comments(text):
        for _ in range(20):
            new = name.sub(lambda m: table[m[1]], raw)
            if new == raw: break
            raw = new
        out += [text[last:start], raw]; last = end
    return ''.join(out) + text[last:]


def prepare(out, cpp):
    """Catalog check, materialization, stripping and import by the project tool.

    The tool's last step compares ACSL spelling. Frama-C 33 prints imported types
    with typedefs expanded, so the same strict comparison is repeated here after
    expanding typedefs on both sides. C bodies must already be identical; any
    other difference aborts.
    """
    prep = out / 'prepare'
    cmd = [sys.executable, str(PROOF / 'specs/tools/import_contracts.py'), 'run',
           '--source', str(ROOT / 'core/bsd_socket_misc.c'), '--out', str(prep),
           '--frontend-arg=-machdep', '--frontend-arg=x86_64', '--frontend-arg=-cpp-extra-args=' + cpp,
           '--frontend-arg=' + str(PROOF / 'codebase/contexts/bsd_socket_misc.c'), '--', '-no-wp']
    done = subprocess.run(cmd, cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    (out / 'prepare.log').write_text(done.stdout)
    if done.returncode and 'Imported attachment/normalized AST mismatch: contracts, globals' not in done.stdout:
        raise SystemExit('preparation failed: ' + done.stdout[-600:])
    sys.path.insert(0, str(PROOF / 'specs/tools'))
    import import_contracts as M, body_annotations as B
    table = typedefs(M.read(prep / 'normalized.c'))
    before = expand(M, M.read(prep / 'normalized-labeled-project.c'), table)
    after = expand(M, M.read(prep / 'effective-imported-project.c'), table)
    result = B.check_equivalent(M.annotation_api(), before, after)     # raises on any difference
    (out / 'consumption.json').write_text(json.dumps(dict(result, modulo='typedef expansion inside ACSL',
        typedefs=len(table), tool_exit=done.returncode), indent=1) + '\n')
    argv = json.loads((prep / 'check-imported-attachments.argv.json').read_text())
    return argv['argv'][:argv['argv'].index('-then')], argv['cwd']


def snapshot():
    files = [ROOT / 'core/bsd_socket_misc.c', ROOT / 'core/bsd_socket.h', ROOT / 'core/bsd_socket_misc.h',
             PROOF / 'specs/contracts/catalog.json', PROOF / 'codebase/contexts/bsd_socket_misc.c',
             PROOF / 'specs/contracts/CycloneTCP/core/bsd_socket_misc.c.acsl.in',
             PROOF / 'specs/contracts/CycloneTCP/core/bsd_socket.h.acsl.in',
             HERE / 'mask_lemmas.acsl', HERE / 'verify.py', HERE / 'specs_source.py']
    return {str(f.relative_to(ROOT)): hashlib.sha256(f.read_bytes()).hexdigest() for f in files}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--out', type=Path, required=True)
    ap.add_argument('--timeout', type=int, default=10)
    a = ap.parse_args()
    out = a.out.resolve(); out.mkdir(parents=True)
    os.environ['PATH'] = f"{ROOT.parents[1] / '.proof-tools/bin'}:" + os.environ['PATH']
    why3 = out / 'why3.conf'; why3.write_text('[main]\nmagic = 14\n')
    (out / 'provers.log').write_bytes(subprocess.run(['why3', 'config', 'detect', '-C', str(why3)],
                                                     stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=True).stdout)
    gcc = subprocess.check_output(['gcc', '-dumpversion'], text=True).split('.')[0]
    # ../Common is relative on purpose: it resolves inside the checked source
    # view even when the sibling repositories are symlinks.
    cpp = (f'-include {PROOF}/models/string-no-non-escaping/string.h -D__GNUC__={gcc} -U__linux__ -U__FreeBSD__ '
           f'-I../Common -I{ROOT} -I{PROOF}/core/config -I{PROOF}/config -include ../Common/error.h -include strings.h')
    before = snapshot()
    front, cwd = prepare(out, cpp)
    status = {}
    (out / 'gui').mkdir()
    dest = out / 'lemmas'; dest.mkdir()
    full = front + lemmas(why3, a.timeout, dest)
    (dest / 'command.json').write_text(json.dumps({'argv': full, 'cwd': cwd}, indent=1) + '\n')
    with (dest / 'analysis.log').open('w') as log:
        status['lemmas'] = subprocess.run(full, cwd=cwd, stdout=log, stderr=subprocess.STDOUT).returncode
    for mode in ('wp', 'eva-wp'):
        runs = {}
        for model in MODELS:
            dest = out / f'{mode}-{model.lower()}'; dest.mkdir()
            full = front + analysis(mode, model, why3, a.timeout, dest)
            (dest / 'command.json').write_text(json.dumps({'argv': full, 'cwd': cwd}, indent=1) + '\n')
            runs[dest.name] = subprocess.Popen(full, cwd=cwd, stdout=(dest / 'analysis.log').open('w'),
                                               stderr=subprocess.STDOUT)
        for name in ALL:                            # one GUI replay per function and mode
            argv = front + analysis(mode, None, why3, a.timeout, out / 'gui', only=name)
            (out / 'gui' / f'{mode}-{name}.json').write_text(json.dumps({'argv': argv, 'cwd': cwd}, indent=1) + '\n')
        status.update({m: p.wait() for m, p in runs.items()})
    after = snapshot()
    (out / 'inputs.json').write_text(json.dumps({'before': before, 'after': after, 'stable': before == after,
                                                'exit': status}, indent=1) + '\n')
    print(status, 'inputs stable:', before == after)
    return any(status.values()) or before != after


if __name__ == '__main__':
    sys.exit(main())
