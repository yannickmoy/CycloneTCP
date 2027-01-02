"""Per-function results for all 92 LLDP functions, from the runs made on the current text.
  tally_all.py OUT.json    -> [file, function, properties, WP alone, WP or Eva, open clauses]"""
import json, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
S = Path(os.environ['LLDP_WORK'])
def defs(f): return re.findall(r'^\w[\w \*]*?\b(\w+)\([^;{]*\)\s*\{', re.sub(r'/\*.*?\*/|//[^\n]*', '', (S / 'lview/CycloneTCP' / f).read_text(), flags=re.S), re.M)
def one(job):
    f, cppx = job; names = [n for n in defs(f) if n not in ('if', 'while', 'for', 'switch') and not (cppx and n == 'lldpGetParamName')]   # identical in both builds
    r = subprocess.run([sys.executable, str(Path(__file__).resolve().parent / 'tallyf.py'), f] + names, env=dict(os.environ, CPPX=cppx), capture_output=True, text=True)
    out = []
    for line in r.stdout.split('\n'):
        m = re.match(r'(\w+): (\d+) properties, WP (\d+), union (\d+)', line)
        if m: out.append(dict(file=f, build='verbose' if cppx else 'default', function=m[1], properties=int(m[2]), wp=int(m[3]), wp_or_eva=int(m[4]), open=[]))
        elif line.strip() and out: out[-1]['open'].append(line.strip())
    return out if not r.returncode else [dict(file=f, error=r.stderr[-300:])]
jobs = [(f'lldp/lldp_{k}.c', '') for k in ('mgmt', 'tlv', 'ext_dot1', 'ext_dot3', 'ext_med', 'debug', 'procedures')] + [('lldp/lldp_debug.c', ' -DLLDP_TRACE_LEVEL=6 -DLLDP_VERBOSE_MODEL')]
with ThreadPoolExecutor(4) as ex: rows = [r for rs in ex.map(one, jobs) for r in rs]
Path(sys.argv[1]).write_text(json.dumps(rows, indent=1))
for j in jobs:
    mine = [r for r in rows if r['file'] == j[0] and r.get('build') == ('verbose' if j[1] else 'default')]
    print(j[0], mine[0].get('build') if mine else '', len(mine), 'functions', sum(r['properties'] for r in mine), 'properties, WP', sum(r['wp'] for r in mine), 'WP+Eva', sum(r['wp_or_eva'] for r in mine), 'complete', sum(r['properties'] == r['wp_or_eva'] > 0 for r in mine))
for r in rows:
    if 'error' in r: print(r)
