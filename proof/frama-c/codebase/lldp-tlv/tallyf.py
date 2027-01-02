"""Merge WP and Eva property statuses of runs made on the current source text.
  tally.py FILE FUNCTION...      prints per function: total, WP alone, WP or Eva, and what stays open"""
import os, csv, glob, hashlib, sys
from pathlib import Path
S = Path(os.environ['LLDP_WORK']); VIEW = S / 'lview/CycloneTCP'
f = sys.argv[1]
files = [VIEW / f] + sorted((S / 'lview/model').glob('*.h')) + sorted((VIEW / 'lldp').glob('*.h'))
if sys.argv[1].endswith('lldp_procedures.c'): files = files + [S / 'lview/model/callback/send_callback.h']
now = hashlib.sha256(b''.join(x.read_bytes() for x in files)).hexdigest() + os.environ.get('CPPX', '')
def group(e):
    if 'next_low' in e: return 'low byte'          # even and odd cursors together
    if 'next_type' in e: return 'high byte'
    if e.split('/')[-1] in ('eva-ppvidEntry', 'eva-nameEntry', 'eva-protoEntry', 'eva-policyEntry', 'eva-placeEntry'): return 'linked'   # real TLV code instead of its contracts
    if 'dumpExact' in e: return 'exact'             # every element length, buffer of exactly that size
    if 'nextPlace' in e: return 'position'           # every cursor position on its own
    return 'main'
state = {}; eva = {}
MEMCMP = 'lldpDot1SetLocalProtocolId', 'lldpMgmtFindLocalMgmtAddr', 'lldpMgmtFindRemoteMgmtAddr', 'lldpRxProcessFrame'
ONLY = {'lldpGetNextTlv': ('Typed',), 'lldpMibConstrShutdownLldpdu': ('Typed', 'Bytes')}   # elsewhere Typed+Cast contradicts facts about these bytes
def unsound(d):   # WP runs whose hypotheses are contradictory (found by the contradiction checks), and the checks themselves
    if not d.name.startswith('wp-'): return False
    fn = d.name[3:].rsplit('-', 1)[0]; fn = next((x for x in (*MEMCMP, *ONLY) if d.name.startswith(f'wp-{x}-')), fn)
    if (d / 'smoke').exists() or ((d / 'wp.json').exists() and '_wp_smoke_' in (d / 'wp.json').read_text()): return True
    return (fn in MEMCMP and not (d / 'nodangling-first').exists()) or (fn in ONLY and (not (d / 'model').exists() or (d / 'model').read_text() not in ONLY[fn]))
lines = set()   # clauses located in the C file, from every run on this text
for d in map(Path, glob.glob(str(S / 'runs/*'))):
    sha, tsv = d / 'source.sha', d / 'props.tsv'
    if sha.exists() and tsv.exists() and sha.read_text() == now:
        lines |= {(r[3], int(r[2]), r[4], r[6]) for r in csv.reader(tsv.open(), delimiter='\t') if len(r) >= 7 and r[3] in sys.argv[2:] and r[1].endswith(Path(f).name)}
# Typed+Cast gives every bit-field and every uint16_t one cell, so WP facts about memory reached through a
# packed-structure pointer describe the wrong bytes (not part1: LldpMgmtAddrTlv1 has only byte fields). Such properties count only when Eva proves them.
import re
CAST = re.compile(r'\b(tlv|ext|header|orgDefTlv|part2)->')
if f.endswith('lldp_debug.c'): CAST = re.compile(r'\borgDefTlv->')   # there 'tlv' is LldpTlv itself, an ordinary structure, and LldpOrgDefTlv has only byte fields
if f.endswith('lldp_debug.c'): CAST = re.compile(r'(?!)')
if f.endswith('lldp_tlv.c'): CAST = re.compile(r'\b(header|orgDefTlv|part2)->')   # 'tlv' is LldpTlv, an ordinary structure
text = (VIEW / f).read_text().split('\n')
# the looked-up pointer itself (no field selected) does not depend on the structure layout
POINTER = re.compile(r'^\\null \S+ \w+ \S+ \\object_pointer\(\w+\)$')
def cast(line, prop):
    if POINTER.match(prop): return False
    # LldpOrgDefTlv has only byte fields and here comes from tlv.value, an ordinary pointer: exact layout
    if f.endswith('lldp_tlv.c') and 'assert org_readable:' in text[line - 1]: return False
    stmt = line - 1
    while stmt < len(text) - 1 and ';' not in text[stmt] and '{' not in text[stmt]: stmt += 1
    code = ' '.join(text[line - 1:stmt + 1])
    return bool(CAST.search(prop) or CAST.search(code)) and not prop.startswith('\\initialized(&error')
for d in map(Path, glob.glob(str(S / 'runs/*'))):
    sha, tsv = d / 'source.sha', d / 'props.tsv'
    if not (sha.exists() and tsv.exists()) or sha.read_text() != now: continue
    tool = 'wp' if d.name.startswith('wp-') else 'eva'
    if unsound(d): continue
    # An Eva run says 'Dead' for everything in a function it never enters: use only runs that enter it, i.e. where
    # some property of the function is not Dead. Every entry point reaching the function must settle the property.
    rows = list(csv.reader(tsv.open(), delimiter='\t')); entry = ((d / 'ctx').read_text() + '/' if (d / 'ctx').exists() else '') + d.name.rsplit('-', 1)[0]
    reached = {r[3] for r in rows if len(r) >= 7 and r[4] != 'precondition' and r[5] not in ('Dead', 'Untried', 'Considered valid')}
    for r in rows:
        if len(r) >= 7 and 'danglingness' in r[6] and r[6].endswith('true') : continue   # replaced for WP; Eva decides the real clause
        if len(r) >= 7: r[6] = re.sub(r'\bport_0\b', 'port', r[6])   # Frama-C renames the formal in some runs
        if len(r) < 7 or r[4] == 'precondition' or r[3] not in sys.argv[2:] or not r[1].endswith((Path(f).name, Path(f).stem + '.h')): continue
        if r[1].endswith('.h'):   # HEADER COPY of a contract: same clause, other line; match it by text
            r[2] = next((str(k[1]) for k in lines if k[0] == r[3] and k[2] == r[4] and k[3] == r[6]), None)
            if r[2] is None: continue
        s = state.setdefault((r[3], int(r[2]), r[4], r[6]), set())
        if 'Invalid' in r[5] or 'invalid' in r[5]: s.add('INVALID-' + tool)
        if tool == 'wp' and r[5] in ('Valid', 'Partially proven'): s.add('wp')
        if tool == 'eva' and r[3] in reached:
            best = eva.setdefault((r[3], int(r[2]), r[4], r[6]), {})
            best[entry] = max(best.get(entry, 0), {'Valid': 2, 'Dead': 1}.get(r[5], 0))
for k, entries in eva.items():
    # COMPLETE GROUPS: each group of contexts covers the whole input domain by itself, so one group in full agreement suffices.
    for members in {g for g in map(group, entries)}:
        mine = {e: v for e, v in entries.items() if group(e) == members}
        if min(mine.values()) > 0 and len(mine) >= (2 if members == 'low byte' else 1): state[k].add('eva')
    if max(entries.values()) == 1: state[k].add('dead')   # unreachable in every context: shown as such
# Bytes runs stop on the bit-field error before the report, so read their goal list: a property counts when
# every goal generated for it at its line passed. Bytes has the true layout, so no cast rule applies.
import json
for d in map(Path, glob.glob(str(S / 'runs/wp-*'))):
    m, sha, js = d / 'model', d / 'source.sha', d / 'wp.json'
    if unsound(d): continue
    if not (m.exists() and js.exists() and sha.exists()) or m.read_text() != 'Bytes' or sha.read_text() != now: continue
    goals = json.loads(js.read_text())
    for k, v in state.items():
        if k[2] == 'user assertion':
            named = re.match(r'/\*@ assert (\w+):', text[k[1] - 1].strip())
            g = [x for x in goals if named and x['line'] == k[1] and re.search(rf'{k[0]}_assert_{named[1]}(_\d+)?$', x['goal'])]
        elif k[2].startswith('precondition of'):
            clause = k[3].split(':')[0]
            g = [x for x in goals if x['line'] == k[1] and f'{k[0]}_call_' in x['goal'] and f'_requires_{clause}' in x['goal']]
        elif k[2] in ('assigns clause', 'loop assigns'):   # goal count compared with the typed model by hand
            g = [x for x in goals if x['line'] == k[1] and '_assigns' in x['goal']]
        elif k[2] == 'postcondition': g = [x for x in goals if x['line'] == k[1] and '_ensures' in x['goal']]
        else: continue
        if g and all(x['passed'] for x in g): v.add('bytes')
# LOOP VARIANTS are missing from the CSV report. Expected ones come from the source text; each needs its
# "decrease" and "positive" goals passed (in any WP run on this text).
source = '\n'.join(text)
for fn in sys.argv[2:]:
    m = re.search(r'^\w[\w \*]*\b' + fn + r'\([^;{]*\)\s*\{', source, re.M)
    first = source.count('\n', 0, m.start()) + 1; last = source.count('\n', 0, source.index('\n}', m.start())) + 2
    for line in range(first, last + 1):
        if 'loop variant' in text[line - 1]: state[(fn, line, 'loop variant', text[line - 1].strip())] = set()
done = {}
for d in map(Path, glob.glob(str(S / 'runs/wp-*'))):
    sha, js = d / 'source.sha', d / 'wp.json'
    if not (sha.exists() and js.exists()) or sha.read_text() != now: continue
    if unsound(d): continue
    for g in json.loads(js.read_text()):
        v = re.search(r'_loop_variant(?:_\d+)?_(decrease|positive)', g['goal'])
        if v and g['passed']: done.setdefault(g['line'], set()).add(v[1])
for k, v in state.items():
    if k[2] == 'loop variant' and done.get(k[1]) == {'decrease', 'positive'}: v.add('wp')
for k, v in state.items():
    if 'wp' in v and cast(k[1], k[3]):
        v.discard('wp'); v.add('wp-cast')
for fn in sys.argv[2:]:
    mine = {k: v for k, v in state.items() if k[0] == fn}
    print(f"{fn}: {len(mine)} properties, WP {sum('wp' in v for v in mine.values())}, union {sum(bool(v & {'wp','eva','bytes'}) for v in mine.values())}, dead-only {sum(v <= {'eva','dead','wp-cast'} and 'dead' in v for v in mine.values())}")
    for k, v in sorted(mine.items()):
        if not v & {'wp','eva','bytes'} or any(x.startswith('INV') for x in v): print('   ', k[1], k[2], k[3][:130], v or '')
