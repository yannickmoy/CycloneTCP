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

# Disable writes, not reads: runtime_inputs captures existing local bytecode.
sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"

SPECS = Path(__file__).resolve().parents[1]
ROOT = SPECS.parents[2]
ANNOTATION = re.compile(r'/\*@.*?\*/|//@[^\n]*', re.S)
TOKENS = re.compile(r'"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'|/\*.*?\*/|//[^\n]*|\s+|.', re.S)
CONTRACT = re.compile(r'(?:requires|ensures|assigns|terminates|exits|behavior|complete|disjoint|allocates|frees|decreases)\b')
SIGNATURE = re.compile(r'(?:[\w*]+\s+|\*\s*)+?(\w+)\s*\([^;{}]*\)\s*(?:;|\{)', re.S)
TRIVIA = re.compile(r'^(?:\s|#[^\n]*\n|/\*(?:(?!\*/).)*\*/|//[^\n]*(?:\n|$))*', re.S)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def read(path):
    return path.read_bytes().decode('utf-8', 'surrogateescape')


def encoded(text):
    return text.encode('utf-8', 'surrogateescape')


def c_tokens(text):
    return ''.join(t[0] for t in TOKENS.finditer(text)
                   if not t[0].isspace() and not t[0].startswith(('/*','//')))


def validate_catalog_shape(data):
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
        result.append(dict(start=start, end=end, line=text.count('\n', 0, start)+1,
                           function=match[1], signature=signature[:-1].strip(),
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
            if (b'/*@' in raw or b'//@' in raw) and extract(raw.decode('utf-8','surrogateescape')):
                raise ValueError('Uncatalogued function contracts: '+str(source))
    checked = 0
    for entry in data['entries']:
        source = ROOT.parent / entry['repository'] / entry['source']
        text = read(source)
        actual = extract(text)
        expected = entry['contracts']
        sidecar = catalog.parent / entry['template']
        if sha(encoded(text)) != entry['source_sha256']:
            raise ValueError(f'Stale source binding: {source}')
        if sha(sidecar.read_bytes()) != entry['template_sha256']:
            raise ValueError(f'Unpublished template edit: {sidecar}')
        if len(actual) != len(expected):
            raise ValueError(f'Contract census changed: {source}')
        if read(sidecar) != template(actual):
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
        text=read(source)
        bodies=template_bodies(read(catalog.parent/entry['template']), entry['contracts'])
        for contract,body in reversed(list(zip(entry['contracts'], bodies))):
            original=text[contract['start']:contract['end']]
            replacement='/*@'+body+'*/' if original.startswith('/*') else '//@'+body
            text=text[:contract['start']]+replacement+text[contract['end']:]
        destination=output/entry['repository']/entry['source']
        destination.parent.mkdir(parents=True, exist_ok=True)
        if destination.is_symlink():
            destination.unlink()
        destination.write_bytes(encoded(text))
        # Migration starts with exact mirrors, including every annotation byte.
        if destination.read_bytes()!=source.read_bytes():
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


def external_output(path):
    path = path.resolve()
    if path == SPECS or SPECS in path.parents:
        raise ValueError('Evidence/output must be outside specs/')
    if path.exists():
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
    recorded([args.frama_c, *frontend, *sources, '-print', '-print-libc', '-no-unicode',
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
        recorded([args.frama_c,*frontend,*sources,'-print','-no-print-libc','-no-unicode',
                  '-audit-prepare',str(out/'project-audit.json'),'-ocode',str(project_normalized)],
                 out/'normalize-project.log',frontend_cwd)
        active=audit_sources(out/'project-audit.json',frontend_cwd)
        if active!=audit_sources(out/'normalize-audit.json',frontend_cwd):
            # Frama creates fresh temporary machine-model headers each time.
            if stable_dependencies(active)!=stable_dependencies(audit_sources(out/'normalize-audit.json',frontend_cwd)):
                raise ValueError('Profile header closure changed between resolution passes')
        catalog_entries=json.loads(args.catalog.read_text())['entries']
        model_names={c['function'] for e in catalog_entries
                     if e['source'].startswith('proof/frama-c/models/') for c in e['contracts']}
        overrides={c['function'] for p in source_hashes for c in extract(read(Path(p)))
                   if c['definition'] and c['function'] in model_names}
        if overrides:
            raise ValueError('Library-model override needs an explicit imported recipe: '+', '.join(sorted(overrides)))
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
        command=[args.frama_c,*frontend,'-audit-prepare',str(out/'analysis-audit.json'),
                 '-acsl-import-keep-unused-symbols',
                 '-acsl-import',str(out/'resolved/project.acsl'),*sources,'-then',*analysis]
        source_mode='original-C with external project interfaces; original libc models retained'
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
