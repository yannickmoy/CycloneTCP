"""Fast LLDP runs on the development view. Every run gets a fresh directory; nothing is deleted.

  lrun.py wp  FILE FUNCTION [timeout] [limit]
  lrun.py eva FILE CONTEXT ENTRY FUNCTIONS [precision] [unroll] [limit]
"""
import csv, json, os, re, subprocess, sys, tempfile, time
from pathlib import Path

S = Path(os.environ['LLDP_WORK'])
PROOF = S / 'ws/CycloneTCP/proof/frama-c'
VIEW = S / 'lview/CycloneTCP'
gcc = subprocess.check_output(['gcc', '-dumpversion'], text=True).split('.')[0]
CPP = (f'-D__GNUC__={gcc} -U__linux__ -U__FreeBSD__ -DLLDP_SUPPORT=ENABLED -I{S}/lview/Common -I. '
       f'-I{PROOF}/core/config -I{PROOF}/config -include {S}/lview/Common/error.h -include strings.h '
       f'-include string.h -include {S}/lview/model/mem_init.h' + os.environ.get('CPPX', ''))
ENV = dict(os.environ)
TLV = f' -include {S}/lview/model/tlv_contracts.h'
FRONT = ['frama-c', '-machdep', 'x86_64', '-cpp-extra-args=' + CPP]


def run(argv, out, limit):
    if not any(x == 'lldp/lldp_tlv.c' for x in argv):   # other files see the TLV contracts on declarations
        argv = [x + TLV if x.startswith('-cpp-extra-args=') else x for x in argv]
    if any(x == 'lldp/lldp_procedures.c' for x in argv) or any('/proc.c' in x for x in argv):
        argv = [x + f' -include {S}/lview/model/callback/send_callback.h' if x.startswith('-cpp-extra-args=') else x for x in argv]
    import hashlib
    files = [VIEW / x for x in argv if x.endswith('.c') and x.startswith('lldp/')] + sorted((S / 'lview/model').glob('*.h')) + sorted((VIEW / 'lldp').glob('*.h'))
    if 'callback/send_callback' in ' '.join(argv): files.append(S / 'lview/model/callback/send_callback.h')
    (out / 'source.sha').write_text(hashlib.sha256(b''.join(f.read_bytes() for f in files)).hexdigest() + os.environ.get('CPPX', '').replace(' -DLLDP_BYTE_LAYOUT', ''))  # BUILD tag
    start = time.time()
    with (out / 'log').open('w') as log:
        try:
            code = subprocess.run(argv, cwd=VIEW, env=ENV, stdout=log, stderr=subprocess.STDOUT, timeout=limit).returncode
        except subprocess.TimeoutExpired:
            code = 'limit'
    invented = sorted(set(re.findall(r'(?:code nor specification|code nor explicit (?:assigns|spec\w*))[^,]*?function\s+(\w+)', (out / 'log').read_text())))
    if invented: print('!! DEFAULT SPEC USED FOR:', ', '.join(invented))
    return f'exit {code} {time.time() - start:.0f}s {out}'


def opens(path, names):
    for r in csv.reader(path.open(), delimiter='\t'):
        if len(r) > 6 and r[3] in names and r[5] not in ('Valid', 'Considered valid', 'Dead'):
            print('  ', r[2], r[3], r[4], r[5], r[6][:110])


def main():
    mode, a = sys.argv[1], sys.argv[2:]
    (S / 'runs').mkdir(exist_ok=True)
    if mode == 'wp':
        fn = a[1]; out = Path(tempfile.mkdtemp(prefix=f'wp-{fn}-', dir=S / 'runs')); (out / 'model').write_text(os.environ.get('MODEL', 'Typed+Cast'))
        # libc's non_escaping makes WP 33 inconsistent after memcmp: see no_dangling.h; Eva keeps the full contract
        front = [x.replace('-cpp-extra-args=', f'-cpp-extra-args=-include {S}/lview/model/wp/no_dangling.h ', 1) for x in FRONT]   # first: before string.h
        (out / 'nodangling-first').write_text('')
        if '-wp-smoke-tests' in os.environ.get('WPX', ''): (out / 'smoke').write_text('')
        status = run(front + ['-wp-why3-config', str(S / 'why3.conf'), a[0], '-then', '-wp', '-wp-rte', '-wp-fct', fn,
                     '-rte-initialized', fn, '-warn-invalid-pointer', '-wp-cache', 'none', *os.environ.get('WPX', '').split(), '-wp-par', '2',
                     '-wp-timeout', a[2] if len(a) > 2 else '3', '-wp-prover', 'alt-ergo,z3,cvc5',
                     '-wp-model', os.environ.get('MODEL', 'Typed+Cast'), *(['-wp-prop=' + os.environ['PROPS']] + ([] if os.environ.get('NOSPLIT') else ['-wp-split']) if os.environ.get('PROPS') else []), '-wp-report-json', str(out / 'wp.json'), '-then', '-report', '-report-csv', str(out / 'props.tsv')], out, int(a[3]) if len(a) > 3 else 100)
        print('==', fn, status)
        if (out / 'wp.json').exists():
            goals = json.loads((out / 'wp.json').read_text())
            print('  ', sum(bool(g['passed']) for g in goals), '/', len(goals))
            for g in goals:
                if not g['passed']: print('    ', g['goal'].split(fn + '_')[-1], g['line'], g['verdict'])
    else:
        src, ctx, entry, names = a[:4]; out = Path(tempfile.mkdtemp(prefix=f'eva-{entry}-', dir=S / 'runs'))
        (out / 'ctx').write_text(ctx)
        status = run(FRONT + [src, str(S / 'lldp' / ctx), '-main', entry, '-then', '-rte', '-rte-select', names,
                     '-rte-initialized', names, '-warn-invalid-pointer', '-then', '-no-rte', '-eva',
                     '-eva-precision', a[4] if len(a) > 4 else '1', '-eva-no-remove-redundant-alarms',
                     *os.environ.get('EVAX', '').split(), '-eva-min-loop-unroll', a[5] if len(a) > 5 else '0',
                     '-then', '-report', '-report-csv', str(out / 'props.tsv')], out, int(a[6]) if len(a) > 6 else 100)
        print('== eva', entry, status)
        for line in (out / 'log').read_text().splitlines():
            if 'statements reached' in line or 'alarms generated' in line: print('  ', line.strip())
        if (out / 'props.tsv').exists(): opens(out / 'props.tsv', names.split(','))


if __name__ == '__main__': main()
