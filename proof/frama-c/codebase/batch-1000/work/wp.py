"""wp.py FILE[,FILE..] [FUNCTIONS|all] [prover s] [limit s]: annotate, then one WP process per function (RTE, initialization,
termination), JOBS at a time. env: MODEL, WPX, SMOKE=1, JOBS(4), INC, Q=1 (only open goals)"""
import json, os, re, shlex, subprocess, sys, tempfile, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import ann
S = ann.S; P = json.load(open(S/'profiles.json')); CC = '@ROOT@'
def cmd(file, inc=None, wp=True):
    p = P[file]; V = S/'view'
    fl = [x.replace('-Iproof/', f'-I{CC}/proof/') for x in p['flags']]; fl = [x if '/proof/' in x else x.replace(CC, str(V/'CycloneTCP')) for x in fl]
    inc = (inc if inc is not None else p.get('inc') or os.environ.get('INC') or next((n for n in (file.replace('/', '__')[:-2] + '.h', file.split('/')[0] + '.h') if (S/'model'/n).exists()), '')).split()
    pre = ['-include', str(S/'model/no_dangling.h')] if wp else []
    cpp = shlex.join(['-D__GNUC__=14', *(['-DPROOF_WP'] if wp else []), *pre, *fl, '-include', str(V/'Common/error.h'), '-include', 'strings.h', *sum((['-include', str(S/'model'/x)] for x in inc), [])])
    return ['frama-c', '-machdep', p['machdep'], '-cpp-extra-args=' + cpp, file]
def funcs(file): return [i.split(':')[1] for i in P[file]['ids'] if i not in P[file].get('missing', [])]
def models():   # per-function memory model / options: "@@ model F Typed [options]" in the spec
    return {}
def prep(file):
    sp = S/'specs'/(file.replace('/', '__') + '.spec')
    if sp.exists(): (S/'view/CycloneTCP'/file).write_bytes(ann.annotate(file).encode('latin-1')); return dict(re.findall(r'^@@ model (\w+) (.*)$', sp.read_text(), re.M))
    return {}
def one(file, f, to, lim, smoke, mm, extra=()):
    o = (mm.get(f) or '').split(); model = os.environ.get('MODEL') or (o[0] if o else 'Typed+Cast'); opts = o[1:]
    out = Path(tempfile.mkdtemp(prefix=(os.environ.get('KIND') or ('smoke-' if smoke else 'wp-')) + f + '-', dir=S/'runs')); a = cmd(file)
    argv = a[:3] + ['-wp-why3-config', str(S/'why3.conf')] + a[3:] + ['-then', '-wp', '-wp-rte', '-wp-fct', f, '-rte-initialized', f, '-warn-invalid-pointer', *(['-wp-cache', 'none'] if os.environ.get('FINAL') else ['-wp-cache', 'update', '-wp-cache-dir', str(S/'cache')]), *([] if 'nosplit' in opts else ['-wp-split']), '-wp-par', os.environ.get('PAR', '1'), '-wp-timeout', to, '-wp-prover', 'alt-ergo,z3,cvc5', '-wp-model', model, *([] if '-wp-let' in opts else [*([] if os.environ.get('LET') else ['-wp-no-let'])]), *[x for x in opts if x not in ('-wp-let', 'nosplit')], *(['-wp-smoke-tests', '-wp-smoke-timeout', '3', '-wp-prop=-@rte,-@initialization,-@mem_access,-@pointer_value,-@invariant,-@requires,-@assigns,-@variant,-@ensures'] if smoke == 'only' else ['-wp-smoke-tests', '-wp-smoke-timeout', '3'] if smoke else []), *shlex.split(os.environ.get('WPX', '')), *extra, '-wp-report-json', str(out/'wp.json'), '-then', '-report', '-report-csv', str(out/'props.tsv')]
    (out/'src.sha').write_text(__import__('hashlib').sha256((S/'view/CycloneTCP'/file).read_bytes()).hexdigest()); (out/'argv.json').write_text(json.dumps({'argv': argv, 'file': file, 'fct': f, 'model': model})); t0 = time.time()
    with (out/'log').open('w') as h:
        try: code = subprocess.run(argv, cwd=S/'view/CycloneTCP', stdout=h, stderr=subprocess.STDOUT, timeout=lim).returncode
        except subprocess.TimeoutExpired: code = 'limit'
    log = (out/'log').read_text(errors='replace'); r = []
    inv = sorted(set(re.findall(r'(?:neither code nor (?:specification|explicit \w+)|No code nor[^,]*)[^,]*?function\s+(\w+)', log, re.I)))
    if inv: r.append('     default spec: ' + ' '.join(inv))
    for l in dict.fromkeys(log.splitlines()):
        if re.search(r'Missing .calls.|unknown function|Missing decreases|user error|fatal|syntax error|unbound|No definition for|Failed smoke|Doomed|Smoke Test', l, re.I) and 'treated as' not in l: r.append('     ' + l[:170])
    if code not in (0, 'limit'): r += ['     | ' + l[:200] for l in log.splitlines()[-7:]]
    n = k = 0
    if (out/'wp.json').exists():
        g = json.loads((out/'wp.json').read_text()); n = len(g); k = sum(bool(x['passed']) for x in g)
        for x in [x for x in g if not x['passed']][:int(os.environ.get('MAXO', '16'))]: r.append(f"       {x['goal'].split(f + '_')[-1]} line {x.get('line')} {x.get('verdict')}")
    ok = n and n == k and code == 0
    return f, ok, f"  {f} {k}/{n} {'OK' if ok else 'exit ' + str(code)} {time.time()-t0:.0f}s {out.name}", r
def main():
    files = sys.argv[1].split(','); fs = sys.argv[2] if len(sys.argv) > 2 else 'all'
    to = sys.argv[3] if len(sys.argv) > 3 else '2'; lim = int(sys.argv[4]) if len(sys.argv) > 4 else 55; smoke = os.environ.get('SMOKE'); t0 = time.time()
    jobs = [(x, f, to, lim, smoke, mm) for x in files for mm in [prep(x)] for f in (funcs(x) if fs == 'all' else [g for g in fs.split(',') if g in funcs(x)])]
    good = 0
    with ThreadPoolExecutor(int(os.environ.get('JOBS', '4'))) as p:
        for f, ok, head, r in p.map(lambda j: one(*j), jobs):
            good += bool(ok)
            if not ok or r or not os.environ.get('Q'): print('\n'.join([head] + r), flush=True)
    print(f'== {sys.argv[1]} {good}/{len(jobs)} functions complete, {time.time()-t0:.0f}s')
if __name__ == '__main__': main()
