#!/usr/bin/env python3
"""Conservative candidate-frame census. Unknown effects remain unspecified, never pure.

This source-level pass does not issue proof certificates or invent input requirements.
It preserves existing annotations. See ALL_FUNCTION_CONTRACTS.md for the supported
inference subset, library assumptions and validation limits.
"""
import argparse
from collections import Counter, defaultdict
from dataclasses import dataclass, field
import hashlib
import importlib.util
import json
from pathlib import Path
import re

from tree_sitter import Language, Parser
import tree_sitter_c

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
PARSER = Parser(Language(tree_sitter_c.language()))
spec = importlib.util.spec_from_file_location('contract_inventory', HERE / 'inventory.py')
inventory = importlib.util.module_from_spec(spec)
spec.loader.exec_module(inventory)

# These are library semantics, not an inference from pointer constness. Local
# definitions and incompatible macro overrides take precedence over this list.
READ_LIBRARY = set('memcmp memchr strlen strcmp strncmp strcasecmp strncasecmp '
                   'strchr strrchr strstr strspn strcspn isalnum isalpha isascii '
                   'isblank iscntrl isdigit isgraph islower isprint ispunct isspace '
                   'isupper isxdigit tolower toupper abs labs llabs'.split())
WRITE_LIBRARY = set('memcpy memmove memset strcpy strncpy strcat strncat'.split())
EFFECT_ONLY_OBSTACLES = {'global_nested_or_unresolved_write', 'local_static_or_extern_state',
                         'shadowed_local_names', 'shadowed_parameter_names'}
OS_ALIAS = { 'os' + name[0].upper() + name[1:]: name
             for name in READ_LIBRARY | WRITE_LIBRARY }


def text(node):
    return node.text.decode('latin1') if node is not None else ''


def walk(node):
    yield node
    for child in node.named_children:
        yield from walk(child)


def unparen(node):
    while node is not None and node.type == 'parenthesized_expression':
        node = node.named_children[0]
    return node


def declared_name(node):
    while node is not None:
        if node.type in ('identifier', 'type_identifier'):
            return text(node)
        node = node.child_by_field_name('declarator')
    return None


def function_declarator(node):
    while node is not None:
        if node.type == 'function_declarator':
            return node
        node = node.child_by_field_name('declarator')
    return None


def parameters(declarator):
    result = []
    for node in declarator.child_by_field_name('parameters').named_children:
        if node.type != 'parameter_declaration':
            continue
        name = declared_name(node.child_by_field_name('declarator'))
        if name:
            result.append((name, '*' in text(node) or '[' in text(node)))
    return result


def prior_contract(data, offset):
    """Find an immediately attached ACSL contract, allowing annotation-only guards."""
    prefix = data[:offset].decode('latin1')
    matches = list(re.finditer(r'/\*@.*?\*/|//@[^\n]*', prefix, re.S))
    if not matches:
        return False
    candidate = matches[-1]
    tail = prefix[candidate.end():]
    tail = re.sub(r'/\*.*?\*/|//[^\n]*', '', tail, flags=re.S)
    tail = re.sub(r'^\s*#(?:if|ifdef|ifndef|elif|else|endif)[^\n]*', '', tail, flags=re.M)
    return not tail.strip() and bool(re.search(
        r'\b(?:requires|ensures|assigns|terminates|exits|behavior)\b', candidate[0]))


@dataclass
class Function:
    identity: str
    file: str
    name: str
    start: int
    node: object
    params: list
    static: bool
    existing: bool
    local_effects: set = field(default_factory=set)  # (parameter index, suffix)
    calls: list = field(default_factory=list)       # (name, argument nodes)
    reasons: set = field(default_factory=set)
    loops: bool = False
    effects: set = field(default_factory=set)
    unknown: bool = False
    exits: bool = True
    terminates: bool = False
    locals: dict = field(default_factory=dict)
    aliases: dict = field(default_factory=dict)
    rebound: set = field(default_factory=set)
    conditional: bool = False


class Analyzer:
    def __init__(self, sources, functions):
        self.sources = sources
        self.functions = functions
        self.symbols = defaultdict(list)
        for fn in functions:
            self.symbols[fn.name].append(fn)
        self.macros = defaultdict(set)
        self.macro_functionlike = defaultdict(set)
        macro_sources = list(sources.values())
        common = ROOT.parent / 'Common'
        if common.is_dir():
            macro_sources += [p.read_bytes() for p in common.glob('*.h')]
        for data in macro_sources:
            joined = re.sub(rb'\\\r?\n', b' ', data).decode('latin1')
            for m in re.finditer(r'^\s*#\s*define\s+(\w+)(\([^\n]*?\))?[ \t]+([^\n]*)', joined, re.M):
                self.macros[m[1]].add(m[3].strip())
                self.macro_functionlike[m[1]].add(bool(m[2]))
        self.macro_purity = {}

    def pure_macro(self, name, active=(), called=False):
        key = (name, called)
        if key in self.macro_purity:
            return self.macro_purity[key]
        if name in active:
            return False
        if name not in self.macros:
            return (name in READ_LIBRARY and name not in self.symbols) or name in ('sizeof', '_Alignof')
        if called and self.macro_functionlike[name] != {True}:
            # An object-like alias is pure as a value, but invoking that value
            # may call sprintf, malloc, a callback, etc. Resolve the callee.
            return self.macro_functionlike[name] == {False} and all(
                re.fullmatch(r'\w+', body) and
                self.pure_macro(body, active + (name,), called=True)
                for body in self.macros[name])
        for body in self.macros[name]:
            tree = PARSER.parse(('void __macro_probe(void) { ' + body + '; }').encode('latin1'))
            if tree.root_node.has_error:
                return False
            for n in walk(tree.root_node):
                if n.type in ('assignment_expression', 'update_expression', 'for_statement',
                              'while_statement', 'do_statement', 'goto_statement',
                              'return_statement') or 'asm' in n.type:
                    return False
                if n.type == 'call_expression':
                    target = unparen(n.child_by_field_name('function'))
                    if target.type != 'identifier' or not self.pure_macro(text(target), active + (name,), called=True):
                        return False
                if n.type == 'identifier' and text(n) in self.macros and text(n) != name:
                    if not self.pure_macro(text(n), active + (name,)):
                        return False
        self.macro_purity[key] = True
        return True

    def library(self, name):
        if name in self.symbols:
            return None
        if name in READ_LIBRARY and name not in self.macros:
            return 'read'
        if name in WRITE_LIBRARY and name not in self.macros:
            return 'write'
        if name in OS_ALIAS:
            target = OS_ALIAS[name]
            # Only the ordinary simple Common aliases are recognized.
            allowed = self.macros.get(name, set())
            if allowed and all(re.fullmatch(r'(?:\(void\)\s*)?' + target +
                    r'\([\w, \t]*\)', body) for body in allowed):
                return 'read' if target in READ_LIBRARY else 'write'
        if name in self.macros and self.pure_macro(name, called=True):
            return 'read'
        return None

    def pointer(self, fn, node, active=()):
        """Return ('param', index), ('local', name), or None for unknown storage."""
        node = unparen(node)
        if node is None:
            return None
        if node.type == 'identifier':
            name = text(node)
            if name in fn.rebound:
                return None
            for index, (parameter, pointer) in enumerate(fn.params):
                if name == parameter:
                    return ('param', index) if pointer else None
            if name in fn.aliases and name not in active:
                return self.pointer(fn, fn.aliases[name], active + (name,))
            if fn.locals.get(name) == 'array':
                return ('local', name)
            return None
        if node.type == 'cast_expression':
            return self.pointer(fn, node.child_by_field_name('value'), active)
        if node.type == 'binary_expression' and text(node.child_by_field_name('operator')) in ('+', '-'):
            left = self.pointer(fn, node.child_by_field_name('left'), active)
            right = self.pointer(fn, node.child_by_field_name('right'), active)
            if left is not None and right is None:
                return left
            return None
        if node.type == 'pointer_expression' and text(node.child_by_field_name('operator')) == '&':
            kind, effect = self.lvalue(fn, node.child_by_field_name('argument'))
            if kind == 'local':
                return ('local', 'address')
            if kind == 'effect':
                return ('param', effect[0])
        return None

    def lvalue(self, fn, node):
        node = unparen(node)
        if node is None:
            return 'unknown', None
        if node.type == 'identifier':
            name = text(node)
            if name in fn.locals or name in dict(fn.params):
                return 'local', None
            return 'unknown', None  # global/MMIO/static state needs visibility/ownership review
        if node.type == 'field_expression':
            arg = node.child_by_field_name('argument')
            op = text(node.child_by_field_name('operator'))
            member = text(node.child_by_field_name('field'))
            if op == '.':
                kind, effect = self.lvalue(fn, arg)
                if kind == 'effect' and effect[1] != '[..]':
                    return kind, (effect[0], effect[1] + '.' + member)
                return kind, effect
            origin = self.pointer(fn, arg)
            if origin is None:
                return 'unknown', None
            if origin[0] == 'local':
                return 'local', None
            direct = unparen(arg).type == 'identifier' and text(unparen(arg)) in dict(fn.params)
            suffix = '->' + member if direct and not fn.conditional else '[..]'
            return 'effect', (origin[1], suffix)
        if node.type == 'subscript_expression':
            origin = self.pointer(fn, node.child_by_field_name('argument'))
        elif node.type == 'pointer_expression' and text(node.child_by_field_name('operator')) == '*':
            origin = self.pointer(fn, node.child_by_field_name('argument'))
        else:
            return 'unknown', None
        if origin is None:
            return 'unknown', None
        return ('local', None) if origin[0] == 'local' else ('effect', (origin[1], '[..]'))

    def inspect(self, fn):
        body = fn.node.child_by_field_name('body')
        if body.has_error:
            fn.reasons.add('syntax_tree_error')
        nodes = list(walk(body))
        declarator = function_declarator(fn.node.child_by_field_name('declarator'))
        if any(n.type in ('call_expression', 'update_expression', 'assignment_expression')
               for n in walk(declarator.child_by_field_name('parameters'))):
            fn.reasons.add('effectful_parameter_declaration')
        fn.conditional = any(n.type.startswith('preproc_') for n in nodes)
        for n in nodes:
            if n.type == 'declaration':
                for d in n.children_by_field_name('declarator'):
                    name = declared_name(d)
                    if not name:
                        continue
                    value = d.child_by_field_name('value') if d.type == 'init_declarator' else None
                    declarator = d.child_by_field_name('declarator') if value is not None else d
                    kind = 'array' if '[' in text(declarator) else 'pointer' if '*' in text(declarator) else 'value'
                    fn.locals[name] = kind
                    if kind == 'pointer' and value is not None:
                        fn.aliases[name] = value
                if any(text(c) in ('static', 'extern') for c in n.named_children):
                    fn.reasons.add('local_static_or_extern_state')
            if n.type in ('for_statement', 'while_statement', 'do_statement', 'goto_statement'):
                fn.loops = True
            if 'asm' in n.type or n.type in ('ERROR', 'seh_try_statement'):
                fn.reasons.add('assembly_or_unsupported_syntax')
            if n.type in ('assignment_expression', 'update_expression'):
                target = n.child_by_field_name('left') or n.child_by_field_name('argument')
                if unparen(target).type == 'identifier':
                    fn.rebound.add(text(unparen(target)))
            if n.type == 'pointer_expression' and text(n.child_by_field_name('operator')) == '&':
                target = unparen(n.child_by_field_name('argument'))
                if target.type == 'identifier':
                    fn.rebound.add(text(target))  # indirect mutation of a local pointer/parameter
        if len(fn.locals) != sum(1 for n in nodes if n.type == 'declaration'
                                for d in n.children_by_field_name('declarator') if declared_name(d)):
            fn.reasons.add('shadowed_local_names')
        if set(fn.locals) & set(dict(fn.params)):
            fn.reasons.add('shadowed_parameter_names')
        for n in nodes:
            if n.type in ('assignment_expression', 'update_expression'):
                target = n.child_by_field_name('left') or n.child_by_field_name('argument')
                kind, effect = self.lvalue(fn, target)
                if kind == 'effect':
                    fn.local_effects.add(effect)
                elif kind == 'unknown':
                    fn.reasons.add('global_nested_or_unresolved_write')
            if n.type == 'call_expression':
                callee = unparen(n.child_by_field_name('function'))
                name = text(callee)
                args = n.child_by_field_name('arguments').named_children
                if callee.type != 'identifier' or name in fn.locals or name in dict(fn.params):
                    fn.reasons.add('indirect_call')
                else:
                    fn.calls.append((name, args))
            if n.type in ('identifier', 'field_identifier') and text(n) in self.macros:
                parent = n.parent
                is_call = parent.type == 'call_expression' and parent.child_by_field_name('function') == n
                if n.type == 'field_identifier' or (not is_call and not parent.type.startswith('preproc_') and not self.pure_macro(text(n))):
                    fn.reasons.add('unresolved_expression_macro:' + text(n))
        fn.effects = set(fn.local_effects)
        fn.unknown = bool(fn.reasons)
        fn.exits = False

    def callees(self, fn, name):
        local = [f for f in self.symbols.get(name, []) if f.file == fn.file]
        return local or [f for f in self.symbols.get(name, []) if not f.static]

    def infer(self):
        for fn in self.functions:
            self.inspect(fn)
        # Monotone effect/unknown/exit closure; recursion alone does not invent writes.
        for _ in range(len(self.functions) + 1):
            changed = False
            for fn in self.functions:
                effects, unknown = set(fn.local_effects), bool(fn.reasons)
                exits = bool(fn.reasons - EFFECT_ONLY_OBSTACLES)
                for name, args in fn.calls:
                    library = self.library(name)
                    if library == 'read':
                        continue
                    if library == 'write':
                        origin = self.pointer(fn, args[0]) if args else None
                        if origin is None:
                            unknown = True
                        elif origin[0] == 'param':
                            effects.add((origin[1], '[..]'))
                        continue
                    callees = self.callees(fn, name)
                    if not callees:
                        unknown, exits = True, True
                    for callee in callees:
                        unknown |= callee.unknown
                        exits |= callee.exits
                        for index, suffix in callee.effects:
                            origin = self.pointer(fn, args[index]) if index < len(args) else None
                            if origin is None:
                                unknown = True
                            elif origin[0] == 'param':
                                # Keep a field only for a plain, stable actual pointer.
                                direct = (unparen(args[index]).type == 'identifier'
                                          and text(unparen(args[index])) in dict(fn.params)
                                          and len(callees) == 1)
                                effects.add((origin[1], suffix if direct else '[..]'))
                state = (effects, unknown, exits)
                if state != (fn.effects, fn.unknown, fn.exits):
                    fn.effects, fn.unknown, fn.exits = state
                    changed = True
            if not changed:
                break
        else:
            raise RuntimeError('Effect closure failed to converge')
        # Termination is deliberately only claimed for acyclic, loop-free bodies.
        for _ in range(len(self.functions) + 1):
            changed = False
            for fn in self.functions:
                if fn.terminates or fn.loops or fn.reasons - EFFECT_ONLY_OBSTACLES:
                    continue
                complete = True
                for name, _ in fn.calls:
                    callees = self.callees(fn, name)
                    if self.library(name):
                        continue
                    if not callees or not all(c.terminates for c in callees):
                        complete = False
                if complete:
                    fn.terminates = True
                    changed = True
            if not changed:
                break


def contract(functions, names, header=False):
    unknown = any(f.unknown for f in functions)
    terminates = all(f.terminates for f in functions)
    exits = any(f.exits for f in functions)
    effects = set().union(*(f.effects for f in functions))
    # A header may expose only a forward declaration, or a feature-disabled
    # layout. Byte-block frames do not require fields to be visible there.
    if len(functions) > 1 or header:
        effects = {(index, '[..]') for index, _ in effects}
    if any(index >= len(names) for index, _ in effects):
        unknown = True
    lines = ['/*@', '   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.',
             '   terminates \\' + ('true;' if terminates else 'false;'),
             '   exits \\' + ('true;' if exits else 'false;')]
    if unknown:
        lines += ['   //Write effects remain unresolved; no bounded assigns guarantee.']
        category = 'partial_unresolved_effects'
    elif not effects:
        lines += ['   assigns \\nothing;']
        category = 'read_only'
    else:
        blocks = {index for index, suffix in effects if suffix == '[..]'}
        locations = []
        for index, suffix in sorted(effects):
            if index in blocks and suffix != '[..]':
                continue
            locations.append('((char *)' + names[index] + ')[..]' if suffix == '[..]'
                             else names[index] + suffix)
        lines += ['   assigns ' + ', '.join(locations) + ';']
        category = 'bounded_parameter_effects'
    return '\n'.join(lines + ['*/', '']), category


def collect(sources, census):
    functions, declarations = [], []
    lookup = defaultdict(list)
    for item in census['functions']:
        lookup[(item['file'], item['name'])].append(item)
    for file, data in sources.items():
        tree = PARSER.parse(data)
        for node in walk(tree.root_node):
            if node.type == 'function_definition':
                decl = function_declarator(node.child_by_field_name('declarator'))
                if decl is None:
                    continue
                name = declared_name(decl)
                matches = lookup.get((file, name), [])
                if not matches:
                    continue
                item = min(matches, key=lambda x: abs(x['line'] - node.start_point.row - 1))
                functions.append(Function(item['id'], file, name, node.start_byte, node,
                    parameters(decl), any(text(c) == 'static' for c in node.named_children),
                    prior_contract(data, node.start_byte)))
            if node.type == 'declaration' and file.endswith('.h'):
                parent = node.parent
                if any(a.type in ('compound_statement', 'field_declaration_list')
                       for a in ancestors(parent)):
                    continue
                for d in node.children_by_field_name('declarator'):
                    decl = function_declarator(d)
                    if decl is None or decl.child_by_field_name('declarator').type != 'identifier':
                        continue
                    declarations.append({'file': file, 'name': declared_name(decl),
                        'start': node.start_byte, 'params': parameters(decl),
                        'existing': prior_contract(data, node.start_byte)})
    return functions, declarations


def ancestors(node):
    while node is not None:
        yield node
        node = node.parent


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--out', type=Path, required=True)
    ap.add_argument('--apply', action='store_true')
    args = ap.parse_args()
    out = args.out.resolve()
    out.mkdir(parents=True, exist_ok=False)
    census = inventory.source_inventory()
    sources = {name: (ROOT / name).read_bytes() for name in census['sources']}
    functions, declarations = collect(sources, census)
    identities = [f.identity for f in functions]
    missing = {f['id'] for f in census['functions']} - set(identities)
    duplicates = [i for i, count in Counter(identities).items() if count != 1]
    if duplicates:
        raise RuntimeError('Tree/inventory mismatch: ' + str({'missing': sorted(missing), 'duplicates': duplicates}))
    # Preprocessor branches can prevent a source-level parser from recovering a
    # definition. Retain its independently inventoried identity and give it only
    # a conservative partial contract; never infer purity from a missing body.
    for item in census['functions']:
        if item['id'] not in missing:
            continue
        data = sources[item['file']]
        try:
            decoded, encoding = data.decode('utf-8'), 'utf-8'
        except UnicodeDecodeError:
            decoded, encoding = data.decode('latin1'), 'latin1'
        offset = len(decoded[:item['start']].encode(encoding))
        stub = PARSER.parse((item['signature'] + ' {}').encode(encoding))
        node = next((n for n in walk(stub.root_node) if n.type == 'function_definition'), None)
        if node is None:
            raise RuntimeError('Cannot recover even the function signature: ' + item['id'])
        decl = function_declarator(node.child_by_field_name('declarator'))
        fn = Function(item['id'], item['file'], item['name'], offset, node,
                      parameters(decl), bool(re.search(r'\bstatic\b', item['signature'])),
                      prior_contract(data, offset))
        fn.reasons.add('unparsed_conditional_body')
        functions.append(fn)
    analyzer = Analyzer(sources, functions)
    analyzer.infer()
    existing_headers = {d['name'] for d in declarations if d['existing']}
    existing_names = {f.name for f in functions if f.existing and not f.static} | existing_headers
    changes = defaultdict(list)
    records = {}
    for fn in functions:
        covered = fn.existing or (not fn.static and fn.name in existing_headers)
        record = {'file': fn.file, 'function': fn.name, 'existing_contract': covered,
                  'direct_obstacles': sorted(fn.reasons), 'calls': sorted({n for n, _ in fn.calls}),
                  'unknown_effects': fn.unknown, 'terminates_candidate': fn.terminates,
                  'may_exit': fn.exits}
        if covered:
            record['category'] = 'preserved_existing'
        else:
            # Every definition gets its own annotation. Header contracts below
            # expose a common overapproximation for all external variants.
            annotation, category = contract([fn], [n for n, _ in fn.params])
            changes[fn.file].append((fn.start, annotation.encode()))
            record['category'] = category
        records[fn.identity] = record
    header_records = []
    for decl in declarations:
        candidates = [f for f in analyzer.symbols.get(decl['name'], []) if not f.static]
        if not candidates or decl['existing'] or decl['name'] in existing_names:
            continue
        if len({len(f.params) for f in candidates} | {len(decl['params'])}) != 1:
            header_records.append({**decl, 'status': 'signature_mismatch_not_changed'})
            continue
        annotation, category = contract(candidates, [n for n, _ in decl['params']], header=True)
        changes[decl['file']].append((decl['start'], annotation.encode()))
        header_records.append({**decl, 'status': category})
    modified = {}
    for file, edits in changes.items():
        data = sources[file]
        offsets = [i for i, _ in edits]
        if len(offsets) != len(set(offsets)):
            raise RuntimeError('Overlapping declaration edits: ' + file)
        for offset, annotation in sorted(edits, reverse=True):
            data = data[:offset] + annotation + data[offset:]
        modified[file] = data
    manifest = {'scope': 'Candidate annotation coverage only; no new function proof certificates',
                'inventory_functions': len(functions),
                'counts': dict(Counter(r['category'] for r in records.values())),
                'changed_files': len(modified), 'header_declarations': header_records,
                'functions': records,
                'before_sha256': {f: hashlib.sha256(b).hexdigest() for f, b in sources.items()},
                'after_sha256': {f: hashlib.sha256(modified.get(f, b)).hexdigest() for f, b in sources.items()}}
    (out / 'manifest.json').write_text(json.dumps(manifest, indent=2) + '\n')
    for file, data in modified.items():
        target = out / 'sources' / file
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
    if args.apply:
        for file, before in sources.items():
            if (ROOT / file).read_bytes() != before:
                raise RuntimeError('Source changed during analysis: ' + file)
        for file, data in modified.items():
            (ROOT / file).write_bytes(data)
    print(json.dumps({k: manifest[k] for k in ('inventory_functions', 'counts', 'changed_files')}, indent=2))


if __name__ == '__main__':
    main()
