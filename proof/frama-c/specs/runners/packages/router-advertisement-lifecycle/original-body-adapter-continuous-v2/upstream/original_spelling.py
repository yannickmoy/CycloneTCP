"""Conservative spelling projection for Frama-C generated anonymous fields.

This is NOT a C type checker, preprocessor, or contract equivalence checker.
Inputs must be the hash-bound normalized contract and its original source closure.
The caller must subsequently import/typecheck and compare effective contracts.
Only witnessed unnamed-member promotions are supported; uncertain cases fail.
No clauses, casts, function names, or installed model contracts are rewritten.
"""
from __future__ import annotations

from collections.abc import Mapping
import hashlib
import re


class ProjectionError(ValueError):
    """The requested original spelling has no supported unambiguous witness."""


_LEX = re.compile(r'"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'|/\*.*?\*/|//[^\n]*|'
                  r'[A-Za-z_][A-Za-z_0-9]*|->|\s+|.', re.S)
_DIRECTIVE = re.compile(r'^[ \t]*\#[^\n]*(?:\\\n[^\n]*)*', re.M)
_IDENT = re.compile(r'[A-Za-z_][A-Za-z_0-9]*\Z')
_GENERATED = re.compile(r'__anonCompField[0-9]+\Z')
_ANON_TYPE = re.compile(r'__anon(?:struct|union|enum)(?:_|[0-9])')
_KINDS = {'struct': 'struct', 'union': 'union',
          '__packed_struct': 'struct', '__packed_union': 'union'}


def _sha(text):
    return hashlib.sha256(text.encode('utf-8', 'surrogateescape')).hexdigest()


def _tokens(text, *, c=False):
    if c:
        text = _DIRECTIVE.sub(lambda m: ' ' * len(m[0]), text)
    return [(m[0], m.start(), m.end()) for m in _LEX.finditer(text)
            if not m[0].isspace() and not m[0].startswith(('/*', '//', '"', "'"))]


def _close(tokens, start):
    pairs = {'(': ')', '[': ']', '{': '}'}
    stack = []
    for i in range(start, len(tokens)):
        value = tokens[i][0]
        if value in pairs:
            stack.append(pairs[value])
        elif value in pairs.values():
            if not stack or value != stack.pop():
                raise ProjectionError('Unbalanced declaration delimiters')
            if not stack:
                return i
    raise ProjectionError('Unclosed declaration delimiter')


def _attrs(tokens, i):
    while i < len(tokens):
        if tokens[i][0] in ('__packed', '__packed__'):
            i += 1
        elif tokens[i][0] == '__attribute__':
            if i + 1 == len(tokens) or tokens[i + 1][0] != '(':
                raise ProjectionError('Malformed attribute')
            i = _close(tokens, i + 1) + 1
        else:
            break
    return i


def _nodes(tokens):
    result = []
    for i, token in enumerate(tokens):
        if token[0] not in _KINDS:
            continue
        j = _attrs(tokens, i + 1)
        tag = None
        if j < len(tokens) and _IDENT.fullmatch(tokens[j][0]):
            tag = tokens[j][0]
            j = _attrs(tokens, j + 1)
        if j == len(tokens) or tokens[j][0] != '{':
            continue
        end = _close(tokens, j)
        tail = _attrs(tokens, end + 1)
        alias = None
        if i and tokens[i - 1][0] == 'typedef' and tail + 1 < len(tokens):
            if _IDENT.fullmatch(tokens[tail][0]) and tokens[tail + 1][0] == ';':
                alias = tokens[tail][0]
        result.append(dict(kind=_KINDS[token[0]], spelling=token[0], tag=tag,
                           alias=alias, start=i, open=j, close=end, tail=tail,
                           anonymous=tail < len(tokens) and tokens[tail][0] == ';'))
    return result


def _fields(tokens, node):
    """Simple direct declarations only. Other fields cannot serve as witnesses."""
    result = {}
    i = node['open'] + 1
    start = i
    while i < node['close']:
        value = tokens[i][0]
        if value in ('(', '[', '{'):
            i = _close(tokens, i) + 1
            continue
        if value == ';':
            part = [t[0] for t in tokens[start:i]]
            start = i + 1
            if part and not any(x in part for x in ('{', '}', '(', ')', ',', ':', '=')):
                stop = part.index('[') if '[' in part else len(part)
                name = part[stop - 1] if stop else ''
                if _IDENT.fullmatch(name):
                    if name in result:
                        raise ProjectionError('Duplicate field declaration: ' + name)
                    result[name] = tuple(part)
        i += 1
    return result


def _sources(source_texts):
    if isinstance(source_texts, (str, bytes)):
        raise TypeError('source_texts must be a mapping or iterable of source strings')
    items = source_texts.items() if isinstance(source_texts, Mapping) else enumerate(source_texts)
    result = []
    seen = set()
    for path, text in items:
        if not isinstance(text, str):
            raise TypeError('source_texts must contain decoded source strings')
        digest = _sha(text)
        if digest in seen:
            continue
        seen.add(digest)
        tokens = _tokens(text, c=True)
        result.append(dict(path=str(path), text=text, sha256=digest, tokens=tokens))
    return result


def _check_packed_macro(spelling, sources):
    if spelling not in ('__packed_struct', '__packed_union'):
        return
    definitions = []
    pattern = re.compile(r'^\s*#\s*define\s+' + re.escape(spelling) + r'\s+([^\n]*)', re.M)
    for source in sources:
        for match in pattern.finditer(source['text']):
            tokens = _tokens(match[1])
            i = _attrs(tokens, 0)
            if i >= len(tokens) or tokens[i][0] != _KINDS[spelling]:
                raise ProjectionError('Unsupported packed macro definition: ' + spelling)
            i = _attrs(tokens, i + 1)
            if i != len(tokens):
                raise ProjectionError('Unsupported packed macro definition: ' + spelling)
            definitions.append(match[1])
    if not definitions:
        raise ProjectionError('Missing source definition of ' + spelling)



def _simple_tag_alias(alias, expected, sources):
    """Only a witnessed object-like alias to exactly one struct/union tag.

    This is not general preprocessing. Every lexical definition in the source
    closure must have the same exact two-token expansion; any undef, function
    macro, extra tokens or conflict rejects this witness.
    """
    definitions = []
    pattern = re.compile(r'^[ \t]*#[ \t]*define[ \t]+' + re.escape(alias)
                         + r'(?=[ \t(]|$)([^\n]*)', re.M)
    undef = re.compile(r'^[ \t]*#[ \t]*undef[ \t]+' + re.escape(alias) + r'\b', re.M)
    for source in sources:
        # Preserve offsets/newlines while excluding comment/string pseudo-directives.
        masked = _LEX.sub(lambda m: re.sub(r'[^\n]', ' ', m[0])
                          if m[0].startswith(('/*', '//', '"', "'")) else m[0],
                          source['text'])
        if undef.search(masked):
            raise ProjectionError('Unsupported undef of type alias: ' + alias)
        for match in pattern.finditer(masked):
            raw = source['text'][match.start(1):match.end(1)]
            # Strings and continuations cannot be silently erased into an alias.
            lexical = [m[0] for m in _LEX.finditer(raw)
                       if not m[0].isspace() and not m[0].startswith(('/*', '//'))]
            if any(x.startswith(('\"', "'")) or '\\' in x for x in lexical):
                raise ProjectionError('Unsupported literal/continuation in type alias: ' + alias)
            previous = source['text'][:match.start()].rstrip(' \t\n')
            if previous.endswith('\\'):
                raise ProjectionError('Unsupported continued type alias directive: ' + alias)
            expansion = tuple(lexical)
            if not raw.startswith((' ', '\t')) or expansion != expected:
                raise ProjectionError('Unsupported/conflicting type alias: ' + alias)
            definitions.append({'source': source['path'], 'source_sha256': source['sha256'],
                                'span': [match.start(), match.end()],
                                'raw': source['text'][match.start():match.end()]})
    if not definitions:
        return None
    return {'alias': alias, 'expansion': list(expected), 'definitions': definitions}


def _matched_member_fields(fields, expected_fields, sources):
    witnesses = []
    for key, expected in expected_fields.items():
        actual = fields.get(key)
        if actual == expected:
            continue
        if (actual is None or len(actual) != 2 or actual[1] != key
                or len(expected) != 3 or expected[0] not in ('struct', 'union')
                or expected[2] != key or not _IDENT.fullmatch(actual[0])):
            return None
        witness = _simple_tag_alias(actual[0], expected[:2], sources)
        if witness is None:
            return None
        witnesses.append(witness)
    return witnesses

def _field_map(normalized, sources, needed):
    tokens = _tokens(normalized, c=True)
    nodes = _nodes(tokens)
    by_tag = {}
    for node in nodes:
        if node['tag']:
            if node['tag'] in by_tag:
                raise ProjectionError('Duplicate normalized composite tag: ' + node['tag'])
            by_tag[node['tag']] = node
    aliases = {}
    for i in range(len(tokens) - 4):
        values = [t[0] for t in tokens[i:i + 5]]
        if (values[0] == 'typedef' and values[1] in ('struct', 'union')
                and _IDENT.fullmatch(values[2]) and _IDENT.fullmatch(values[3])
                and values[4] == ';'):
            aliases.setdefault(values[2], set()).add(values[3])
    found = {}
    for parent in nodes:
        for name, declaration in _fields(tokens, parent).items():
            if name not in needed:
                continue
            if name in found:
                raise ProjectionError('Ambiguous normalized generated field: ' + name)
            if len(declaration) != 3 or declaration[0] not in ('struct', 'union'):
                raise ProjectionError('Unsupported generated member declaration: ' + name)
            child = by_tag.get(declaration[1])
            if child is None or child['kind'] != declaration[0] or not _ANON_TYPE.match(declaration[1]):
                raise ProjectionError('Generated field lacks anonymous composite definition: ' + name)
            child_fields = _fields(tokens, child)
            if not child_fields:
                raise ProjectionError('No supported child fields: ' + name)
            parent_aliases = aliases.get(parent['tag'], set())
            witnesses = []
            for source in sources:
                st = source['tokens']
                # Raw unrelated headers may have mutually exclusive brace forms.
                # Parse only sources with a syntactic definition witness for this
                # parent. Collision/static-name checks still cover every input.
                possible = False
                for si, token in enumerate(st):
                    if token[0] == '}':
                        tail = _attrs(st, si + 1)
                        if tail + 1 < len(st) and st[tail][0] in parent_aliases and st[tail + 1][0] == ';':
                            possible = True
                    elif token[0] in _KINDS:
                        tail = _attrs(st, si + 1)
                        if tail < len(st) and st[tail][0] == parent['tag']:
                            tail = _attrs(st, tail + 1)
                            if tail < len(st) and st[tail][0] == '{':
                                possible = True
                if not possible:
                    continue
                if 'nodes' not in source:
                    source['nodes'] = _nodes(st)
                for candidate in source['nodes']:
                    if candidate['kind'] != parent['kind']:
                        continue
                    if not ((candidate['tag'] and candidate['tag'] == parent['tag'])
                            or candidate['alias'] in parent_aliases):
                        continue
                    for member in source['nodes']:
                        if not (candidate['open'] < member['start'] < member['close'] < candidate['close']):
                            continue
                        if any(candidate['open'] < other['open'] < member['start'] < other['close'] < candidate['close']
                               for other in source['nodes']):
                            continue  # only direct unnamed members of this parent
                        if member['kind'] != child['kind'] or member['tag'] is not None or not member['anonymous']:
                            continue
                        fields = _fields(source['tokens'], member)
                        macro_witnesses = _matched_member_fields(fields, child_fields, sources)
                        if macro_witnesses is not None:
                            _check_packed_macro(candidate['spelling'], sources)
                            _check_packed_macro(member['spelling'], sources)
                            witnesses.append((source, candidate, member, macro_witnesses))
            if len(witnesses) != 1:
                raise ProjectionError(f'{name}: expected one original anonymous-member witness, got {len(witnesses)}')
            source, candidate, member, macro_witnesses = witnesses[0]
            found[name] = dict(parent_tag=parent['tag'], child_tag=child['tag'],
                               members=sorted(child_fields), source=source['path'],
                               source_sha256=source['sha256'],
                               source_parent_alias=candidate['alias'],
                               source_member_span=[source['tokens'][member['start']][1],
                                                   source['tokens'][member['close']][2]],
                               normalized_declaration=' '.join(declaration) + ';',
                               simple_type_macro_witnesses=macro_witnesses)
    missing = needed - found.keys()
    if missing:
        raise ProjectionError('Missing normalized generated declarations: ' + ', '.join(sorted(missing)))
    return found


def project_with_audit(body, normalized_c, source_texts):
    """Return (projected_text, source-bound edit metadata), or fail closed.

    ``body`` may contain one contract or the complete concrete importer sidecar.
    Raw source guards are lexical witnesses only: normalized_c must come from the
    exact enabled source profile. Unknown anonymous-type spellings and renamed
    static symbols are rejected; this helper does not infer a replacement type.
    """
    sources = _sources(source_texts)
    tokens = _tokens(body)
    names = {t[0] for t in tokens}
    needed = {name for name in names if _GENERATED.fullmatch(name)}
    original_names = {t[0] for source in sources for t in _tokens(source['text']) if _IDENT.fullmatch(t[0])}
    collisions = needed & original_names
    if collisions:
        raise ProjectionError('Generated identifier collides with original C: ' + ', '.join(sorted(collisions)))
    anon_types = sorted(name for name in names if _ANON_TYPE.match(name))
    if anon_types:
        raise ProjectionError('Unsupported anonymous composite/enum type spelling: ' + ', '.join(anon_types))
    # A generated static name cannot be looked up by the importer on original C.
    code_tokens = _tokens(normalized_c, c=True)
    code = ' '.join(t[0] for t in code_tokens)
    statics = set(re.findall(r'\bstatic\s+[^;{}]*?\b([A-Za-z_]\w*)\s*\([^;{}]*\)\s*(?:\{|;)', code))
    original_statics = set()
    for source in sources:
        original_code = ' '.join(t[0] for t in source['tokens'])
        original_statics.update(re.findall(r'\bstatic\s+[^;{}]*?\b([A-Za-z_]\w*)\s*\([^;{}]*\)\s*(?:\{|;)', original_code))
    renamed = (statics & names) - original_statics
    if renamed:
        raise ProjectionError('Unsupported normalized static rename: ' + ', '.join(sorted(renamed)))
    mapping = _field_map(normalized_c, sources, needed) if needed else {}
    edits = []
    for i, token in enumerate(tokens):
        name, start, end = token
        if name not in needed:
            continue
        if (i == 0 or i + 2 >= len(tokens) or tokens[i - 1][0] not in ('.', '->')
                or tokens[i + 1][0] != '.' or tokens[i + 2][0] not in mapping[name]['members']):
            raise ProjectionError('Unsupported generated field occurrence: ' + name)
        edits.append(dict(start=start, end=tokens[i + 1][2], old=body[start:tokens[i + 1][2]],
                          new='', generated_field=name, promoted_field=tokens[i + 2][0]))
    projected = body
    for edit in reversed(edits):
        projected = projected[:edit['start']] + edit['new'] + projected[edit['end']:]
    return projected, dict(input_sha256=_sha(body), output_sha256=_sha(projected),
                           normalized_sha256=_sha(normalized_c),
                           source_inputs={s['path']: s['sha256'] for s in sources},
                           generated_fields=mapping, edits=edits,
                           limitation='Spelling projection only; final import/typecheck and effective-contract comparison required')


def project(body, normalized_c, source_texts):
    """Return only projected text; see project_with_audit for exact edit metadata."""
    return project_with_audit(body, normalized_c, source_texts)[0]
