"""Prospective Linux runtime census for original-body verification.

This discovers inputs; it neither runs a proof nor certifies historical captures.
Callers must hash files before AND after execution, preserve metadata/argv, and
reject changes. Existing local Python bytecode is included, not ignored by -B.
Custom tools, lazy external imports/dlopen/data roots must be supplied explicitly.
"""
from __future__ import annotations
import dataclasses, hashlib, importlib.util, json, os, pathlib, re, shlex
import shutil, subprocess, sys, sysconfig
Path = pathlib.Path

class DiscoveryError(ValueError):
    pass

@dataclasses.dataclass
class Census:
    files: tuple[Path, ...]
    metadata: dict
    def hashes(self):
        result = {}
        for path in self.files:
            h = hashlib.sha256()
            with path.open('rb') as stream:
                before = os.fstat(stream.fileno())
                for block in iter(lambda: stream.read(1024 * 1024), b''):
                    h.update(block)
                after = os.fstat(stream.fileno())
            if (before.st_size, before.st_mtime_ns) != (after.st_size, after.st_mtime_ns):
                raise DiscoveryError(f'Input changed while hashing: {path}')
            result[str(path)] = h.hexdigest()
        return result

def files_under(root):
    """Follow directory links once; retain all regular files, including pyc."""
    root = Path(root)
    if not root.is_dir():
        raise DiscoveryError(f'Missing runtime root: {root}')
    todo, seen, files = [root], set(), set()
    while todo:
        directory = todo.pop().resolve()
        if directory in seen:
            continue
        seen.add(directory)
        for child in directory.iterdir():
            if child.is_dir(): todo.append(child)
            elif child.is_file(): files.add(child.resolve())
    return files

def python_cache_inputs(sources):
    """Source, legacy cache, and all existing sibling __pycache__ files."""
    files = set()
    for value in sources:
        path = Path(value)
        if not path.is_file():
            continue
        files.add(path.resolve())
        if path.suffix == '.py':
            candidates = [path.with_suffix('.pyc'), Path(importlib.util.cache_from_source(str(path)))]
            files.update(p.resolve() for p in candidates if p.is_file())
            cache = path.parent / '__pycache__'
            if cache.is_dir(): files.update(files_under(cache))
    return files

def elf_info(path):
    with Path(path).open('rb') as stream:
        h = stream.read(64)
        if h[:4] != b'\x7fELF': return None
        if len(h) < 52 or h[4] not in (1, 2) or h[5] not in (1, 2):
            raise DiscoveryError(f'Unsupported/truncated ELF: {path}')
        endian = 'little' if h[5] == 1 else 'big'
        kind = int.from_bytes(h[16:18], endian)
        if kind == 1: return {'kind': kind, 'dynamic_segment': False}
        if kind not in (2, 3): raise DiscoveryError(f'Unsupported ELF kind: {path}')
        if h[4] == 2:
            if len(h) < 64: raise DiscoveryError(f'Truncated ELF64: {path}')
            offset, stride, count = [int.from_bytes(h[a:b], endian) for a,b in [(32,40),(54,56),(56,58)]]
        else:
            offset, stride, count = [int.from_bytes(h[a:b], endian) for a,b in [(28,32),(42,44),(44,46)]]
        if stride < 4 or not 0 < count < 65535 or offset + stride * count > Path(path).stat().st_size:
            raise DiscoveryError(f'Invalid ELF program headers: {path}')
        types = []
        for i in range(count):
            stream.seek(offset + i * stride)
            types.append(int.from_bytes(stream.read(4), endian))
    return {'kind': kind, 'dynamic_segment': 2 in types}

def parse_ldd(stdout):
    if 'not found' in stdout:
        raise DiscoveryError('Unresolved ELF dependency: ' + stdout)
    result = set()
    for name in re.findall(r'(?:=>[ \t]+|^[ \t]*)(/[^ \t\n]+)', stdout, re.M):
        path = Path(name).resolve()
        if not path.is_file(): raise DiscoveryError(f'Missing ELF dependency: {path}')
        result.add(path)
    return result

def resolve_tool(value, env):
    found = shutil.which(str(value), path=env.get('PATH'))
    if not found: raise DiscoveryError(f'Missing required tool: {value}')
    return Path(found).resolve()

def default_tool_inputs(env, extra_tools=()):
    """Unused default SMT solvers may be absent; explicit tools are required."""
    tools = {name:resolve_tool(name,env)
             for name in ['gcc','cpp','why3','python3','ldd',*extra_tools]}
    unavailable = []
    for name in ['alt-ergo','z3','cvc5']:
        if shutil.which(name,path=env.get('PATH')):
            tools[name] = resolve_tool(name,env)
        else:
            unavailable.append(name)
    return tools, unavailable

def script_interpreters(path, env):
    with Path(path).open('rb') as stream: first = stream.readline(4096)
    if not first.startswith(b'#!'): return set()
    try: args = shlex.split(first[2:].decode().strip())
    except (UnicodeError, ValueError) as exc: raise DiscoveryError(f'Invalid shebang: {path}') from exc
    if not args: raise DiscoveryError(f'Empty shebang: {path}')
    interpreter = resolve_tool(args[0], env); result = {interpreter}
    if interpreter.name == 'env':
        rest = args[1:]
        if rest[:1] == ['-S']: rest = rest[1:]
        if not rest or rest[0].startswith('-') or '=' in rest[0]:
            raise DiscoveryError(f'Unsupported env shebang: {path}')
        result.add(resolve_tool(rest[0], env))
    return result

_WP_CONFIG_FILES = {'-wp-why3-config':False, '-wp-why3-extra-config':True, '-wp-driver':True}


def normalize_wp_file_options(arguments, cwd):
    """Make declared WP input paths absolute before changing analysis cwd.

    Comma-list ordering is retained. List edit selectors are deliberately
    unsupported; declared missing inputs fail closed.
    """
    result=[]; arguments=list(arguments); i=0
    while i < len(arguments):
        token=arguments[i]; flag,sep,value=token.partition('=')
        if flag not in _WP_CONFIG_FILES:
            result.append(token);i+=1;continue
        if not sep:
            i+=1
            if i == len(arguments): raise DiscoveryError('Missing input value for '+flag)
            value=arguments[i]
        names=value.split(',') if _WP_CONFIG_FILES[flag] else [value]
        paths=[]
        for name in names:
            if not name or name.startswith(('+','-')):
                raise DiscoveryError('Unsupported empty/list-selector input for '+flag)
            path=Path(name)
            if not path.is_absolute(): path=Path(cwd)/path
            if not path.is_file(): raise DiscoveryError('Missing declared input for '+flag+': '+str(path))
            paths.append(str(path.resolve()))
        result.append(flag+'='+','.join(paths));i+=1
    return result


def default_why3_configuration(env):
    """Installed precedence: WHY3CONFIG, then HOME/.why3.conf.

    Relative environment paths are rejected because the importer changes cwd.
    An absent ordinary default is allowed; an explicitly named env file is not.
    """
    if 'WHY3CONFIG' in env:
        raw=env['WHY3CONFIG'];origin='WHY3CONFIG';required=True
    else:
        home=env.get('HOME')
        if not home: raise DiscoveryError('No HOME: provide an explicit Why3 configuration')
        raw=str(Path(home)/'.why3.conf');origin='HOME';required=False
    path=Path(raw)
    if not raw or not path.is_absolute():
        raise DiscoveryError('Relative/empty Why3 environment path needs an explicit absolute configuration')
    if path.exists() and not path.is_file(): raise DiscoveryError('Why3 configuration is not a regular file: '+str(path))
    if required and not path.is_file(): raise DiscoveryError('Missing WHY3CONFIG input: '+str(path))
    return {'origin':origin,'requested':str(path),'resolved':str(path.resolve()),'exists':path.is_file()}


def wp_file_inputs(arguments, cwd, env=None):
    """Resolve effective config candidates conservatively, without reading them.

    Every explicit occurrence is retained in order; capture does not infer a
    merged configuration or discard an overwritten candidate.
    """
    env=dict(os.environ if env is None else env)
    normalized=normalize_wp_file_options(arguments,cwd)
    primary=[];extras=[];drivers=[]
    for token in normalized:
        flag,sep,value=token.partition('=')
        if flag == '-wp-why3-config':primary.append(Path(value))
        elif flag == '-wp-why3-extra-config':extras.extend(Path(x) for x in value.split(','))
        elif flag == '-wp-driver':drivers.extend(Path(x) for x in value.split(','))
    default=None
    if not primary:
        default=default_why3_configuration(env)
        if default['exists']:primary.append(Path(default['resolved']))
    return {'arguments':normalized,'configurations':primary+extras,'drivers':drivers,
            'metadata':{'default_configuration':default,'explicit_primary_candidates':[str(p) for p in primary] if default is None else [],
                        'extra_configurations':[str(p) for p in extras],'wp_drivers':[str(p) for p in drivers],
                        'environment':{k:env.get(k) for k in ['HOME','WHY3CONFIG']}}}


def configured_tool_inputs(configurations, env):
    """Resolve Why3 partial-prover paths and prover command executables.

    This is not a shell parser. Shell composition or dynamic executable names
    fail closed; wrapper scripts and their lazy inputs still need explicit roots.
    """
    files, records = set(), []
    for value in configurations:
        config = Path(value).resolve()
        section = None
        for line in config.read_text().splitlines():
            header = re.fullmatch(r'\s*\[([^]]+)\]\s*', line)
            if header:
                section = header[1]
                continue
            if section not in ('prover', 'partial_prover'): continue
            if not re.match(r'\s*(?:path|command|command_steps|command_time)\s*=', line): continue
            match = re.fullmatch(r'\s*(path|command|command_steps|command_time)\s*=\s*("(?:\\.|[^"\\])*")\s*', line)
            if not match: raise DiscoveryError(f'Unsupported prover tool configuration: {line}')
            raw = json.loads(match[2])
            argv = [raw] if match[1] == 'path' else shlex.split(raw)
            if not argv or any(x in argv[0] for x in '%$`'):
                raise DiscoveryError(f'Dynamic or empty prover executable: {raw}')
            if any(any(c in token for c in '|;&<>`') for token in argv):
                raise DiscoveryError(f'Unsupported shell composition in prover command: {raw}')
            executable = Path(argv[0])
            if '/' in argv[0] and not executable.is_absolute(): executable = config.parent/executable
            resolved = resolve_tool(executable, env)
            if resolved.name in ('sh','bash','dash','zsh','ksh') and '-c' in argv:
                raise DiscoveryError(f'Unsupported shell command body: {raw}')
            files.add(resolved)
            records.append({'config':str(config),'field':match[1],'raw':raw,'argv':argv,'executable':str(resolved)})
    return files, records

def why3_driver_inputs(configurations, roots, drivers=()):
    """Capture every existing candidate and recursive quoted import; no provider choice."""
    files, records, todo, seen = set(), [], [Path(p).resolve() for p in drivers], set()
    roots = [Path(p) for p in roots]
    def locate(name, parent, suffix=''):
        p = Path(name)
        candidates = [p] if p.is_absolute() else [parent/p] + [r/p for r in roots] + [r/'drivers'/p for r in roots]
        if suffix and not p.suffix: candidates += [q.with_suffix(suffix) for q in list(candidates)]
        found = sorted({q.resolve() for q in candidates if q.is_file()})
        if not found: raise DiscoveryError(f'Unresolved Why3 driver/import {name!r} from {parent}')
        return found
    for config in configurations:
        config = Path(config).resolve()
        if not config.is_file(): raise DiscoveryError(f'Missing configuration: {config}')
        files.add(config)
        text = config.read_text(errors='strict')
        for line in text.splitlines():
            if not re.match(r'^\s*driver\s*=', line): continue
            m = re.fullmatch(r'\s*driver\s*=\s*("(?:\\.|[^"\\])*")\s*', line)
            if not m: raise DiscoveryError(f'Unsupported driver line in {config}: {line}')
            name = json.loads(m[1]); found = locate(name, config.parent, '.drv'); todo.extend(found)
            records.append({'config':str(config),'name':name,'candidates':[str(x) for x in found]})
    while todo:
        path = todo.pop()
        if path in seen: continue
        if not path.is_file(): raise DiscoveryError(f'Missing explicit driver: {path}')
        seen.add(path); files.add(path)
        for m in re.finditer(r'^\s*import\s+("(?:\\.|[^"\\])*")', path.read_text(), re.M):
            name=json.loads(m[1]);found=locate(name,path.parent);todo.extend(found)
            records.append({'driver':str(path),'import':name,'candidates':[str(x) for x in found]})
    return files, records

def discover(frama_c='frama-c', *, configurations=None, python_sources=(), input_roots=(),
             extra_tools=(), extra_binaries=(), driver_files=(), native_headers=True, env=None):
    env = dict(os.environ if env is None else env)
    # This prevents new caches during discovery/children; existing caches remain inputs.
    env['PYTHONDONTWRITEBYTECODE'] = '1'
    commands=[]
    def run(argv, accept=(0,)):
        r=subprocess.run([str(x) for x in argv],env=env,text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=30)
        commands.append({'argv':[str(x) for x in argv],'exit':r.returncode,'stdout':r.stdout,'stderr':r.stderr})
        if r.returncode not in accept: raise DiscoveryError(f'Discovery command failed: {argv}: {r.stderr or r.stdout}')
        return r
    def query(argv): return run(argv).stdout.strip()
    tools, unavailable_defaults=default_tool_inputs(env,extra_tools)
    tools['frama-c']=resolve_tool(frama_c,env);tools['current-python']=Path(sys.executable).resolve()
    default_config = default_why3_configuration(env) if configurations is None else None
    if configurations is None:
        configurations=[Path(default_config['resolved'])] if default_config['exists'] else []
    configured, configured_records=configured_tool_inputs(configurations,env)
    files=set(tools.values())|configured;runtime_roots=set();share_roots=set();headers=set();compiler_records=[]
    broad={Path('/'),Path('/usr'),Path('/usr/local'),Path('/home'),Path('/opt')}
    prefix=tools['frama-c'].parent.parent
    share=Path(query([tools['frama-c'],'-print-share-path']));advertised=query([tools['frama-c'],'-print-lib-path'])
    if not share.is_dir(): raise DiscoveryError(f'Invalid Frama-C share root: {share}')
    share_roots.add(share.resolve())
    if prefix not in broad: runtime_roots.add(prefix)
    else:
        for p in [Path(advertised),prefix/'lib/frama-c',*sorted((prefix/'lib').glob('frama-c-*'))]:
            if p.is_dir(): runtime_roots.add(p.resolve())
    for binary in set(tools.values())|configured:
        home=binary.parent.parent
        if home not in broad and (home/'lib').is_dir(): runtime_roots.add((home/'lib').resolve())
        if (home/'share/why3').is_dir(): share_roots.add((home/'share/why3').resolve())
    if (prefix/'share/why3').is_dir(): share_roots.add((prefix/'share/why3').resolve())
    gcc=tools['gcc'];compiler_prefix=gcc.parent.parent
    libgcc=Path(query([gcc,'-print-file-name=libgcc.a']))
    if not libgcc.is_file(): raise DiscoveryError(f'Unresolved GCC runtime: {libgcc}')
    runtime_roots.add(compiler_prefix if compiler_prefix not in broad else libgcc.resolve().parent)
    if native_headers: headers.add(Path('/usr/include'))
    for name in ['include','include-fixed']:
        value=query([gcc,'-print-file-name='+name]);p=Path(value)
        if p.is_absolute() and p.is_dir() and native_headers: headers.add(p.resolve())
    candidates=set(tools.values())|configured|{Path(x).resolve() for x in extra_binaries}
    for mode,names in [('program',['cc1','collect2','as','ld','lto-wrapper']),('file',['crt1.o','Scrt1.o','crti.o','crtn.o','crtbegin.o','crtbeginS.o','crtend.o','crtendS.o','libc.so','libc_nonshared.a','libgcc.a','libgcc_s.so','libstdc++.so','libasan.so','libasan_preinit.o','libubsan.so','libubsan_preinit.o'])]:
        for name in names:
            value=query([gcc,('-print-prog-name=' if mode=='program' else '-print-file-name=')+name]);p=Path(value)
            if not p.is_absolute() and mode=='program': p=resolve_tool(value,env)
            found=p.resolve() if p.is_file() else None
            if mode=='program' and found is None: raise DiscoveryError(f'Unresolved compiler child: {name}')
            compiler_records.append({'kind':mode,'name':name,'reported':value,'resolved':str(found) if found else None})
            if found:files.add(found);candidates.add(found)
    # Current interpreter stdlib, loaded module/cache closure, and declared tool roots.
    runtime_roots.add(Path(sysconfig.get_path('stdlib')).resolve())
    if tools['python3'] != tools['current-python']:
        value=query([tools['python3'],'-I','-B','-c','import sysconfig; print(sysconfig.get_path("stdlib"))'])
        runtime_roots.add(Path(value).resolve())
    loaded=[]
    for module in list(sys.modules.values()):
        for attr in ['__file__','__cached__']:
            value=getattr(module,attr,None)
            if isinstance(value,str) and Path(value).is_file(): loaded.append(Path(value))
    files.update(python_cache_inputs([*python_sources,*loaded,Path(__file__)]))
    for root in [*runtime_roots,*share_roots,*headers,*map(Path,input_roots)]: files.update(files_under(root))
    if sys.pycache_prefix and Path(sys.pycache_prefix).is_dir(): files.update(files_under(sys.pycache_prefix))
    driver_files,driver_records=why3_driver_inputs(configurations,share_roots,driver_files);files.update(driver_files)
    candidates.update(p for p in files if p.suffix in {'.cmxs','.so'} or '.so.' in p.name)
    script_records=[]
    pending_scripts=list(candidates); seen_scripts=set()
    while pending_scripts:
        path=pending_scripts.pop()
        if path in seen_scripts: continue
        seen_scripts.add(path)
        interpreters=script_interpreters(path,env)
        pending_scripts.extend(interpreters-seen_scripts)
        files.update(interpreters);candidates.update(interpreters)
        if interpreters:script_records.append({'script':str(path),'interpreters':[str(x) for x in sorted(interpreters)]})
    elf_records=[]
    for path in sorted(candidates):
        if not path.is_file(): raise DiscoveryError(f'Missing runtime candidate: {path}')
        files.add(path);info=elf_info(path)
        if info is None or info['kind']==1: continue
        r=run([tools['ldd'],path],accept=(0,1));combined=r.stdout+r.stderr
        static=(r.returncode==1 and combined.strip()=='not a dynamic executable' and not info['dynamic_segment'])
        if r.returncode!=0 and not static: raise DiscoveryError(f'Unresolved ELF census: {path}: {combined}')
        deps=parse_ldd(combined);files.update(deps);elf_records.append({'path':str(path),'dependencies':[str(x) for x in sorted(deps)],'static_no_dynamic_segment':static})
    metadata={'schema_version':1,'platform':'Linux ELF','unavailable_optional_default_solvers':unavailable_defaults,'tools':{k:str(v) for k,v in tools.items()},'runtime_roots':[str(x) for x in sorted(runtime_roots)],'share_roots':[str(x) for x in sorted(share_roots)],'native_header_roots':[str(x) for x in sorted(headers)],'input_roots':[str(Path(x).resolve()) for x in input_roots],'advertised_frama_lib_path':advertised,'compiler':compiler_records,'configured_tools':configured_records,'default_why3_configuration':default_config,'why3_drivers':driver_records,'script_interpreters':script_records,'elf':elf_records,'commands':commands,'python_bytecode':'Existing stdlib, loaded-module and declared local tool caches included; discovery children disable writes, not reads. Callers must also disable writes and compare final snapshots.','environment':{k:env.get(k) for k in ['HOME','WHY3CONFIG','PATH','LD_LIBRARY_PATH','LIBRARY_PATH','CPATH','C_INCLUDE_PATH','CPLUS_INCLUDE_PATH','GCC_EXEC_PREFIX','COMPILER_PATH','PYTHONHOME','PYTHONPATH','PYTHONPYCACHEPREFIX','PYTHONDONTWRITEBYTECODE','LANG','LC_ALL']},'limitations':['Not a complete OS/kernel/process image or a historical capture upgrade.','Custom tools, runtime data, lazy imports/dlopen outside discovered or declared roots require explicit additional roots/tools.','No claim that hashing a dependency validates its implementation or proof model.','ldd is used only on explicitly selected installed or caller-supplied trusted ELF objects.','Existing files are hashed by callers; concurrent changes and new/deleted inputs must fail the before/after comparison.']}
    return Census(tuple(sorted(p.resolve() for p in files)),metadata)
