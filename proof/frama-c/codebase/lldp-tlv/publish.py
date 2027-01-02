#!/usr/bin/env python3
"""Publish the LLDP annotations into the sidecars and rebind the catalog.

  publish.py --root CYCLONETCP --annotated DIR --models DIR [--write]

Every annotation of DIR/lldp/F is re-attached to the C of ROOT/lldp/F by its
position in the token sequence. The two texts must have the same C tokens
(apart from the LLDP_BYTE_LAYOUT guards, which move inside the annotation), so
this cannot hide a code change. Without --write nothing is changed.
"""
import argparse, bisect, copy, json, re, sys
from pathlib import Path
ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument('--root', type=Path, required=True); ap.add_argument('--annotated', type=Path, required=True)
ap.add_argument('--models', type=Path, required=True); ap.add_argument('--emit', type=Path, help='also write the reconstructed annotated files here')
ap.add_argument('--write', action='store_true')
a = ap.parse_args(); root = a.root.resolve()
sys.path.insert(0, str(root / 'proof/frama-c/specs/tools'))
import import_contracts as M
B = M.body_annotations
FILES = ['lldp/lldp_' + x for x in ('tlv', 'mgmt', 'ext_dot1', 'ext_dot3', 'ext_med', 'debug', 'procedures')]
GUARD = re.compile(r'#ifdef LLDP_BYTE_LAYOUT[^\n]*\n((?:[ \t]*/\*@.*?\*/\n)+)#endif\n', re.S)


def inside(m):   # the guard goes inside each annotation: same C tokens, same proof text
    return re.sub(r'/\*@ assert (\w+): (.*?); \*/', r'/*@\n#ifdef LLDP_BYTE_LAYOUT\n assert \1: \2;\n#else\n assert \1: \\true;\n#endif\n*/', m[1], flags=re.S)


def lexemes(text):
    return [(x.start(), x[0]) for x in M.C_LEXEMES.finditer(text) if not x[0].isspace() and not x[0].startswith(('/*', '//'))]


def declared(annotated, source):
    """Give each declaration of a header the contract proved on its definition, for callers in other files.

    Left out: lldp_tlv.h, where LldpDataUnit is still incomplete (see model/tlv_contracts.h), and
    contracts that mention proof-only names."""
    have = {c['function'] for c in M.extract(annotated)}
    for c in M.extract(source):
        fn = c['function']
        if fn in have or not c['definition'] or 'lldpNetworkState' in c['raw'] or 'lldpSendCallbackModel' in c['raw']: continue
        m = re.search(r'^[A-Za-z_][\w \*]*\b' + fn + r'\([^;{]*\);', annotated, re.M)
        if m: annotated = annotated[:m.start()] + c['raw'] + '\n' + annotated[m.start():]
    return annotated


def publish(entry, clean, annotated):
    annotated = GUARD.sub(inside, annotated)
    la, lc = lexemes(annotated), lexemes(clean)
    assert [x[1] for x in la] == [x[1] for x in lc], 'C tokens differ: ' + entry['source']
    starts = [x[0] for x in la]
    contracts = {c['start']: c for c in M.extract(annotated)}
    old = {c['function']: n for n, c in zip(entry['anchors'], entry['contracts'])}
    notes = []                       # (position in clean, kind, raw, function)
    function = None; defs = sorted((la[bisect.bisect_left(starts, c['end'])][0], c['function']) for c in contracts.values() if c['definition'])
    for s, e, raw in M.comments(annotated):
        k = bisect.bisect_left(starts, e); at = lc[k][0]
        line = clean.rfind('\n', 0, at) + 1
        if clean[line:at].strip() == '': at = line
        if s in contracts: notes.append((at, 'contract', raw, contracts[s]['function'])); continue
        kind = B.kind(M, raw)
        fn = next((f for p, f in reversed(defs) if p < s), None) if kind not in B.GLOBALS else None
        notes.append((at, kind, raw, fn))
    layer = [n for n in notes if n[1] != 'contract']; heads = [n for n in notes if n[1] == 'contract']
    assert all(k in B.GLOBALS | {'loop', 'assert', 'calls'} for _, k, _, _ in layer), sorted({k for _, k, _, _ in layer})
    e = {k: copy.deepcopy(v) for k, v in entry.items() if k != 'annotation_layer'}
    restored = clean; sites = []; text = ''
    body = lambda raw: M.clauses(raw)
    for i, (at, kind, raw, fn) in enumerate(layer):
        prefix = '' if kind in B.GLOBALS else f'function {fn}:\n  at __leanin_source_site_{i}:\n'
        sites.append(dict(start=at, end=at, replacement='', prefix='', suffix='\n', style='block' if raw.startswith('/*') else 'line',
                          raw_sha256=M.sha(M.encoded(raw)), category=kind, function=fn, original_line=clean.count('\n', 0, at) + 1, importer_prefix=prefix))
        text += ('\n' if i else '') + f'// BEGIN ANNOTATION {i}\n{prefix}{body(raw)}\n// END ANNOTATION {i}\n'
    for s, n in reversed(list(zip(sites, layer))): restored = restored[:s['start']] + n[2] + '\n' + restored[s['start']:]
    # contract anchors live in the restored text; a body annotation never sits between a contract and its function
    anchors = []; full = restored
    for at, _, raw, fn in heads:
        pos = at + sum(len(n[2]) + 1 for n in layer if n[0] <= at)   # logic definitions come before the contract they serve
        anchors.append(dict(start=pos, end=pos, replacement='', prefix='', suffix='\n', style='block' if raw.startswith('/*') else 'line'))
    for n, h in reversed(list(zip(anchors, heads))): full = full[:n['start']] + h[2] + '\n' + full[n['start']:]
    found = M.extract(full); assert [c['function'] for c in found] == [h[3] for h in heads]
    sidecar = M.template([dict(function=h[3], body=body(h[2])) for h in heads]) + ((B.TEMPLATE_MARKER + text) if layer else '')
    e['anchors'] = anchors; e['contracts'] = [{k: v for k, v in c.items() if k not in ('body', 'raw')} for c in found]
    e['source_sha256'] = M.sha(M.encoded(clean)); e['source_lexemes_sha256'] = M.sha(M.encoded(M.c_tokens(clean)))
    if 'source_tokens_sha256' in e and clean_changed(entry, clean): e['source_tokens_sha256'] = e['source_lexemes_sha256']
    if layer: e['annotation_layer'] = dict(restored_source_sha256=M.sha(M.encoded(restored)), sites=sites)
    e['template_sha256'] = M.sha(M.encoded(sidecar)); e['annotated_source_sha256'] = M.sha(M.encoded(full))
    assert M.annotated_source(e, clean, sidecar) == full
    strip = lambda t: [M.clauses(r) for _, _, r in M.comments(t)]
    assert strip(full) == strip(annotated), 'annotation order or text changed'
    return e, sidecar, full


def clean_changed(entry, clean): return M.sha(M.encoded(clean)) != entry['source_sha256']


def model(source, text):
    found = M.extract(text); name = ('proof/frama-c/codebase/lldp-tlv/model/' if source.name == 'tlv_contracts.h' else 'proof/frama-c/models/lldp/') + source.name;   # contracts that use logic definitions are project interfaces, not models
    side = M.template(found)
    return dict(repository='CycloneTCP', source=name, source_sha256=M.sha(M.encoded(text)), source_tokens_sha256=M.sha(M.encoded(M.c_tokens(text))),
                template=f'CycloneTCP/{name}.acsl.in', template_sha256=M.sha(M.encoded(side)),
                contracts=[{k: v for k, v in c.items() if k not in ('body', 'raw')} for c in found]), side


def main():
    path = root / 'proof/frama-c/specs/contracts/catalog.json'; data = json.loads(path.read_text()); out = []
    before_sites = sum(len(e.get('annotation_layer', {}).get('sites', [])) for e in data['entries'])
    for i, entry in enumerate(data['entries']):
        name = entry['source']
        if entry['repository'] != 'CycloneTCP' or name.rsplit('.', 1)[0] not in FILES: continue
        text = M.read(a.annotated / name)
        if name.endswith('.h') and not name.endswith('_tlv.h'): text = declared(text, M.read(a.annotated / (name[:-1] + 'c')))
        e, sidecar, full = publish(entry, M.read(root / name), text)
        data['entries'][i] = e; out.append((path.parent / e['template'], sidecar))
        if a.emit: p = a.emit / name; p.parent.mkdir(parents=True, exist_ok=True); p.write_bytes(M.encoded(full))
        print(name, 'contracts', len(e['contracts']), 'body/global', len(e.get('annotation_layer', {}).get('sites', [])), 'C changed' if clean_changed(entry, M.read(root / name)) else '')
    for m in [a.models / x for x in ('mem_init.h', 'tlv_contracts.h', 'callback/send_callback.h')]:   # proof-only headers, same bytes as verified
        text = M.read(m); e, side = model(m, text)
        data['entries'] = [x for x in data['entries'] if x['source'] not in (e['source'], 'proof/frama-c/models/lldp/' + m.name)] + [e]
        out += [(root / e['source'], text), (path.parent / e['template'], side)]; print(e['source'], 'contracts', len(e['contracts']))
    data['source_count'] = len(data['entries'])
    sites = lambda: sum(len(e.get('annotation_layer', {}).get('sites', [])) for e in data['entries'])
    assert json.loads(path.read_text())['annotation_site_count'] == before_sites, 'unexpected census'
    data['contract_site_count'] = sum(len(e['contracts']) for e in data['entries']); data['annotation_site_count'] = sites()
    M.validate_catalog_shape(data)
    if a.write:
        for p, t in out: p.parent.mkdir(parents=True, exist_ok=True); p.write_bytes(M.encoded(t))
        M.write_json(path, data); print('written')


main()
