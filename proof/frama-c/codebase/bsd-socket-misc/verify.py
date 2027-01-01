#!/usr/bin/env python3
"""Final LEANin runs for core/bsd_socket_misc.c through the checked ACSL importer.

Runs two fresh, independent processes in parallel into --out:
  wp/      WP only, from source (no Eva in the process)
  eva-wp/  Eva on contexts/bsd_socket_misc.c, then WP in the same process
and writes gui/<mode>-<function>.json for LEANin/scripts/gui.py.
"""
import argparse, json, os, shutil, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROOF = HERE.parents[1]
ROOT = PROOF.parents[1]
BYTES = ['socketCmsgFirstHdr', 'socketCmsgNextHdr']
TYPED = ['socketFdZero', 'socketFdSet', 'socketFdClr', 'socketFdIsSet',
         'socketSetErrnoCode', 'socketTranslateErrorCode']
ALL = BYTES + TYPED


def wp(names, model, tag, why3, timeout):
    return ['-then', '-wp', '-wp-rte', '-wp-fct', ','.join(names),
            '-rte-initialized', ','.join(names), '-warn-invalid-pointer',
            '-wp-split', '-wp-cache', 'none', '-wp-par', '2', '-wp-timeout', str(timeout),
            '-wp-prover', 'tip,alt-ergo,z3,cvc5', '-wp-script', 'dry',
            '-wp-session', 'session-' + tag,
            '-wp-why3-config', str(why3), '-wp-model', model,
            '-wp-report-json', 'wp-' + tag + '.json']


def analysis(mode, why3, timeout):
    args = ['-acsl-import', str(HERE / 'mask_lemmas.acsl')]
    if mode == 'eva-wp':
        names = ','.join(ALL)
        args += ['-main', 'bsdSocketMiscEntry',
                 '-then', '-rte', '-rte-select', names, '-rte-initialized', names, '-warn-invalid-pointer',
                 '-then', '-no-rte', '-eva', '-eva-precision', '4', '-eva-min-loop-unroll', '42',
                 '-eva-no-skip-stdlib-specs', '-eva-no-remove-redundant-alarms',
                 '-then', '-no-eva', '-report', '-report-csv', 'eva.tsv', '-then', '-no-report']
    args += wp(BYTES, 'Bytes', 'bytes', why3, timeout)
    args += wp(TYPED, 'Typed', 'typed', why3, timeout)
    return args + ['-then', '-no-wp', '-report', '-report-csv', 'properties.tsv']


def gui(out, mode, why3, timeout):
    """Same frontend, imported contracts and Eva stage; WP narrowed to one function."""
    saved = json.loads((out / mode / 'run.json').read_text())['analysis']
    for name in ALL:
        argv = []; skip = False
        for a in saved[:saved.index('-wp')]:       # everything before the first WP stage
            if skip: skip = False; continue
            if a in ('-audit-prepare', '-report-csv', '-cache', '-state'): skip = True; continue
            if a in ('-report', '-no-report'): continue
            argv.append(a)
        argv.pop()                                  # dangling -then
        model = 'Bytes' if name in BYTES else 'Typed'
        argv += wp([name], model, 'gui', why3, timeout)
        (out / 'gui').mkdir(exist_ok=True)
        (out / 'gui' / f'{mode}-{name}.json').write_text(json.dumps(
            {'argv': argv, 'cwd': str(out / mode / 'source-view/CycloneTCP')}, indent=1) + '\n')


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--out', type=Path, required=True)
    ap.add_argument('--timeout', type=int, default=10)
    a = ap.parse_args()
    out = a.out.resolve(); out.mkdir(parents=True)
    tools = ROOT.resolve().parents[1] / '.proof-tools/bin'
    os.environ['PATH'] = f'{tools}:' + os.environ['PATH']
    why3 = out / 'why3.conf'; why3.write_text('[main]\nmagic = 14\n')
    (out / 'provers.log').write_bytes(subprocess.run(['why3', 'config', 'detect', '-C', str(why3)],
                                                     stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=True).stdout)
    gcc = subprocess.check_output(['gcc', '-dumpversion'], text=True).split('.')[0]
    base = ROOT.parent
    cpp = (f'-D__GNUC__={gcc} -U__linux__ -U__FreeBSD__ -I{base}/Common -I{ROOT} '
           f'-I{PROOF}/core/config -I{PROOF}/config -include {base}/Common/error.h -include strings.h')
    runs = {}
    for mode in ('wp', 'eva-wp'):
        cmd = [sys.executable, str(PROOF / 'specs/tools/import_contracts.py'), 'run',
               '--source', str(ROOT / 'core/bsd_socket_misc.c'), '--out', str(out / mode),
               '--frontend-arg=-machdep', '--frontend-arg=x86_64', '--frontend-arg=-cpp-extra-args=' + cpp,
               '--frontend-arg=' + str(PROOF / 'codebase/contexts/bsd_socket_misc.c'),
               '--', *analysis(mode, why3, a.timeout)]
        (out / f'{mode}.argv.json').write_text(json.dumps(cmd, indent=1))
        runs[mode] = subprocess.Popen(cmd, cwd=ROOT, stdout=(out / f'{mode}.log').open('w'), stderr=subprocess.STDOUT)
    status = {m: p.wait() for m, p in runs.items()}
    print(status)
    for mode, code in status.items():
        if code == 0: gui(out, mode, why3, a.timeout)
    return any(status.values())


if __name__ == '__main__':
    sys.exit(main())
