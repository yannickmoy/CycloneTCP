"""tally2.py [FILE...]: for each file, the newest complete Eva run of the current text, plus every WP run of the same text.
A function without any property counts as complete when Eva reached it. Writes runs/tally2.json."""
import csv, hashlib, json, sys, re, collections
from pathlib import Path
import wp
S = wp.S; P = json.load(open(S/'profiles.json'))
OK = ('Valid', 'Considered valid')
key = lambda r: (r[3], r[2], r[4], re.sub(r'\s+', ' ', r[6]))
def rows(d): return [r for r in csv.reader(open(d/'props.tsv', errors='replace'), delimiter='\t') if len(r) > 6]
def runs():
    by = collections.defaultdict(list)
    for d in (S/'runs').iterdir():
        if d.is_dir() and not d.name.startswith('smoke') and all((d/x).exists() for x in ('argv.json', 'props.tsv', 'src.sha')):
            i = json.loads((d/'argv.json').read_text()); by[i['file']].append((d.stat().st_mtime, d, i))
    return {k: sorted(v, key=lambda x: x[0]) for k, v in by.items()}
def main(files):
    R = {}; B = runs(); T = collections.Counter()
    for f in files:
        if 'ids' not in P[f]: R[f] = {'functions': P[f]['n'], 'blocked': 'no device headers'}; T['blocked'] += P[f]['n']; continue
        names = wp.funcs(f); v = S/'view/CycloneTCP'/f; cur = hashlib.sha256(v.read_bytes()).hexdigest() if v.exists() else ''
        cand = [(d, i) for _, d, i in B.get(f, []) if (d/'src.sha').read_text() == cur]
        ev = [d for d, i in cand if d.name.startswith('eva-') and not i.get('funcs')]
        E = [r for r in rows(ev[-1]) if r[3] in names] if ev else []; A = {key(r) for r in E}; e = A - {key(r) for r in E if r[5] not in OK}; adm = sum(r[4] == 'user hypothesis' for r in E); w = set(); dead = {r[3] for r in E if 'unreachable' in r[5].lower()}
        for d, i in cand:
            if d.name.startswith('wp-') and not (i.get('model') != 'Bytes' and (f.startswith('netbios/') or i['fct'] in ('papDumpPacket', 'chapDumpPacket'))):   # packet headers: only Bytes is exact
                M = [r for r in rows(d) if r[3] == i['fct']]; A |= {key(r) for r in M}   # a repeated row counts only if every occurrence is proved
                w |= {key(r) for r in M} - {key(r) for r in M if r[5] not in OK + ('Partially proven',)}
        o = collections.defaultdict(list)
        for k in sorted(A - e - w): o[k[0]].append(f'{k[1]}:{k[2]}')
        full = [n for n in names if n not in o] if ev else []
        wall = [n for n in names if any(k[0] == n for k in A) and all(k in w for k in A if k[0] == n)]
        R[f] = dict(functions=len(names), complete=len(full), properties=len(A), proved=len(A & (e | w)), eva=len(e), wp=len(w), wp_complete=len(wall), eva_run=ev[-1].name if ev else None, admitted=adm, open={k: v for k, v in o.items()}, complete_names=full)
        for k in ('functions', 'complete', 'properties', 'proved', 'eva', 'wp', 'wp_complete'): T[k] += R[f][k]
    json.dump(R, open(S/'runs/tally2.json', 'w'), indent=1)
    for f, r in R.items():
        if 'blocked' not in r and (r['complete'] < r['functions']): print(f"{f:40} fn {r['complete']}/{r['functions']}  props {r['proved']}/{r['properties']} wp {r['wp']}", '' if r['eva_run'] else 'NO CURRENT EVA RUN', dict((k, len(v)) for k, v in r['open'].items()) if len(r['open']) < 9 else '')
    print(dict(T))
main(sys.argv[1:] or list(P))
