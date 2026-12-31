#!/usr/bin/env python3
"""Lossless contract catalog and profile-resolved ACSL Importer runner.

Source templates retain C preprocessor conditions. NEVER pass .acsl.in files
directly to ACSL Importer: it ignores #if lines rather than interpreting them.
Normalize a checked source/profile first, then import into a contract-free copy.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
from types import SimpleNamespace

# Disable writes, not reads: runtime_inputs captures existing local bytecode.
sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"

import body_annotations

SPECS = Path(__file__).resolve().parents[1]
ROOT = SPECS.parents[2]
ANNOTATION = re.compile(r'/\*@.*?\*/|//@[^\n]*', re.S)
TOKENS = re.compile(r'"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'|/\*.*?\*/|//[^\n]*|\s+|.', re.S)
# Preserve lexeme boundaries; concatenating characters conflates a++ + b and
# a + ++b. Keep the comment scanner independent of this executable-token check.
C_LEXEMES = re.compile(r'''(?:u8|u|U|L)?"(?:\\.|[^"\\])*"|(?:u|U|L)?'(?:\\.|[^'\\])*'|/\*.*?\*/|//[^\n]*|\s+|[A-Za-z_][A-Za-z_0-9]*|(?:\d|\.\d)(?:[eEpP][+-]|[\w.])*|%:%:|>>=|<<=|\.\.\.|->|\+\+|--|<<|>>|<=|>=|==|!=|&&|\|\||\*=|/=|%=|\+=|-=|&=|\^=|\|=|\#\#|<:|:>|<%|%>|%:|.''', re.S)
CONTRACT = re.compile(r'(?:requires|ensures|assigns|terminates|exits|behavior|complete|disjoint|allocates|frees|decreases)\b')
SIGNATURE = re.compile(r'(?:[\w*]+\s+|\*\s*)+?(\w+)\s*\([^;{}]*\)\s*(?:;|\{)', re.S)
TRIVIA = re.compile(r'^(?:\s|#[^\n]*\n|/\*(?:(?!\*/).)*\*/|//[^\n]*(?:\n|$))*', re.S)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def annotation_api():
    # Also works for importlib consumers that do not register this module.
    return SimpleNamespace(**globals())


def read(path):
    return path.read_bytes().decode('utf-8', 'surrogateescape')


def encoded(text):
    return text.encode('utf-8', 'surrogateescape')


def c_tokens(text):
    return json.dumps([t[0] for t in C_LEXEMES.finditer(text)
                       if not t[0].isspace() and not t[0].startswith(('/*','//'))],
                      ensure_ascii=True, separators=(',', ':'))


def validate_catalog_shape(data):
    if data.get('schema_version') not in (1, 2, 3):
        raise ValueError('Unsupported catalog version')
    sources=set();templates=set()
    for e in data['entries']:
        if e['repository'] not in {'CycloneTCP','Common','CycloneCRYPTO'}:
            raise ValueError('Unsupported catalog repository')
        for key in ('source','template'):
            p=Path(e[key])
            if p.is_absolute() or '..' in p.parts:
                raise ValueError('Catalog paths must be confined relative paths')
        source=(ROOT.parent/e['repository']/e['source']).resolve()
        if source in sources or e['template'] in templates:
            raise ValueError('Duplicate catalog source/template binding: '+e['source'])
        sources.add(source);templates.add(e['template'])
        if e.get('storage') == 'sidecar-only':
            if len(e.get('anchors', [])) != len(e['contracts']):
                raise ValueError('External contract anchor census mismatch')
        elif e.get('storage', 'inline-mirror') != 'inline-mirror':
            raise ValueError('Unsupported contract storage')
    if data['source_count']!=len(data['entries']) or data['contract_site_count']!=sum(len(e['contracts']) for e in data['entries']):
        raise ValueError('Catalog census metadata mismatch')


def write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, ensure_ascii=True) + '\n')


def comments(text):
    # Lex strings before comments; comment delimiters in C literals are data.
    for token in TOKENS.finditer(text):
        value = token[0]
        if value.startswith(('/*@', '//@')):
            yield token.start(), token.end(), value


def clauses(comment):
    return comment[3:-2] if comment.startswith('/*') else comment[3:]


def semantic_prefix(body):
    body = re.sub(r'//[^\n]*', '', body)
    return re.sub(r'^\s*#.*', '', body, flags=re.M).strip()


def mask_attributes(signature):
    lexemes=list(C_LEXEMES.finditer(signature));spans=[];i=0
    while i<len(lexemes):
        token=lexemes[i]
        if token[0]!='__attribute__':
            i+=1;continue
        start=token.start();i+=1
        while i<len(lexemes) and lexemes[i][0].isspace():i+=1
        if i==len(lexemes) or lexemes[i][0]!='(':
            raise ValueError('Malformed attribute in function declaration')
        depth=0
        while i<len(lexemes):
            value=lexemes[i][0]
            if value=='(':depth+=1
            elif value==')':depth-=1
            end=lexemes[i].end();i+=1
            if depth==0:break
        if depth:raise ValueError('Unbalanced attribute in function declaration')
        spans.append((start,end))
    for start,end in reversed(spans):
        signature=signature[:start]+re.sub(r'[^\r\n]',' ',signature[start:end])+signature[end:]
    return signature


def extract(text):
    """Find attached function contracts; retain all other annotations untouched."""
    result = []
    for start, end, raw in comments(text):
        body = clauses(raw)
        if not CONTRACT.match(semantic_prefix(body)):
            continue
        tail = text[end:]
        trivia = TRIVIA.match(tail).end()
        match = SIGNATURE.match(tail, trivia)
        if not match:
            # Statement contracts are not function interfaces.
            continue
        signature = match[0]
        function = match[1]
        if '__attribute__' in signature:
            # Attribute arguments can contain parentheses and string literals.
            # Mask their balanced syntax only while identifying the declarator;
            # retain the original signature and all offsets in the catalog.
            masked = mask_attributes(signature)
            resolved = SIGNATURE.fullmatch(masked)
            if resolved is None:
                raise ValueError('Unsupported attributed function declarator')
            function = resolved[1]
        result.append(dict(start=start, end=end, line=text.count('\n', 0, start)+1,
                           function=function, signature=signature[:-1].strip(),
                           definition=signature.endswith('{'), body=body,
                           raw=raw, raw_sha256=sha(encoded(raw))))
    return result


def template(entries):
    lines = ['// ACSL Importer TEMPLATE. Resolve through import_contracts.py; do not import directly.',
             '// Guards, macro context and prototype parameter renaming are resolved before import.']
    for i, entry in enumerate(entries):
        lines += [f'// BEGIN CONTRACT {i}', f'function {entry["function"]}:',
                  '  contract:', entry['body'], f'// END CONTRACT {i}']
    return '\n'.join(lines) + '\n'


def template_bodies(text, entries):
    bodies = []
    for i, entry in enumerate(entries):
        prefix = f'// BEGIN CONTRACT {i}\nfunction {entry["function"]}:\n  contract:\n'
        suffix = f'\n// END CONTRACT {i}\n'
        if text.count(prefix) != 1 or text.count(suffix) != 1:
            raise ValueError(f'Invalid template structure for contract {i}')
        bodies.append(text.split(prefix, 1)[1].split(suffix, 1)[0])
    return bodies


def source_paths(root):
    for base, dirs, names in os.walk(root):
        dirs[:] = sorted(d for d in dirs if not d.startswith('.') and d not in {'proof', 'fixes'})
        for name in sorted(names):
            if Path(name).suffix in {'.c', '.h'}:
                yield Path(base) / name


def catalog_sources():
    sources = [('CycloneTCP', ROOT, p) for p in source_paths(ROOT)]
    for sibling in ('Common', 'CycloneCRYPTO'):
        parent = ROOT.parent / sibling
        if parent.is_dir():
            sources += [(sibling, parent, p) for p in source_paths(parent)]
    # Reusable proof/model C/H inputs; frozen investigation trees are deferred.
    for folder in ('', 'codebase', 'core', 'tcp', 'models', 'helpers'):
        base = ROOT / 'proof/frama-c' / folder
        if base.is_dir():
            sources += [('CycloneTCP', ROOT, p) for p in sorted(base.iterdir())
                        if p.is_file() and p.suffix in {'.c', '.h'}]
    for folder in ('models', 'helpers', 'config', 'codebase/contexts', 'codebase/strategies'):
        base = ROOT / 'proof/frama-c' / folder
        if base.is_dir():
            sources += [('CycloneTCP', ROOT, p) for p in sorted(base.rglob('*'))
                        if p.is_file() and p.suffix in {'.c', '.h'}]
    return list({source:(repository,root,source) for repository,root,source in sources}.values())


def export_catalog(args):
    destination = args.destination.resolve()
    if (destination/'catalog.json').exists():
        previous=json.loads((destination/'catalog.json').read_text())
        if any(e.get('storage') == 'sidecar-only' for e in previous['entries']):
            raise ValueError('Cannot export inline sources over sidecar-only contracts; publish a checked successor instead')
    entries = []
    sources=catalog_sources()
    seen = set()
    for repository, root, source in sources:
        if source in seen:
            continue
        seen.add(source)
        text = read(source)
        contracts = extract(text)
        if not contracts:
            continue
        rel = source.relative_to(root).as_posix()
        target = Path(repository) / (rel + '.acsl.in')
        out = destination / target
        out.parent.mkdir(parents=True, exist_ok=True)
        data = encoded(template(contracts))
        out.write_bytes(data)
        entries.append(dict(repository=repository, source=rel,
                            source_sha256=sha(encoded(text)),
                            source_tokens_sha256=sha(encoded(''.join(t[0] for t in TOKENS.finditer(text)
                                if not t[0].isspace() and not t[0].startswith(('/*', '//'))))),
                            template=target.as_posix(), template_sha256=sha(data),
                            contracts=[{k:v for k,v in c.items() if k not in ('body', 'raw')} for c in contracts]))
    fragments = []
    # This reusable fragment has an explicit, source-bound function identity;
    # do not guess identities of unreviewed .acsl files by their filenames.
    source = ROOT / 'proof/frama-c/codebase/asn1-read-tag.acsl'
    if source.is_file():
        raw = read(source).strip()
        if not (raw.startswith('/*@') and raw.endswith('*/')):
            raise ValueError('Unexpected ASN.1 fragment format')
        target = Path('fragments/asn1ReadTag.acsl')
        path = destination / target
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(encoded('function asn1ReadTag:\n  contract:\n'+clauses(raw)+'\n'))
        fragments.append(dict(source=str(source.relative_to(ROOT)),
            source_sha256=sha(source.read_bytes()), function='asn1ReadTag',
            template=target.as_posix(), template_sha256=sha(path.read_bytes()),
            status='unreviewed modular candidate; callee closure remains incomplete'))
    result = dict(schema_version=1, format='profile-resolved-acsl-importer',
                  source_mirrors='retained for legacy runners; checked before imported runs',
                  reviewed_status='unchanged; conversion is not proof or acceptance',
                  source_count=len(entries), contract_site_count=sum(len(e['contracts']) for e in entries),
                  entries=entries, fragments=fragments)
    write_json(destination / 'catalog.json', result)
    print(json.dumps({k:v for k,v in result.items() if k != 'entries'}))


def check_catalog(args):
    catalog = args.catalog.resolve()
    data = json.loads(catalog.read_text())
    validate_catalog_shape(data)
    known={(e['repository'],e['source']) for e in data['entries']}
    for repository,root,source in catalog_sources():
        if (repository,source.relative_to(root).as_posix()) not in known:
            raw=source.read_bytes()
            if b'/*@' in raw or b'//@' in raw:
                text=raw.decode('utf-8','surrogateescape')
                if extract(text):
                    raise ValueError('Uncatalogued function contracts: '+str(source))
                if data['schema_version']>=3 and not source.relative_to(root).as_posix().startswith('proof/'):
                    if any(k!='ghost' for s,e,r,k in body_annotations.noninterfaces(annotation_api(),text)):
                        raise ValueError('Uncatalogued body/global annotations: '+str(source))
    checked = 0
    for entry in data['entries']:
        source = ROOT.parent / entry['repository'] / entry['source']
        text = read(source)
        expected = entry['contracts']
        sidecar = catalog.parent / entry['template']
        if sha(encoded(text)) != entry['source_sha256']:
            raise ValueError(f'Stale source binding: {source}')
        if sha(sidecar.read_bytes()) != entry['template_sha256']:
            raise ValueError(f'Unpublished template edit: {sidecar}')
        text=annotated_source(entry, text, read(sidecar))
        actual = extract(text)
        if len(actual) != len(expected):
            raise ValueError(f'Contract census changed: {source}')
        if body_annotations.interface_template(read(sidecar)) != template(actual):
            raise ValueError(f'Unconsumed or altered template content: {sidecar}')
        for a, e, body in zip(actual, expected, template_bodies(read(sidecar), expected)):
            if {k:v for k,v in a.items() if k not in ('body','raw')} != e or a['body'] != body:
                raise ValueError(f'Contract mismatch: {source}:{e["line"]}')
            checked += 1
    for f in data.get('fragments', []):
        source=ROOT/f['source']; sidecar=catalog.parent/f['template']
        if sha(source.read_bytes()) != f['source_sha256'] or sha(sidecar.read_bytes()) != f['template_sha256']:
            raise ValueError('Stale standalone fragment: '+f['source'])
        expected='function '+f['function']+':\n  contract:\n'+clauses(read(source).strip())+'\n'
        if read(sidecar) != expected:
            raise ValueError('Standalone fragment differs from source: '+f['source'])
    print(json.dumps({'sources_checked': len(data['entries']), 'contract_sites_checked': checked}))


def annotated_source(entry, source_text, sidecar_text):
    """Reconstruct the exact pre-externalization frontend, never production C/H."""
    if sha(encoded(source_text)) != entry['source_sha256']:
        raise ValueError('Stale source binding: '+entry['source'])
    if sha(encoded(sidecar_text)) != entry['template_sha256']:
        raise ValueError('Unpublished template edit: '+entry['template'])
    source_text=body_annotations.restore_layer(annotation_api(),entry,source_text,sidecar_text)
    bodies=template_bodies(sidecar_text, entry['contracts'])
    if entry.get('storage') != 'sidecar-only':
        return source_text
    if extract(source_text):
        raise ValueError('Inline function contract reintroduced: '+entry['source'])
    if sha(encoded(c_tokens(source_text))) != entry['source_lexemes_sha256']:
        raise ValueError('External source executable tokens changed: '+entry['source'])
    anchors=entry['anchors']
    last_end=0
    for anchor in anchors:
        start,end=anchor['start'],anchor['end']
        if not (isinstance(start,int) and isinstance(end,int) and last_end <= start <= end <= len(source_text)):
            raise ValueError('Invalid external contract anchor')
        if source_text[start:end] != anchor['replacement']:
            raise ValueError('External contract anchor content changed')
        if anchor['style'] not in ('block','line'):
            raise ValueError('Unknown annotation style')
        last_end=end
    text=source_text
    for anchor,body in reversed(list(zip(anchors,bodies))):
        raw='/*@'+body+'*/' if anchor['style']=='block' else '//@'+body
        replacement=anchor['prefix']+raw+anchor['suffix']
        text=text[:anchor['start']]+replacement+text[anchor['end']:]
    if sha(encoded(text)) != entry['annotated_source_sha256']:
        raise ValueError('Sidecar reconstruction differs from pinned annotated source: '+entry['source'])
    if c_tokens(text) != c_tokens(source_text):
        raise ValueError('Sidecar reconstruction changes executable tokens')
    return text


def externalized_source(entry, source_text, sidecar_text):
    """Return clean production text plus reversible sidecar binding metadata."""
    if entry.get('storage') == 'sidecar-only':
        raise ValueError('Source is already externalized')
    actual=extract(source_text)
    if template(actual) != sidecar_text:
        raise ValueError('Sidecar does not exactly preserve current contracts')
    if [{k:v for k,v in c.items() if k not in ('body','raw')} for c in actual] != entry['contracts']:
        raise ValueError('Contract spans changed before externalization')
    pieces=[]; anchors=[]; cursor=0; length=0
    for contract in actual:
        start,end=contract['start'],contract['end']
        line_start=source_text.rfind('\n',0,start)+1
        logical_start=line_start
        while logical_start:
            previous_start=source_text.rfind('\n',0,logical_start-1)+1
            previous_line=source_text[previous_start:logical_start]
            if not re.search(r'\\[ \t]*\r?\n$',previous_line):
                break
            logical_start=previous_start
        if source_text[logical_start:start].lstrip().startswith('#'):
            raise ValueError('Function contract is embedded in a preprocessor directive')
        if not source_text[line_start:start].strip():
            start=line_start
        else:
            # A qualifier can precede a contract on the same line. Include its
            # separator in the reversible span rather than leaving trailing spaces.
            while start > line_start and source_text[start-1] in ' \t':
                start-=1
        line_end=source_text.find('\n',end)
        if line_end >= 0 and not source_text[end:line_end].strip():
            end=line_end+1
        if start < cursor:
            raise ValueError('Overlapping removal spans')
        prefix=source_text[cursor:start]; pieces.append(prefix); length+=len(prefix)
        # Newlines affect directive boundaries, line splicing and __LINE__.
        # Keep them even though a token-only comparison ignores whitespace.
        replacement=''.join(m[0] for m in re.finditer(r'\\\r?\n|\r?\n',source_text[start:end]))
        if not replacement and start and end<len(source_text) and not source_text[start-1].isspace() and not source_text[end].isspace():
            replacement=' '
        anchors.append(dict(start=length,end=length+len(replacement),replacement=replacement,
                            prefix=source_text[start:contract['start']],suffix=source_text[contract['end']:end],
                            style='block' if contract['raw'].startswith('/*') else 'line'))
        pieces.append(replacement);length+=len(replacement);cursor=end
    pieces.append(source_text[cursor:]);clean=''.join(pieces)
    if c_tokens(clean) != c_tokens(source_text):
        raise ValueError('Removing contracts changes executable tokens')
    result=dict(entry,storage='sidecar-only',anchors=anchors,
                annotated_source_sha256=entry['source_sha256'],source_sha256=sha(encoded(clean)),
                source_lexemes_sha256=sha(encoded(c_tokens(clean))),
                source_lexemes_method='C_LEXEMES JSON token array v1; legacy source_tokens_sha256 retained as historical')
    if annotated_source(result,clean,sidecar_text) != source_text:
        raise ValueError('Externalization is not byte-reversible')
    return clean,result


def externalize_catalog(args):
    """Prepare immutable before/after files, then replace production mirrors.

    A fresh output directory holds a complete recovery plan before any mutation.
    Resume only matching before/after hashes; interrupted multi-file application
    is explicit and recoverable, not advertised as filesystem-wide atomicity.
    """
    catalog=args.catalog.resolve()
    out=external_output(args.out, allow_existing=args.resume)
    if args.resume:
        plan=json.loads((out/'plan.json').read_text())
        if plan['catalog'] != str(catalog):
            raise ValueError('Resume catalog differs from prepared plan')
    else:
        check_catalog(argparse.Namespace(catalog=catalog))
        out.mkdir(parents=True,exist_ok=False)
        data=json.loads(catalog.read_text());entries=[];files=[]
        for entry in data['entries']:
            if entry['source'].startswith('proof/') or entry.get('storage') == 'sidecar-only':
                entries.append(entry);continue
            source=ROOT.parent/entry['repository']/entry['source']
            text=read(source);sidecar=catalog.parent/entry['template']
            clean,updated=externalized_source(entry,text,read(sidecar))
            entries.append(updated)
            relative=Path(entry['repository'])/entry['source']
            for stage,content in [('before',encoded(text)),('after',encoded(clean))]:
                target=out/stage/relative;target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(content)
            files.append(dict(path=str(source),before=str(out/'before'/relative),after=str(out/'after'/relative),
                              before_sha256=entry['source_sha256'],after_sha256=updated['source_sha256'],
                              contract_sites=len(entry['contracts'])))
        successor=dict(data,schema_version=2,entries=entries,
                       source_mirrors='production interfaces live only in sidecars; proof fixtures/models retain inline compatibility',
                       externalization='Exact reconstruction of prior annotated views; no semantic proof promotion')
        (out/'catalog-before.json').write_bytes(catalog.read_bytes())
        write_json(out/'catalog-after.json',successor)
        files.append(dict(path=str(catalog),before=str(out/'catalog-before.json'),after=str(out/'catalog-after.json'),
                          before_sha256=sha(catalog.read_bytes()),after_sha256=sha((out/'catalog-after.json').read_bytes())))
        plan=dict(schema_version=1,catalog=str(catalog),files=files,
                  templates={str(catalog.parent/e['template']):e['template_sha256'] for e in data['entries']},
                  scope='Production function contracts; body annotations, proof fixtures and sealed evidence retained')
        write_json(out/'plan.json',plan)
    for path,expected in plan['templates'].items():
        if sha(Path(path).read_bytes())!=expected:
            raise ValueError('Template changed during migration: '+path)
    # Validate all inputs and recovery payloads before writing any file.
    for item in plan['files']:
        for kind in ('before','after'):
            if sha(Path(item[kind]).read_bytes()) != item[kind+'_sha256']:
                raise ValueError('Changed recovery payload')
        if sha(Path(item['path']).read_bytes()) not in (item['before_sha256'],item['after_sha256']):
            raise ValueError('Concurrent source edit: '+item['path'])
    for item in plan['files']:
        path=Path(item['path'])
        if sha(path.read_bytes())==item['after_sha256']:
            continue
        if sha(path.read_bytes())!=item['before_sha256']:
            raise ValueError('Concurrent source edit: '+str(path))
        # Preserve modes; same-directory replace prevents a partially written C file.
        fd,name=tempfile.mkstemp(prefix='.contract-migration-',dir=path.parent)
        temporary=Path(name)
        with os.fdopen(fd,'wb') as stream:
            stream.write(Path(item['after']).read_bytes());stream.flush();os.fsync(stream.fileno())
        temporary.chmod(path.stat().st_mode)
        temporary.replace(path)
    check_catalog(argparse.Namespace(catalog=catalog))
    receipt=dict(source_files=len(plan['files'])-1,contract_sites=sum(i.get('contract_sites',0) for i in plan['files']),
                 plan_sha256=sha((out/'plan.json').read_bytes()),sidecar_bytes_unchanged=True,
                 executable_lexemes_unchanged=True,reviewed=False,accepted=False)
    write_json(out/'completion.json',receipt);print(json.dumps(receipt))


def resolve_normalized(source, output):
    text = read(source)
    entries = extract(text)
    if not entries:
        raise ValueError('No function contracts found; refusing an empty import')
    specifications = []
    names = set()
    for e in entries:
        if re.search(r'^\s*#', e['body'], re.M):
            raise ValueError('Unresolved preprocessor directives in normalized contract')
        if e['function'] in names:
            raise ValueError('Multiple normalized contract sites for ' + e['function'] + '; merge first')
        names.add(e['function'])
        specifications.append(f'function {e["function"]}:\n  contract:\n{e["body"]}\n')
    stripped = text
    for e in reversed(entries):
        stripped = stripped[:e['start']] + '\n' * stripped[e['start']:e['end']].count('\n') + stripped[e['end']:]
    output.mkdir(parents=True, exist_ok=False)
    (output / 'translation.c').write_bytes(encoded(stripped))
    (output / 'contracts.acsl').write_bytes(encoded('\n'.join(specifications)))
    write_json(output / 'consumption.json', dict(
        original_normalized_sha256=sha(encoded(text)),
        stripped_sha256=sha(encoded(stripped)),
        imported_sha256=sha((output / 'contracts.acsl').read_bytes()),
        contract_sites=[{k:v for k,v in e.items() if k not in ('body', 'raw')} for e in entries],
        retained_body_annotations=True,
        statement='All normalized function contracts removed before import; body/logic annotations retained.'))
    return entries


def externalize_annotations(args):
    """Plan and apply the reversible body/global layer; ghost C stays explicit."""
    catalog=args.catalog.resolve();out=external_output(args.out,allow_existing=args.resume)
    if args.resume:
        plan=json.loads((out/'plan.json').read_text())
        if plan['catalog']!=str(catalog): raise ValueError('Resume catalog mismatch')
    else:
        check_catalog(argparse.Namespace(catalog=catalog))
        out.mkdir(parents=True,exist_ok=False)
        data=json.loads(catalog.read_text());entries=data['entries'];files=[]
        known={(e['repository'],e['source']):e for e in entries}
        def capture(path,before,after,relative):
            for stage,content in [('before',before),('after',after)]:
                target=out/stage/relative;target.parent.mkdir(parents=True,exist_ok=True)
                if content is not None: target.write_bytes(content)
            files.append(dict(path=str(path),before=str(out/'before'/relative),after=str(out/'after'/relative),
                before_sha256=sha(before) if before is not None else None,after_sha256=sha(after)))
        count=0;changed_sources=0
        for repository in ('CycloneTCP','Common','CycloneCRYPTO'):
            root=ROOT.parent/repository
            if not root.is_dir(): continue
            for source in source_paths(root):
                raw=source.read_bytes()
                if b'/*@' not in raw and b'//@' not in raw: continue
                text=read(source)
                sites=[s for s in body_annotations.noninterfaces(annotation_api(),text) if s[3]!='ghost']
                if not sites: continue
                relative=source.relative_to(root).as_posix();entry=known.get((repository,relative))
                if entry is None:
                    sidecar_text=template([])
                    entry=dict(repository=repository,source=relative,template=repository+'/'+relative+'.acsl.in',
                        contracts=[],storage='sidecar-only',anchors=[],source_sha256=sha(raw),
                        annotated_source_sha256=sha(raw),template_sha256=sha(encoded(sidecar_text)),
                        source_lexemes_sha256=sha(encoded(c_tokens(text))))
                    entries.append(entry);known[(repository,relative)]=entry
                    full=text
                else:
                    sidecar_text=read(catalog.parent/entry['template'])
                    full=annotated_source(entry,text,sidecar_text)
                clean,updated,new_template=body_annotations.externalize_layer(annotation_api(),entry,text,full,sidecar_text)
                entries[entries.index(entry)]=updated
                sidecar=catalog.parent/entry['template']
                capture(source,raw,encoded(clean),Path('sources')/repository/relative)
                capture(sidecar,sidecar.read_bytes() if sidecar.exists() else None,encoded(new_template),
                        Path('templates')/entry['template'])
                count+=len(sites);changed_sources+=1
        successor=dict(data,schema_version=3,entries=entries,source_count=len(entries),
            annotation_site_count=sum(len(e.get('annotation_layer',{}).get('sites',[])) for e in entries),
            source_mirrors='production interfaces, loops, assertions, calls and global logic are sidecar-only; ghost C bootstrap blocks and proof fixtures remain',
            externalization='Exact reversible profile frontend plus checked original-body ACSL import; no proof promotion')
        capture(catalog,catalog.read_bytes(),encoded(json.dumps(successor,indent=2,ensure_ascii=True)+'\n'),Path('catalog.json'))
        plan=dict(schema_version=1,catalog=str(catalog),files=files,source_files=changed_sources,
                  annotation_sites=count,scope='Production non-ghost body/global annotations; frozen evidence unchanged')
        write_json(out/'plan.json',plan)
    for item in plan['files']:
        for stage in ('before','after'):
            expected=item[stage+'_sha256'];path=Path(item[stage])
            if expected is not None and (not path.exists() or sha(path.read_bytes())!=expected):
                raise ValueError('Changed migration recovery payload')
        path=Path(item['path']);current=sha(path.read_bytes()) if path.exists() else None
        if current not in (item['before_sha256'],item['after_sha256']):
            raise ValueError('Concurrent source/template edit: '+str(path))
    for item in plan['files']:
        path=Path(item['path']);current=sha(path.read_bytes()) if path.exists() else None
        if current==item['after_sha256']:continue
        if current!=item['before_sha256']:raise ValueError('Concurrent migration edit: '+str(path))
        path.parent.mkdir(parents=True,exist_ok=True)
        fd,name=tempfile.mkstemp(prefix='.annotation-migration-',dir=path.parent)
        temporary=Path(name)
        with os.fdopen(fd,'wb') as stream:
            stream.write(Path(item['after']).read_bytes());stream.flush();os.fsync(stream.fileno())
        temporary.chmod(path.stat().st_mode if path.exists() else 0o644);temporary.replace(path)
    check_catalog(argparse.Namespace(catalog=catalog))
    result=dict(source_files=plan['source_files'],annotation_sites=plan['annotation_sites'],
                plan_sha256=sha((out/'plan.json').read_bytes()),reviewed=False,accepted=False,
                ghost_C='Retained as explicit bootstrap; importer does not provide ghost-C syntax')
    write_json(out/'completion.json',result);print(json.dumps(result))


def materialize_catalog(catalog, output):
    """Use sidecars to reconstruct a disposable compatibility frontend.

    Unannotated production inputs are read-only symlinks. Annotated inputs are
    copied and their interfaces are reconstructed from the checked sidecars.
    Neither original code nor historical evidence is edited.
    """
    data=json.loads(catalog.read_text())
    validate_catalog_shape(data)
    output.mkdir(parents=True, exist_ok=False)
    replacements={}
    for repository in ('CycloneTCP', 'Common', 'CycloneCRYPTO', 'CycloneSSL'):
        root=ROOT.parent/repository
        if not root.is_dir():
            continue
        for source in source_paths(root):
            destination=output/repository/source.relative_to(root)
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.symlink_to(source)
    for entry in data['entries']:
        source=ROOT.parent/entry['repository']/entry['source']
        text=annotated_source(entry,read(source),read(catalog.parent/entry['template']))
        destination=output/entry['repository']/entry['source']
        destination.parent.mkdir(parents=True, exist_ok=True)
        if destination.is_symlink():
            destination.unlink()
        destination.write_bytes(encoded(text))
        expected=entry.get('annotated_source_sha256',entry['source_sha256'])
        if sha(destination.read_bytes())!=expected:
            raise ValueError('Canonical materialization differs from checked source: '+str(source))
        replacements[str(source)]=str(destination)
    write_json(output/'materialization.json', {'catalog_sha256':sha(catalog.read_bytes()),
        'sidecars_consumed':len(data['entries']), 'sources':replacements})
    return output


def strip_project_interfaces(catalog, view, active_sources=None):
    """Remove interfaces only from disposable project inputs, retaining libc."""
    names=set()
    stripped=[]
    data=json.loads(catalog.read_text());validate_catalog_shape(data)
    for entry in data['entries']:
        # Library-model origin/recognition must not change for Eva builtins.
        if entry['source'].startswith('proof/frama-c/models/'):
            continue
        path=view/entry['repository']/entry['source']
        if active_sources is not None and path.absolute() not in active_sources:
            continue
        text=read(path)
        original_tokens=c_tokens(text)
        for contract in reversed(entry['contracts']):
            names.add(contract['function'])
            start,end=contract['start'],contract['end']
            text=text[:start]+'\n'*text[start:end].count('\n')+text[end:]
        if c_tokens(text)!=original_tokens:
            raise ValueError('Interface removal changed executable tokens: '+str(path))
        path.write_bytes(encoded(text))
        stripped.append(str(path))
    return names,stripped


def project_import(normalized, names, output, retained_models=()):
    entries=extract(read(normalized))
    entries=[e for e in entries if e['function'] not in retained_models]
    renamed=[e['function'] for e in entries if e['function'] not in names and
             re.sub(r'_\d+$','',e['function']) in names]
    if renamed:
        raise ValueError('Normalized function renaming needs explicit original-source binding: '+', '.join(renamed))
    unknown=sorted({e['function'] for e in entries}-names)
    if unknown:
        raise ValueError('Unmapped normalized project contracts (explicit source binding required): '+', '.join(unknown))
    selected=[e for e in entries if e['function'] in names]
    if not selected:
        raise ValueError('No project interfaces selected for import')
    repeated={e['function'] for e in selected if sum(x['function']==e['function'] for x in selected)>1}
    if repeated:
        raise ValueError('Ambiguous merged project functions: '+', '.join(sorted(repeated)))
    output.write_bytes(encoded('\n'.join('function '+e['function']+':\n  contract:\n'+e['body']+'\n' for e in selected)))
    return selected


def model_overrides(sources, model_names):
    """Inspect the checked reconstructed sources before stripping interfaces."""
    return {c['function'] for p in sources for c in extract(read(Path(p)))
            if c['definition'] and c['function'] in model_names}


def retained_model_names(entries, view, active_sources):
    """Only a model in the actual frontend closure supplies retained clauses.

    Merely cataloguing an alternative model must never suppress a production
    declaration's imported contract.
    """
    active={p.absolute() for p in active_sources}
    return {c['function'] for e in entries
            if e['source'].startswith('proof/frama-c/models/')
            and any(p.absolute() in active for p in
                    (view/e['repository']/e['source'],ROOT.parent/e['repository']/e['source']))
            for c in e['contracts']}


def audit_sources(path, cwd):
    values=json.loads(path.read_text())['sources']
    names=values.keys() if isinstance(values,dict) else values
    result=set()
    for name in names:
        if name.startswith('FRAMAC_SHARE/'):
            result.add(Path('/'+name))  # stable virtual origin used by Frama's audit
            continue
        source=Path(name)
        result.add(source.absolute() if source.is_absolute() else (cwd/source).absolute())
    return result


def stable_dependencies(paths):
    return {p for p in paths if not any(part.startswith('__fc_machdep') and part.endswith('.dir')
                                       for part in p.parts)}


def remap_frontend(frontend, view):
    def path(value):
        resolved=(ROOT/value).absolute() if not Path(value).is_absolute() else Path(value)
        try:
            relative=resolved.resolve().relative_to(ROOT.parent)
        except ValueError:
            return value
        if '/proof/frama-c/models/' in '/'+relative.as_posix():
            return str(resolved)
        candidate=view/relative
        return str(candidate) if candidate.exists() else (str(resolved) if resolved.exists() else value)
    result=[]
    for flag in frontend:
        if not flag.startswith('-cpp-extra-args='):
            result.append(flag)
            continue
        tokens=shlex.split(flag.split('=',1)[1]); mapped=[]; next_path=False
        for token in tokens:
            if next_path:
                mapped.append(path(token));next_path=False
            elif token in ('-I','-iquote','-isystem','-idirafter','-include','-imacros'):
                mapped.append(token);next_path=True
            elif token.startswith('-I'):
                mapped.append('-I'+path(token[2:]))
            elif any(token.startswith(option) and token != option for option in
                     ('-iquote','-isystem','-idirafter','-include','-imacros')):
                option=next(option for option in ('-iquote','-isystem','-idirafter','-include','-imacros')
                            if token.startswith(option))
                mapped.extend([option,path(token[len(option):])])
            else:
                mapped.append(token)
        result.append('-cpp-extra-args='+shlex.join(mapped))
    return result


def external_output(path, allow_existing=False):
    path = path.resolve()
    if path == SPECS or SPECS in path.parents:
        raise ValueError('Evidence/output must be outside specs/')
    if path.exists() and not allow_existing:
        raise ValueError('Use a fresh output directory')
    return path


def recorded(command, out, cwd):
    write_json(out.with_suffix('.argv.json'), dict(argv=command, cwd=str(cwd)))
    with out.open('wb') as log:
        try:
            result = subprocess.run(command, cwd=cwd, stdout=log, stderr=subprocess.STDOUT, timeout=180)
        except subprocess.TimeoutExpired:
            write_json(out.with_suffix('.status.json'), dict(returncode=None, wall_timeout=180))
            raise ValueError(f'Command timed out; see {out}')
    write_json(out.with_suffix('.status.json'), dict(returncode=result.returncode))
    if result.returncode:
        raise ValueError(f'Command failed ({result.returncode}); see {out}')


def input_snapshot(frontend, sources, executable, catalog=None, runtime_metadata=None):
    paths={Path(p).resolve() for p in sources}
    for source in sources:
        paths.update(Path(source).parent.glob('*.h'))
    paths.add(Path(__file__).resolve())
    paths.add(Path(__file__).with_name('original_spelling.py'))
    paths.add(Path(__file__).with_name('output_paths.py'))
    paths.add(Path(__file__).with_name('body_annotations.py'))
    for name in ('CycloneTCP','Common','CycloneCRYPTO','CycloneSSL'):
        root=ROOT.parent/name
        if root.is_dir():
            paths.update(source_paths(root))
    # Pin explicitly selected configuration/model paths in addition to production.
    for flag in frontend:
        if not flag.startswith('-cpp-extra-args='):
            continue
        tokens=shlex.split(flag.split('=',1)[1]); candidates=[]
        for i,t in enumerate(tokens):
            if t in ('-include','-imacros','-I','-iquote','-isystem','-idirafter'):
                candidates.append(tokens[i+1])
            elif t.startswith('-I'):
                candidates.append(t[2:])
            else:
                for option in ('-iquote','-isystem','-idirafter','-include','-imacros'):
                    if t.startswith(option) and t!=option:
                        candidates.append(t[len(option):])
                        break
        for name in candidates:
            p=Path(name) if Path(name).is_absolute() else ROOT/name
            if p.is_file():
                paths.add(p)
            elif p.is_dir():
                paths.update(source_paths(p))
    if catalog is not None:
        paths.add(catalog.resolve())
        data=json.loads(catalog.read_text())
        paths.update(catalog.parent/e['template'] for e in data['entries'])
    for tool in (executable,'gcc','cpp','why3','alt-ergo','z3','cvc5'):
        binary=shutil.which(tool)
        if binary:
            paths.add(Path(binary).resolve())
    from runtime_inputs import discover, wp_file_inputs
    wp_inputs=wp_file_inputs(frontend,ROOT)
    file_options={'-wp-script','-compilation-db','-machdep'}
    for i,token in enumerate(frontend):
        flag,sep,value=token.partition('=')
        if flag in file_options:
            value=value if sep else (frontend[i+1] if i+1<len(frontend) else '')
            p=Path(value) if Path(value).is_absolute() else ROOT/value
            if p.is_file():
                paths.add(p)
    runtime=discover(executable, configurations=wp_inputs['configurations'],
                     driver_files=wp_inputs['drivers'], python_sources=paths)
    runtime.metadata['wp_file_inputs']=wp_inputs['metadata']
    if runtime_metadata is not None:
        runtime_metadata.update(runtime.metadata)
    paths.update(runtime.files)
    result=runtime.hashes()
    result.update({str(p.resolve()):sha(p.read_bytes()) for p in sorted(paths) if p.is_file()})
    return result


def analysis_snapshot(out):
    return {str(p):{'sha256':sha(p.read_bytes()),'resolved_path':str(p.resolve())}
            for directory in (out/'source-view',out/'resolved') if directory.exists()
            for p in sorted(directory.rglob('*')) if p.is_file()}


def run_imported(args):
    out = external_output(args.out)
    out.mkdir(parents=True)
    from output_paths import validate, rewrite
    from runtime_inputs import normalize_wp_file_options
    frontend=normalize_wp_file_options(validate(args.frontend_arg,out,SPECS),ROOT)
    raw_analysis=args.analysis[1:] if args.analysis[:1]==['--'] else args.analysis
    analysis=normalize_wp_file_options(rewrite(raw_analysis,out,SPECS),ROOT)
    snapshot_options=[*frontend,*analysis]
    # Read-only verification; old results are never re-labelled by this run.
    if not args.generated:
        check_catalog(argparse.Namespace(catalog=args.catalog))
    sources = [str(p.resolve()) for p in args.source]
    source_hashes = {p: sha(Path(p).read_bytes()) for p in sources}
    runtime_before={}
    before=input_snapshot(snapshot_options,sources,args.frama_c,None if args.generated else args.catalog,runtime_before)
    write_json(out/'runtime-before.json',runtime_before)
    write_json(out/'inputs-before.json',before)
    if not args.generated:
        view=materialize_catalog(args.catalog.resolve(), out/'source-view')
        staged=[]
        for source in sources:
            candidate=view/Path(source).relative_to(ROOT.parent)
            if not candidate.exists():
                raise ValueError('Source is absent from canonical view; use explicit --generated for candidates: '+source)
            staged.append(str(candidate))
        sources=staged
        frontend=remap_frontend(frontend, view)
    normalized = out / 'normalized.c'
    frontend_cwd=ROOT if args.generated else view/'CycloneTCP'
    noop=out/'resolve-noop.acsl'
    noop.write_text('// Apply the same importer frontend transformations without adding specifications.\n')
    resolving=['-acsl-import-keep-unused-symbols','-acsl-import',str(noop),'-then']
    recorded([args.frama_c, *frontend, *sources, *resolving, '-print', '-print-libc', '-no-unicode',
              '-audit-prepare',str(out/'normalize-audit.json'),'-ocode', str(normalized)],
             out / 'normalize.log', frontend_cwd)
    resolve_normalized(normalized, out / 'resolved')
    # The normalized C contains no includes/macros. Keep the same machine model.
    model = []
    for i, x in enumerate(frontend):
        if x == '-machdep':
            model += [x, frontend[i+1]]
        elif x.startswith('-machdep='):
            model.append(x)
    if args.generated:
        command = [args.frama_c, *model, '-acsl-import-keep-unused-symbols',
                   '-acsl-import', str(out / 'resolved/contracts.acsl'),
                   str(out / 'resolved/translation.c'), '-then', *analysis]
        source_mode='normalized-candidate; libc-origin/model equivalence requires review'
    else:
        project_normalized=out/'normalized-project.c'
        recorded([args.frama_c,*frontend,*sources,*resolving,'-print','-no-print-libc','-no-unicode',
                  '-audit-prepare',str(out/'project-audit.json'),'-ocode',str(project_normalized)],
                 out/'normalize-project.log',frontend_cwd)
        active=audit_sources(out/'project-audit.json',frontend_cwd)
        if active!=audit_sources(out/'normalize-audit.json',frontend_cwd):
            # Frama creates fresh temporary machine-model headers each time.
            if stable_dependencies(active)!=stable_dependencies(audit_sources(out/'normalize-audit.json',frontend_cwd)):
                raise ValueError('Profile header closure changed between resolution passes')
        catalog_entries=json.loads(args.catalog.read_text())['entries']
        model_names=retained_model_names(catalog_entries,view,active)
        # Production sources may contain no interfaces now; the staged sources
        # contain their checked sidecar reconstruction and preserve this guard.
        overrides=model_overrides(sources,model_names)
        if overrides:
            raise ValueError('Library-model override needs an explicit imported recipe: '+', '.join(sorted(overrides)))
        body_mode=any(body_annotations.noninterfaces(annotation_api(),read(p))
            for p in active if p.is_file() and view in p.parents
            and '/proof/frama-c/models/' not in str(p))
        attachment_expected=None
        if body_mode:
            names=set();stripped=[];label_audit={}
            for entry in catalog_entries:
                path=view/entry['repository']/entry['source']
                if path.absolute() not in active:
                    continue
                if entry['source'].startswith('proof/frama-c/models/'):
                    if body_annotations.noninterfaces(annotation_api(),read(path)):
                        raise ValueError('Model logic/body annotations need a scoped import recipe: '+str(path))
                    continue
                text=read(path)
                names.update(c['function'] for c in extract(text))
                names.update(s['function'] for s in entry.get('annotation_layer',{}).get('sites',[]) if s['function'])
                labeled,sites=body_annotations.label_source(annotation_api(),text,
                    entry['repository']+'/'+entry['source'])
                path.write_bytes(encoded(labeled));label_audit[str(path)]=sites
                stripped.append(str(path))
            labeled_normalized=out/'normalized-labeled-project.c'
            recorded([args.frama_c,*frontend,*sources,*resolving,'-print','-no-print-libc','-no-unicode',
                      '-ocode',str(labeled_normalized)],out/'normalize-labeled.log',frontend_cwd)
            label_check=body_annotations.check_equivalent(annotation_api(),read(project_normalized),
                                                          read(labeled_normalized),labels=True)
            attachment_expected=read(labeled_normalized)
            resolved,body_audit=body_annotations.resolve(annotation_api(),attachment_expected,names,model_names)
            (out/'resolved/project.acsl').write_bytes(encoded(resolved))
            selected=[c for c in extract(attachment_expected) if c['function'] not in model_names]
            for path in map(Path,stripped):
                path.write_bytes(encoded(body_annotations.strip_annotations(annotation_api(),read(path))))
            write_json(out/'resolved/body-consumption.json',dict(body_audit,label_check=label_check,
                source_labels=label_audit,ghost_policy='Ghost C retained in disposable frontend; not claimed imported'))
        else:
            names,stripped=strip_project_interfaces(args.catalog,view,active)
            selected=project_import(project_normalized,names,out/'resolved/project.acsl',model_names)
        # Restore only witnessed original promoted-member spelling. No arbitrary
        # type aliases or name substitutions are accepted by this helper.
        from original_spelling import project_with_audit
        witness_paths={ROOT.parent/e['repository']/e['source'] for e in catalog_entries
                       if e['source'].endswith('.h') and not e['source'].startswith('proof/')}
        witness_paths.update(Path(p) for p in source_hashes)
        compiler_port=ROOT.parent/'Common/compiler_port.h'
        if compiler_port.is_file():
            witness_paths.add(compiler_port)
        raw_import=read(out/'resolved/project.acsl')
        projected,audit=project_with_audit(raw_import,read(normalized),
                                         {str(p):read(p) for p in sorted(witness_paths)})
        (out/'resolved/project-before-spelling.acsl').write_bytes(encoded(raw_import))
        (out/'resolved/project.acsl').write_bytes(encoded(projected))
        write_json(out/'resolved/original-spelling.json',audit)
        write_json(out/'resolved/project-consumption.json',dict(
            function_names=[e['function'] for e in selected], stripped_sources=stripped,
            interface_sha256=sha((out/'resolved/project.acsl').read_bytes()),
            libc_models='original paths and specifications retained',
            body_source='original profile-resolved C, not a normalized-C reparse'))
        bare=out/'stripped-project.c'
        recorded([args.frama_c,*frontend,*sources,'-print','-no-print-libc','-no-unicode',
                  '-audit-prepare',str(out/'stripped-audit.json'),'-ocode',str(bare)],
                 out/'check-stripped.log',frontend_cwd)
        if stable_dependencies(active)!=stable_dependencies(audit_sources(out/'stripped-audit.json',frontend_cwd)):
            raise ValueError('Header closure changed after interface stripping')
        lingering={e['function'] for e in extract(read(bare))}&{e['function'] for e in selected}
        if lingering:
            raise ValueError('Inline interfaces still visible before import: '+', '.join(sorted(lingering)))
        if body_mode:
            leftovers=[k for s,e,r,k in body_annotations.noninterfaces(annotation_api(),read(bare)) if k!='ghost']
            if leftovers:
                raise ValueError('Inline body/global annotations remain before import: '+', '.join(leftovers))
            effective=out/'effective-imported-project.c'
            recorded([args.frama_c,*frontend,*sources,'-acsl-import-keep-unused-symbols',
                      '-acsl-import',str(out/'resolved/project.acsl'),'-then','-print','-no-print-libc',
                      '-no-unicode','-ocode',str(effective)],out/'check-imported-attachments.log',frontend_cwd)
            try:
                attachment_check=body_annotations.check_equivalent(annotation_api(),attachment_expected,read(effective))
            except ValueError as exc:
                write_json(out/'resolved/attachment-check.json',dict(valid=False,error=str(exc),reviewed=False))
                raise
            write_json(out/'resolved/attachment-check.json',dict(attachment_check,valid=True,reviewed=False))
        command=[args.frama_c,*frontend,'-audit-prepare',str(out/'analysis-audit.json'),
                 '-acsl-import-keep-unused-symbols',
                 '-acsl-import',str(out/'resolved/project.acsl'),*sources,'-then',*analysis]
        source_mode=('original-C with imported project interfaces, loops, assertions and logic; checked disposable labels'
                     if body_mode else 'original-C with external project interfaces; original libc models retained')
    command[1:1]=['-cache',str(out/'cache'),'-state',str(out/'state')]
    analysis_before=analysis_snapshot(out)
    write_json(out/'analysis-inputs-before.json',analysis_before)
    recorded(command, out / 'analysis.log', frontend_cwd if not args.generated else out)
    if not args.generated and stable_dependencies(active)!=stable_dependencies(audit_sources(out/'analysis-audit.json',frontend_cwd)):
        raise ValueError('Analysis consumed a different header/source closure')
    analysis_after=analysis_snapshot(out)
    write_json(out/'analysis-inputs-after.json',analysis_after)
    if analysis_before!=analysis_after:
        raise ValueError('Materialized analysis inputs changed during run')
    if any(sha(Path(p).read_bytes()) != h for p,h in source_hashes.items()):
        raise ValueError('Source changed during run')
    if not args.generated:
        check_catalog(argparse.Namespace(catalog=args.catalog))
    runtime_after={}
    after=input_snapshot(snapshot_options,list(source_hashes),args.frama_c,None if args.generated else args.catalog,runtime_after)
    write_json(out/'runtime-after.json',runtime_after)
    write_json(out/'inputs-after.json',after)
    if before!=after:
        raise ValueError('Captured input changed during imported run')
    write_json(out / 'run.json', dict(sources=source_hashes,
        catalog=None if args.generated else str(args.catalog.resolve()),
        mode='generated-candidate' if args.generated else 'catalog-checked-integrated',
        source_mode=source_mode,
        analysis=command, reviewed=False, accepted=False,
        qualification='Syntax/consumption migration only. Read raw analysis results; no proof promotion.'))


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest='operation', required=True)
    e = sub.add_parser('export', help='Inventory integrated/reusable function contracts as importer templates')
    e.add_argument('--destination', type=Path, default=SPECS/'contracts')
    e.set_defaults(action=export_catalog)
    c = sub.add_parser('check', help='Reject stale/missing source, template or contract bindings')
    c.add_argument('--catalog', type=Path, default=SPECS/'contracts/catalog.json')
    c.set_defaults(action=check_catalog)
    x=sub.add_parser('externalize',help='Move production function interfaces to sidecars, preserving a recovery plan')
    x.add_argument('--catalog',type=Path,default=SPECS/'contracts/catalog.json')
    x.add_argument('--out',type=Path,required=True)
    x.add_argument('--resume',action='store_true')
    x.set_defaults(action=externalize_catalog)
    b=sub.add_parser('externalize-annotations',help='Move production body/global annotations to reversible importer templates')
    b.add_argument('--catalog',type=Path,default=SPECS/'contracts/catalog.json')
    b.add_argument('--out',type=Path,required=True)
    b.add_argument('--resume',action='store_true')
    b.set_defaults(action=externalize_annotations)
    v=sub.add_parser('materialize',help='Build a disposable annotated compatibility frontend from sidecars')
    v.add_argument('--catalog',type=Path,default=SPECS/'contracts/catalog.json')
    v.add_argument('--out',type=Path,required=True)
    v.set_defaults(action=lambda a: (check_catalog(a),materialize_catalog(a.catalog,external_output(a.out))))
    n = sub.add_parser('resolve', help='Convert Frama-C normalized output to concrete importer input')
    n.add_argument('source', type=Path)
    n.add_argument('--out', type=Path, required=True)
    n.set_defaults(action=lambda a: resolve_normalized(a.source, external_output(a.out)))
    r = sub.add_parser('run', help='Normalize profile, remove inline interfaces, import and analyze freshly')
    r.add_argument('--source', type=Path, action='append', required=True)
    r.add_argument('--out', type=Path, required=True)
    r.add_argument('--frontend-arg', action='append', default=[])
    r.add_argument('--frama-c', default='frama-c')
    r.add_argument('--catalog', type=Path, default=SPECS/'contracts/catalog.json')
    r.add_argument('--generated', action='store_true', help='Explicit unreviewed generated input, not catalog-certified')
    r.add_argument('analysis', nargs=argparse.REMAINDER)
    r.set_defaults(action=run_imported)
    a = p.parse_args(argv)
    try:
        a.action(a)
    except (ValueError, OSError) as exc:
        p.exit(1, str(exc)+'\n')


if __name__ == '__main__':
    main()
