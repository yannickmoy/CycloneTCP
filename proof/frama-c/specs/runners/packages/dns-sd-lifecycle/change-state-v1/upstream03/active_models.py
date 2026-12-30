"""Conservative source-bound selection of project model interfaces.

Audit origins and explicit forced includes identify active headers. A catalog
model with a #line origin rewrite remains retained conservatively even when its
physical path is absent from the source audit. Installed library models are not
stripped or imported by this helper. No function specification is modified.
"""
from pathlib import Path
import hashlib,re,shlex

def resolve(entries, active, roots, frontend):
    active={Path(p).absolute() for p in active}
    forced=set()
    for flag in frontend:
        if not flag.startswith('-cpp-extra-args='): continue
        tokens=shlex.split(flag.split('=',1)[1])
        for i,t in enumerate(tokens[:-1]):
            if t in ('-include','-imacros'):
                p=Path(tokens[i+1])
                if p.is_absolute(): forced.add(p.absolute())
    retained=set();rows=[]
    for entry in entries:
        if not entry['source'].startswith('proof/frama-c/models/'):continue
        names={c['function'] for c in entry['contracts']}
        origins={Path(root)/entry['repository']/entry['source'] for root in roots}
        hit=origins & (active|forced)
        candidates=[p for p in sorted(origins) if p.is_file()]
        if not candidates:raise ValueError('Missing source-bound model: '+entry['source'])
        # Every possible origin is pinned, not just a basename or first match.
        for p in candidates:
            if hashlib.sha256(p.read_bytes()).hexdigest()!=entry['source_sha256']:
                raise ValueError('Model source hash mismatch: '+str(p))
        rewritten=any(re.search(r'^\s*#\s*(?:line\s+)?[0-9]+\s+"',p.read_text(),re.M) for p in candidates)
        keep=bool(hit) or rewritten
        if keep:retained.update(names)
        rows.append(dict(source=entry['source'],sha256=entry['source_sha256'],
                         origins=[str(p) for p in candidates],active_origins=sorted(map(str,hit)),
                         retained=keep,reason='consumed-or-forced' if hit else 'origin-rewrite-conservative' if rewritten else 'absent-audit-and-forced-includes',
                         functions=sorted(names)))
    return retained,rows

def reject_overrides(names, definition_names):
    overlap=set(names)&set(definition_names)
    if overlap:raise ValueError('Library-model override needs an explicit imported recipe: '+', '.join(sorted(overlap)))
