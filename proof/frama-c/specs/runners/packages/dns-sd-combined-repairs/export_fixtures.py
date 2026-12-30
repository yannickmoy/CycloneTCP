"""Migrate immutable native fixture recipes; do not copy raw logs into sources."""
from pathlib import Path
import argparse
import hashlib
import json
import re
import shutil

CASES = [(x, 'matrix', 'native03' if x in ('txt', 'nsec') else 'native02')
         for x in ('ptr', 'enum-ptr', 'srv', 'txt', 'nsec')]
CASES += [(x, 'malformed', 'malformed03-native' if x == 'ptr' else 'malformed02-native')
          for x in ('ptr', 'enum-ptr', 'srv', 'txt', 'nsec')]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2) + '\n')


def export(worker, destination):
    if destination.exists():
        raise ValueError('Use a fresh recipe destination')
    destination.mkdir(parents=True)
    root = worker / 'CycloneTCP'
    cases = []
    lineage = {}
    for family, mode, phase in CASES:
        identifier = family + '-' + mode
        old = worker / 'tmp' / ('dns-sd-format-' + family) / phase
        plan = json.loads((old / 'plan.json').read_text())
        selected = [x for x in plan if any(tag in x['name'] for tag in
                    ('original-plain', 'original-sanitized', 'repaired-plain', 'repaired-sanitized'))]
        if not selected:
            raise ValueError('No original/repaired schedule: ' + identifier)
        fixture_sources = {}
        view_roots = set()
        profile_roots = set()
        for item in selected:
            if item['category'] == 'compile':
                source = Path(item['argv'][item['argv'].index('-c') + 1])
                if 'fixture' in item['name']:
                    fixture_sources[source] = destination / 'fixtures' / identifier / source.name
                elif str(source).endswith('/dns_sd/dns_sd_responder_misc.c'):
                    view_roots.add(source.parents[1])
            for arg in item['argv']:
                if arg.startswith('-I') and '/out-repaired-' in arg and arg.endswith('/config'):
                    profile_roots.add(Path(arg[2:]))
        # Preserve directly included fixture source files, without importing project headers.
        pending = list(fixture_sources.items())
        while pending:
            source, target = pending.pop()
            for relative in re.findall(r'^\s*#\s*include\s+"([^"]+)"', source.read_text(), re.M):
                dependency = (source.parent / relative).resolve()
                if dependency.is_file() and dependency not in fixture_sources:
                    if dependency.parent != source.parent or dependency.suffix not in ('.c', '.h'):
                        raise ValueError('Nonlocal fixture include needs explicit mapping: ' + str(dependency))
                    destination_file = target.parent / relative
                    fixture_sources[dependency] = destination_file
                    pending.append((dependency, destination_file))
        if len(profile_roots) != 1 or not fixture_sources:
            raise ValueError('Ambiguous fixture/profile: ' + identifier)
        profile = next(iter(profile_roots))
        profile_dest = destination / 'profiles' / identifier
        shutil.copytree(profile, profile_dest)
        for source, target in fixture_sources.items():
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, target)
            lineage[str(source)] = {'sha256': sha(source), 'copy': str(target.relative_to(destination))}
        for source in profile.rglob('*'):
            if source.is_file():
                lineage[str(source)] = {'sha256': sha(source), 'copy': str((profile_dest / source.relative_to(profile)).relative_to(destination))}

        replacements = [(str(old), '{OUT}')]
        replacements += [(str(source), '{ASSETS}/' + str(target.relative_to(destination)))
                         for source, target in fixture_sources.items()]
        replacements += [(str(profile), '{ASSETS}/profiles/' + identifier)]
        for view in view_roots:
            replacements += [(str(view / 'support'), '{LIB}/Common'), (str(view), '{ROOT}')]
        replacements += [(str(root / 'proof/frama-c/config'), '{ASSETS}/proof-config')]
        replacements += [(str(root), '{ROOT}')]
        replacements += [(str(worker / name), '{LIB}/' + name) for name in ('Common', 'CycloneCRYPTO', 'CycloneSSL')]
        replacements.sort(key=lambda pair: len(pair[0]), reverse=True)

        def project(argument):
            for before, after in replacements:
                argument = argument.replace(before, after)
            argument = argument.replace('-Iproof/frama-c/config', '-I{ASSETS}/proof-config')
            if '/home/moy/' in argument:
                raise ValueError('Unmapped historical path: ' + argument)
            return argument

        commands = []
        for item in selected:
            tag = next(t for t in ('original-plain', 'original-sanitized', 'repaired-plain', 'repaired-sanitized') if t in item['name'])
            category = item['category']
            command = dict(item)
            command.update(argv=[project(x) for x in item['argv']],
                           variant='aggregate' if tag.startswith('repaired') else 'original',
                           build='sanitized' if tag.endswith('sanitized') else 'plain')
            logpath = old / item['name'] / 'command.log'
            if not logpath.exists():
                raise ValueError('Missing historical command evidence: ' + str(logpath))
            log = logpath.read_text(errors='replace')
            if category.startswith('positive'):
                command['oracle'] = {'kind': 'fixture-assertions-and-golden-stdout', 'stdout_sha256': sha(logpath)}
            elif 'control' in category:
                asan = re.search(r'ERROR: AddressSanitizer: ([^\s]+)', log)
                access = re.search(r'(READ|WRITE) of size ([0-9]+)', log)
                assertion = re.search(r"Assertion [`'](.*?)' failed", log)
                command['oracle'] = {'kind': 'negative', 'empty': not log.strip(),
                    'asan_category': asan[1] if asan else None,
                    'access': list(access.groups()) if access else None,
                    'ubsan': 'runtime error:' in log,
                    'assertion': assertion[1] if assertion else None}
                if not any((not log.strip(), asan, 'runtime error:' in log, assertion)):
                    raise ValueError('Unclassified historical negative: ' + item['name'])
            elif category == 'symbols':
                symbols = re.findall(r'^[0-9a-fA-F]+ [Tt] (\w+)$', log, re.M)
                command['required_symbols'] = sorted(s for s in symbols if s.startswith(('dns', 'mdns', 'swapInt', '__wrap_')) or s in ('netLock', 'netUnlock', 'osAcquireMutex', 'osReleaseMutex'))
                command['wrapper_symbols'] = sorted(s for s in symbols if s.startswith('__wrap_'))
            commands.append(command)
        if len({c['name'] for c in commands}) != len(commands):
            raise ValueError('Repeated schedule identity')
        cases.append({'identity': identifier, 'commands': commands,
                      'historical_plan_sha256': sha(old / 'plan.json'),
                      'scope': 'Original/repaired fixture legs retained; repaired now means aggregate of all five patches. Scoped duplicate legs intentionally omitted. Native finite ABI/library evidence only.'})
        lineage[str(old / 'plan.json')] = {'sha256': sha(old / 'plan.json'), 'use': 'recipe projection; raw plan stays external'}
    shutil.copytree(root / 'proof/frama-c/config', destination / 'proof-config')
    for source in (root / 'proof/frama-c/config').rglob('*'):
        if source.is_file():
            lineage[str(source)] = {'sha256': sha(source), 'copy': str((destination / 'proof-config' / source.relative_to(root / 'proof/frama-c/config')).relative_to(destination))}
    write(destination / 'recipes.json', {'cases': cases, 'negative_environment': {
        'ASAN_OPTIONS': 'abort_on_error=1:detect_leaks=0',
        'UBSAN_OPTIONS': 'halt_on_error=1:abort_on_error=1:print_stacktrace=1'},
        'scope': 'Fresh aggregate native regression; no proof/model/helper acceptance transfer'})
    write(destination / 'LINEAGE.json', lineage)
    write(destination / 'SOURCE_MANIFEST.json', {str(q.relative_to(destination)): sha(q)
        for q in sorted(destination.rglob('*')) if q.is_file()})
    print(json.dumps({'cases': len(cases), 'commands': sum(len(c['commands']) for c in cases),
                      'fixture_files': sum(1 for q in (destination / 'fixtures').rglob('*.c'))}))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--worker', type=Path, required=True)
    parser.add_argument('--destination', type=Path, required=True)
    args = parser.parse_args()
    export(args.worker.resolve(), args.destination.resolve())
