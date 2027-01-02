"""eva.py FILE [precision] [limit] [FUNCTIONS]: Eva on FILE with ctx/<file>.c (entry: eva_main), all functions of FILE instrumented.
Prints open properties of the file's functions and functions never reached. env: EVAX"""
import csv, json, os, shlex, subprocess, sys, tempfile, time
from pathlib import Path
import wp
S = wp.S
def opens(tsv, names):
    return [r for r in csv.reader(open(tsv, errors='replace'), delimiter='\t') if len(r) > 6 and r[3] in names]
def main():
    file = sys.argv[1]; prec = sys.argv[2] if len(sys.argv) > 2 else '2'; lim = int(sys.argv[3]) if len(sys.argv) > 3 else 100
    names = sys.argv[4].split(',') if len(sys.argv) > 4 else wp.funcs(file); wp.prep(file); nm = ','.join(names)
    out = Path(tempfile.mkdtemp(prefix=f'eva-{Path(file).stem}-', dir=S/'runs')); ctx = S/'ctx'/(file.replace('/', '__'))
    a = wp.cmd(file, wp=False); ct = ctx.read_text() + ''.join(Path(q).read_text() for q in __import__('re').findall(r'#include "(/[^"]*/ctx/[^"]+)"', ctx.read_text())); lk = __import__('re').findall(r'// LINK: (.*)', ct)
    lk = [x for x in (lk[0].split() if lk else []) if x != file]; drv = file.startswith('drivers/'); argv = (a[:-1] if drv else a) + lk + [str(ctx), *(['-absolute-valid-range', (__import__('re').findall(r'// RANGE: (\S+)', ct) or ['0x10000000-0xFFFFFFFF'])[0]] if drv else []), '-main', 'eva_main', '-then', '-rte', '-rte-select', nm, '-rte-initialized', nm, '-warn-invalid-pointer', '-then', '-no-rte', '-eva', '-eva-precision', prec, '-eva-no-remove-redundant-alarms', *shlex.split(' '.join(__import__('re').findall(r'// EVAX: (.*)', ct)) + ' ' + os.environ.get('EVAX', '')), '-then', '-report', '-report-csv', str(out/'props.tsv')]
    (out/'src.sha').write_text(__import__('hashlib').sha256((S/'view/CycloneTCP'/file).read_bytes()).hexdigest()); (out/'argv.json').write_text(json.dumps({'argv': argv, 'file': file, 'fct': nm, 'ctx': ct})); t0 = time.time()
    with (out/'log').open('w') as h:
        try: code = subprocess.run(argv, cwd=S/'view/CycloneTCP', stdout=h, stderr=subprocess.STDOUT, timeout=lim).returncode
        except subprocess.TimeoutExpired: code = 'limit'
    log = (out/'log').read_text(errors='replace'); print(f'== eva {file} exit {code} {time.time()-t0:.0f}s {out.name}')
    if code: print('\n'.join(log.splitlines()[-8:])); return
    rows = opens(out/'props.tsv', names); bad = [r for r in rows if r[5] not in ('Valid', 'Considered valid')]
    dead = sorted({r[3] for r in rows if r[5] == 'Dead'} - {r[3] for r in rows if r[5] in ('Valid', 'Unknown')})
    print(f'  {len(rows)-len(bad)}/{len(rows)} valid; functions never reached: {dead}')
    dd = __import__('collections').Counter(r[3] for r in rows if r[5] == 'Dead')
    if dd: print('   DEAD (never exercised by this context):', dict(dd))
    for r in [r for r in bad if r[5] != 'Dead'][:int(os.environ.get('MAXO', '40'))]: print('   ', r[2], r[3], r[4], r[5], r[6][:100])
    gs = sorted(set(__import__('re').findall(r'specification for function (\w+), generating default', log)))
    if gs: print('   GUESSED contracts:', *gs)
    for l in log.splitlines():
        if 'statements reached' in l: print('  ', l.strip())
if __name__ == '__main__': main()
