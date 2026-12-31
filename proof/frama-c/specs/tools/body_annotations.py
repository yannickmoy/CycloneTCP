"""Profile-resolved body/global ACSL import, with checked attachment.

Labels are confined to disposable views. Loop selectors are derived from the
normalized profile and are checked by a second, imported normalization. Neither
source line numbers nor CIL statement ids are used as importer ordinals.
"""
from __future__ import annotations

import json
import re

PREFIX = '__leanin_acsl_site_'
GLOBALS = {'logic', 'predicate', 'inductive', 'axiomatic', 'lemma', 'type',
           'axiom', 'volatile'}
TEMPLATE_MARKER = '\n// SOURCE-BOUND BODY/GLOBAL TEMPLATES. Resolve for the actual profile; never import .in.\n'


def interface_template(text):
    return text.split(TEMPLATE_MARKER, 1)[0]


def restore_layer(m, entry, clean, template):
    binding = entry.get('annotation_layer')
    if binding is None:
        if TEMPLATE_MARKER in template:
            raise ValueError('Unbound body/global template blocks')
        return clean
    result = clean
    blocks=[];last_end=0
    for i, site in enumerate(binding['sites']):
        if not (last_end <= site['start'] <= site['end'] <= len(clean)):
            raise ValueError('Invalid body/global anchor order')
        last_end=site['end']
        begin=f'// BEGIN ANNOTATION {i}\n'+site['importer_prefix']
        end=f'\n// END ANNOTATION {i}\n'
        if template.count(begin)!=1 or template.count(end)!=1:
            raise ValueError('Missing or ambiguous annotation sidecar block')
        blocks.append(begin+template.split(begin,1)[1].split(end,1)[0]+end)
    if template!=interface_template(template)+TEMPLATE_MARKER+'\n'.join(blocks):
        raise ValueError('Unconsumed body/global template content')
    for i, site in reversed(list(enumerate(binding['sites']))):
        begin = f'// BEGIN ANNOTATION {i}\n' + site['importer_prefix']
        end = f'\n// END ANNOTATION {i}\n'
        if template.count(begin) != 1 or template.count(end) != 1:
            raise ValueError('Missing or ambiguous annotation sidecar block')
        body = template.split(begin, 1)[1].split(end, 1)[0]
        raw = '/*@' + body + '*/' if site['style'] == 'block' else '//@' + body
        if m.sha(m.encoded(raw)) != site['raw_sha256']:
            raise ValueError('Unpublished body/global annotation edit')
        start, stop = site['start'], site['end']
        if not (0 <= start <= stop <= len(result)) or result[start:stop] != site['replacement']:
            raise ValueError('Body/global annotation anchor changed')
        result = result[:start] + site['prefix'] + raw + site['suffix'] + result[stop:]
    if m.sha(m.encoded(result)) != binding['restored_source_sha256']:
        raise ValueError('Body/global reconstruction differs from pinned source')
    if m.c_tokens(result) != m.c_tokens(clean):
        raise ValueError('Body/global reconstruction changes executable tokens')
    return result


def externalize_layer(m, entry, source, full_annotated, template):
    """Remove non-ghost annotations after exact source/template binding checks."""
    if entry.get('annotation_layer'):
        raise ValueError('Body/global annotations already externalized')
    sites = noninterfaces(m, source)
    sites = [s for s in sites if s[3] != 'ghost']
    if not sites:
        return source, entry, template
    # Function identities come from the already bound declaration/definition
    # contracts, with source signatures as a fallback for body-only files.
    definitions = [(c['end'], c['function']) for c in m.extract(full_annotated) if c['definition']]
    raw_definitions = []
    masked = re.sub(r'/\*.*?\*/|//[^\n]*', lambda x: ' ' * len(x[0]), full_annotated, flags=re.S)
    for match in m.SIGNATURE.finditer(masked):
        if match[0].endswith('{') and match[1] not in {'if', 'while', 'for', 'switch'}:
            raw_definitions.append((match.start(), match[1]))
    definitions = sorted(set(definitions + raw_definitions))
    original_sites = [(s, e, r, k) for s, e, r, k in noninterfaces(m, full_annotated) if k != 'ghost']
    if [r for s,e,r,k in sites] != [r for s,e,r,k in original_sites]:
        raise ValueError('Body/global sites differ between source and interface reconstruction')
    pieces=[]; metadata=[]; cursor=0; length=0; additions=[]
    for i, ((s,e,raw,category), (original_start,_,_,_)) in enumerate(zip(sites, original_sites)):
        if category not in GLOBALS | {'loop','assert','calls'}:
            raise ValueError('Unsupported production annotation: ' + category)
        if category in GLOBALS:
            importer_prefix=''; function=None
        else:
            candidates=[name for pos,name in definitions if pos < original_start]
            if not candidates:
                raise ValueError('No function binding for body annotation')
            function=candidates[-1]
            importer_prefix=f'function {function}:\n  at __leanin_source_site_{i}:\n'
        start=s;end=e
        line_start=source.rfind('\n',0,start)+1
        logical_start=line_start
        while logical_start:
            previous_start=source.rfind('\n',0,logical_start-1)+1
            if not re.search(r'\\[ \t]*\r?\n$',source[previous_start:logical_start]): break
            logical_start=previous_start
        if source[logical_start:start].lstrip().startswith('#'):
            raise ValueError('Annotation inside a preprocessor directive')
        while start>line_start and source[start-1] in ' \t': start-=1
        line_end=source.find('\n',end)
        if line_end>=0 and not source[end:line_end].strip(): end=line_end+1
        if start<cursor: raise ValueError('Overlapping annotation removal spans')
        previous=source[cursor:start];pieces.append(previous);length+=len(previous)
        replacement=''.join(x[0] for x in re.finditer(r'\\\r?\n|\r?\n',source[start:end]))
        if not replacement and start and end<len(source) and not source[start-1].isspace() and not source[end].isspace():
            replacement=' '
        metadata.append(dict(start=length,end=length+len(replacement),replacement=replacement,
            prefix=source[start:s],suffix=source[e:end],style='block' if raw.startswith('/*') else 'line',
            raw_sha256=m.sha(m.encoded(raw)),category=category,function=function,
            original_line=source.count('\n',0,s)+1, importer_prefix=importer_prefix))
        additions.append(f'// BEGIN ANNOTATION {i}\n'+importer_prefix+m.clauses(raw)+f'\n// END ANNOTATION {i}\n')
        pieces.append(replacement);length+=len(replacement);cursor=end
    pieces.append(source[cursor:]);clean=''.join(pieces)
    sidecar=template+TEMPLATE_MARKER+'\n'.join(additions)
    updated=dict(entry,source_sha256=m.sha(m.encoded(clean)),template_sha256=m.sha(m.encoded(sidecar)),
        annotation_layer=dict(restored_source_sha256=m.sha(m.encoded(source)),sites=metadata))
    if restore_layer(m,updated,clean,sidecar)!=source:
        raise ValueError('Annotation externalization is not reversible')
    if source.count('\n')!=clean.count('\n'):
        raise ValueError('Annotation externalization changes physical line numbers')
    return clean,updated,sidecar


def kind(m, raw):
    body = m.semantic_prefix(m.clauses(raw))
    match = re.match(r'[A-Za-z_]+', body)
    if not match:
        raise ValueError('Unclassified ACSL annotation')
    return match[0]


def noninterfaces(m, text):
    interfaces = {e['start'] for e in m.extract(text)}
    return [(s, e, r, kind(m, r)) for s, e, r in m.comments(text)
            if s not in interfaces]


def label_source(m, text, identity):
    """Prepare a checked annotated view; never modify a production source.

    An assertion is a CIL Skip at its program point. Give that point a label and
    explicit empty statement so removing the ACSL preserves the import target.
    The caller MUST compare pre/post normalization before using this view: an
    annotation in an unbraced C control arm can make this insertion unsuitable.
    """
    if PREFIX in text:
        raise ValueError('Reserved annotation label already present')
    sites = []
    for i, (start, end, raw, category) in enumerate(noninterfaces(m, text)):
        if category not in GLOBALS | {'loop', 'ghost', 'assert', 'calls'}:
            raise ValueError('Unsupported annotation category: ' + category)
        if category not in {'assert', 'calls'}:
            continue
        label = PREFIX + m.sha(m.encoded(identity))[:16] + '_' + str(i)
        sites.append(dict(start=start, end=end, label=label, category=category))
    for site in reversed(sites):
        start, end = site['start'], site['end']
        text = (text[:start] + site['label'] + ': ' + text[start:end] +
                (' ;' if site['category'] == 'assert' else '') + text[end:])
    return text, sites


def strip_annotations(m, text, keep_interfaces=False):
    """Strip imported specifications; ghost C is an explicit bootstrap input."""
    interfaces = {e['start'] for e in m.extract(text)}
    for start, end, raw in reversed(list(m.comments(text))):
        if (start in interfaces and keep_interfaces) or kind(m, raw) == 'ghost':
            continue
        # Preserve physical lines and token separation.
        replacement = ''.join(x[0] for x in re.finditer(r'\\\r?\n|\r?\n', raw))
        text = text[:start] + (replacement or ' ') + text[end:]
    return text


def tokens(m, text, annotations=False):
    result = []
    for token in m.C_LEXEMES.finditer(text):
        value = token[0]
        if value.isspace():
            continue
        if value.startswith(('/*', '//')):
            if annotations and value.startswith(('/*@', '//@')):
                # ACSL uses the same lexical punctuation here; retain boundaries.
                result.append(('ACSL', json.loads(m.c_tokens(m.clauses(value)))))
            continue
        result.append(value)
    return result


def remove_labels(text):
    return re.sub(r'\b' + PREFIX + r'[0-9a-f]+_\d+\s*:', '', text)


def normalized_functions(m, text):
    """Read function ranges in Frama-C's printed, macro-free C.

    This deliberately rejects ambiguous definitions. It is not a C parser for
    raw project files; final AST reprinting is the attachment oracle.
    """
    lexemes = [(x.start(), x.end(), x[0]) for x in m.C_LEXEMES.finditer(text)
               if not x[0].isspace() and not x[0].startswith(('/*', '//'))]
    stack = []; functions = []; boundary = 0; current = None
    for i, (start, end, value) in enumerate(lexemes):
        if value == '{':
            if not stack:
                prefix = text[boundary:start]
                clean_prefix = re.sub(r'/\*.*?\*/|//[^\n]*', '', prefix, flags=re.S)
                if '__attribute__' in clean_prefix:
                    clean_prefix = m.mask_attributes(clean_prefix)
                signature = re.search(r'\b([A-Za-z_]\w*)\s*\([^;{}]*\)\s*$', clean_prefix, re.S)
                if signature and '=' not in clean_prefix:
                    current = dict(name=signature[1], start=start, end=None)
            stack.append(i)
        elif value == '}':
            if not stack:
                raise ValueError('Unbalanced normalized C')
            stack.pop()
            if not stack:
                if current is not None:
                    current['end'] = end
                    functions.append(current); current = None
                boundary = end
        elif value == ';' and not stack:
            boundary = end
    if stack:
        raise ValueError('Unbalanced normalized C')
    names = [f['name'] for f in functions]
    if len(set(names)) != len(names):
        raise ValueError('Ambiguous normalized function identity')
    return functions


def resolve(m, text, names, retained_models=()):
    """Produce concrete importer text for a labeled, normalized project view."""
    functions = normalized_functions(m, text)
    interfaces = m.extract(text)
    interface_starts = {e['start'] for e in interfaces}
    globals_ = []; bodies = []; ghosts = []
    for start, end, raw in m.comments(text):
        if start in interface_starts:
            continue
        category = kind(m, raw)
        function = next((f for f in functions if f['start'] < start < f['end']), None)
        body = m.clauses(raw)
        if re.search(r'^\s*#', body, re.M):
            raise ValueError('Unresolved annotation preprocessor directive')
        if category == 'ghost':
            ghosts.append(dict(function=function['name'] if function else None, body=body))
            continue
        if function is None:
            if category not in GLOBALS:
                raise ValueError('Unbound non-global annotation: ' + category)
            globals_.append(body)
            continue
        if category in GLOBALS:
            raise ValueError('Local logic requires an explicit scoped importer recipe')
        if category == 'loop':
            before = tokens(m, text[function['start']:start])
            after = tokens(m, text[end:function['end']])
            if not after or after[0] != 'while':
                raise ValueError('Loop annotation not attached to a printed normalized loop')
            selector = 'loop ' + str(before.count('while') + 1)
        elif category in {'assert', 'calls'}:
            before = text[function['start']:start]
            label = re.search(r'(' + PREFIX + r'[0-9a-f]+_\d+)\s*:\s*$', before)
            if label is None:
                raise ValueError('No unique source-bound label for ' + category + ' in ' + function['name'])
            selector = label[1]
        else:
            raise ValueError('Unsupported resolved annotation: ' + category)
        bodies.append(dict(function=function['name'], selector=selector, body=body, category=category))
    selected = [e for e in interfaces if e['function'] not in retained_models]
    if {e['function'] for e in selected} - names:
        raise ValueError('Unmapped normalized project function interfaces')
    if {b['function'] for b in bodies} - names:
        raise ValueError('Body annotations lack a canonical function binding')
    output = list(globals_)
    for name in sorted(names):
        contracts = [e for e in selected if e['function'] == name]
        annotations = [b for b in bodies if b['function'] == name]
        if len(contracts) > 1:
            raise ValueError('Unmerged function interfaces: ' + name)
        if contracts or annotations:
            output.append('function ' + name + ':')
        for entry in contracts:
            output.append('  contract:\n' + entry['body'])
        for entry in annotations:
            output.append('  at ' + entry['selector'] + ':\n' + entry['body'])
    return '\n'.join(output) + '\n', dict(global_blocks=len(globals_),
        body_annotations=bodies, ghost_bootstrap=ghosts,
        function_names=[e['function'] for e in selected])


def semantic_view(m, text, remove_anchor_labels=False):
    """Strict printed-AST comparison, partitioned to permit global reordering.

    It intentionally rejects some equivalent spellings/AST rewrites. A rejection
    is a migration blocker, never permission to analyze a changed attachment.
    """
    if remove_anchor_labels:
        text = remove_labels(text)
    functions = normalized_functions(m, text)
    interfaces = m.extract(text)
    interface_names=[e['function'] for e in interfaces]
    if len(set(interface_names))!=len(interface_names):
        raise ValueError('Duplicate normalized function interfaces in attachment comparison')
    bodies = {f['name']: tokens(m, text[f['start']:f['end']], True) for f in functions}
    contracts = {e['function']: tokens(m, e['body']) for e in interfaces}
    spans = [(f['start'], f['end']) for f in functions] + [(e['start'], e['end']) for e in interfaces]
    globals_ = []
    for start, end, raw in m.comments(text):
        if any(s <= start < e for s, e in spans):
            continue
        globals_.append(tokens(m, m.clauses(raw)))
        spans.append((start, end))
    remaining = text
    for start, end in sorted(spans, reverse=True):
        remaining = remaining[:start] + ' ' + remaining[end:]
    return dict(bodies=bodies, contracts=contracts,
                globals=sorted(globals_, key=lambda x: json.dumps(x)),
                declarations=tokens(m, remaining))


def check_equivalent(m, before, after, *, labels=False):
    a = semantic_view(m, before, remove_anchor_labels=labels)
    b = semantic_view(m, after, remove_anchor_labels=labels)
    if a != b:
        changed = [key for key in a if a[key] != b[key]]
        raise ValueError('Imported attachment/normalized AST mismatch: ' + ', '.join(changed))
    return dict(method='strict normalized C/ACSL token comparison by function; globals as multiset',
                function_bodies=len(a['bodies']), interfaces=len(a['contracts']),
                global_blocks=len(a['globals']))
