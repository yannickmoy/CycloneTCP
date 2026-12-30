"""Reuse two successful parses; perform one corrected concrete-sidecar import."""
from pathlib import Path
import argparse, hashlib, importlib.util, json, os, re, shlex, sys, subprocess
import prepare as prep

def h(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def save(p, value):
    with p.open('x') as stream:
        json.dump(value, stream, indent=2)
        stream.write('\n')
        stream.flush()
        os.fsync(stream.fileno())

def main():
    parser = argparse.ArgumentParser()
    for name in ('root', 'baseline', 'contract', 'view', 'prior-capture', 'out'):
        parser.add_argument('--' + name, type=Path, required=True)
    a = parser.parse_args()
    assert not a.out.exists()
    before = json.loads((a.prior_capture / 'inputs-before.json').read_text())
    assert before == json.loads((a.prior_capture / 'inputs-after.json').read_text())
    assert json.loads((a.prior_capture / 'freeze.json').read_text())['unchanged']
    failed_log = (a.prior_capture / 'command.log').read_text()
    assert failed_log.rstrip().endswith("AssertionError: imported")
    assert "unbound logic variable TRUE" in (a.view / "imported.log").read_text()
    for path, digest in before.items():
        assert h(path) == digest, path
    m = prep.load(a.root)
    raw = (a.view / 'contracts.acsl').read_text()
    concrete = a.contract.read_text()
    assert raw.count('context->running == TRUE;')==2 and raw.count('context->running == FALSE;')==2
    assert concrete==raw.replace('context->running == TRUE;','context->running == 1;').replace('context->running == FALSE;','context->running == 0;')
    a.out.mkdir(parents=True)
    (a.out / 'contracts.acsl').write_text(concrete)
    blocks = {
        x[1]: '/*@\n' + x[2].rstrip() + '\n*/'
        for x in re.finditer(r'^function (\w+):\n  contract:\n(.*?)(?=^function |\Z)', raw, re.M | re.S)
    }
    assert set(blocks) == set(prep.TARGETS)
    files = {}
    for repository in ('CycloneTCP', 'Common', 'CycloneCRYPTO', 'CycloneSSL'):
        origin = a.root.parent / repository
        for directory, dirs, names in os.walk(origin):
            dirs[:] = [x for x in dirs if not x.startswith('out-') and x not in ('.git', '.frama-c', '__pycache__', 'fixes', 'specs')]
            for name in names:
                src = Path(directory) / name
                if src.suffix not in ('.c', '.h'):
                    continue
                assert before[str(src.resolve())] == h(src)
                files[str(Path(repository) / src.relative_to(origin))] = h(src)
    changes = []
    modified = {
        'CycloneTCP/dns_sd/dns_sd_responder.c': prep.TARGETS[:2],
        'CycloneTCP/dns_sd/dns_sd_responder.h': prep.TARGETS[:2],
        'Common/os_port_none.c': prep.TARGETS[2:],
        'Common/os_port_none.h': prep.TARGETS[2:],
    }
    for rel, names in modified.items():
        old = (a.root.parent / rel).read_text()
        rows = m.extract(old)
        edits = []
        for name in names:
            selected = [x for x in rows if x['function'] == name]
            if name.startswith('dnsSd'):
                assert len(selected) == 1
            else:
                assert not selected
                if rel.endswith('.h'):
                    assert len(re.findall(r'^void ' + name + r'\s*\(OsMutex \*mutex\)\s*;', old, re.M)) == 1
            if selected:
                row = selected[0]
                edits.append((row['start'], row['end'], name, old[row['start']:row['end']]))
            elif rel.endswith('.c'):
                signatures = list(re.finditer(r'^void ' + name + r'\s*\(OsMutex \*mutex\)\s*\{', old, re.M))
                assert len(signatures) == 1
                body = old[signatures[0].end():old.index('}', signatures[0].end())]
                assert not re.sub(r'/\*.*?\*/|//[^\n]*', '', body, flags=re.S).strip()
                start = signatures[0].start()
                edits.append((start, start, name, ''))
        for variant in ('reference', 'candidate'):
            expected = old
            for start, end, name, original in sorted(edits, reverse=True):
                replacement = blocks[name] + '\n' if variant == 'reference' and rel.endswith('.c') else '\n' * original.count('\n')
                expected = expected[:start] + replacement + expected[end:]
            actual = (a.view / variant / rel).read_text()
            assert actual == expected
            assert m.c_tokens(actual) == m.c_tokens(old)
        changes.append({'path': rel, 'original_sha256': h(a.root.parent / rel),
                        'edits': [{'start': x, 'end': y, 'function': n, 'original_contract': o}
                                  for x, y, n, o in edits]})
    for rel, digest in files.items():
        if rel not in modified:
            for variant in ('reference', 'candidate'):
                assert h(a.view / variant / rel) == digest
    effective, deps, bodies, commands = {}, {}, {}, {}
    share = Path(json.loads((a.view / 'share-path.json').read_text())['path'])
    old_argv = shlex.split((a.baseline / 'dns_sd__dns_sd_responder.c/parse-command.txt').read_text())
    original_frontend = old_argv[1:old_argv.index('dns_sd/dns_sd_responder.c')]
    def expected_frontend(forest):
        output = []
        def map_path(value):
            path = Path(value) if Path(value).is_absolute() else a.root / value
            if not path.exists():
                return value
            if '/proof/frama-c/models/' in str(path):
                return str(path)
            try:
                return str(forest / path.relative_to(a.root.parent))
            except ValueError:
                return str(path)
        for flag in original_frontend:
            if not flag.startswith('-cpp-extra-args='):
                output.append(flag)
                continue
            words = shlex.split(flag.split('=', 1)[1])
            mapped, following = [], False
            for word in words:
                if following:
                    mapped.append(map_path(word))
                    following = False
                elif word in ('-include', '-imacros', '-I', '-iquote', '-isystem', '-idirafter'):
                    mapped.append(word)
                    following = True
                elif word.startswith('-I'):
                    mapped.append('-I' + map_path(word[2:]))
                else:
                    mapped.append(word)
            assert not following
            output.append('-cpp-extra-args=' + shlex.join(mapped))
        return output
    old_import=json.loads((a.view/'imported-argv.json').read_text())
    assert json.loads((a.view/'imported-status.json').read_text())=={'returncode':1,'timeout':False}
    new_import=json.loads(json.dumps(old_import))
    for flag,path in [('-acsl-import',a.out/'contracts.acsl'),('-audit-prepare',a.out/'imported-audit.json'),('-ocode',a.out/'imported.c')]:
        index=new_import['argv'].index(flag)+1;new_import['argv'][index]=str(path)
    save(a.out/'imported-argv.json',new_import)
    with (a.out/'imported.log').open('xb') as log:
        try:run=subprocess.run(new_import['argv'],cwd=new_import['cwd'],stdout=log,stderr=subprocess.STDOUT,timeout=90);status={'returncode':run.returncode,'timeout':False}
        except subprocess.TimeoutExpired:status={'returncode':None,'timeout':True}
    save(a.out/'imported-status.json',status);assert status=={'returncode':0,'timeout':False}
    # Reconstruct the frontend from the original profile before accepting old argv.
    for label, variant in [('reference', 'reference'), ('bare', 'candidate'), ('imported', 'candidate')]:
        record_dir=a.out if label=='imported' else a.view
        status = json.loads((record_dir / (label + '-status.json')).read_text())
        assert status == {'returncode': 0, 'timeout': False}
        command = json.loads((record_dir / (label + '-argv.json')).read_text())
        assert command['cwd'] == str(a.view / variant / 'CycloneTCP')
        argv = command['argv']
        assert argv[0] == 'frama-c'
        unit_args = [str((a.view / variant / 'CycloneTCP' / x).resolve()) if x.startswith('../')
                     else str(a.view / variant / 'CycloneTCP' / x) for x in prep.UNITS]
        first = argv.index(unit_args[0])
        assert argv[first:first + len(unit_args)] == unit_args
        assert argv[first + len(unit_args):] == [
            '-then', '-print', '-no-unicode', '-audit-prepare', str(record_dir / (label + '-audit.json')),
            '-ocode', str(record_dir / (label + '.c'))]
        if label == 'imported':
            assert argv[first-3:first] == ['-acsl-import-keep-unused-symbols', '-acsl-import', str(a.out / 'contracts.acsl')]
            frontend = argv[1:first-3]
        else:
            frontend = argv[1:first]
        assert frontend == expected_frontend(a.view / variant)
        commands[label] = {'command': command, 'frontend': frontend,
                           'log_sha256': h(record_dir / (label + '.log')),
                           'printed_sha256': h(record_dir / (label + '.c'))}
        printed = (record_dir / (label + '.c')).read_text()
        effective[label] = {r['function']: re.sub(r'\s+', ' ', r['body']).strip()
                            for r in m.extract(printed)}
        bodies[label] = {}
        for name in prep.TARGETS:
            ret = 'error_t' if name in prep.TARGETS[:2] else 'void'
            signatures = list(re.finditer(r'^' + ret + r'\s+' + name + r'\s*\([^;{}]*\)\s*\{', printed, re.M))
            assert len(signatures) == 1
            start = signatures[0].end() - 1
            depth, end = 0, None
            for token in m.TOKENS.finditer(printed, start):
                if token[0] == '{':
                    depth += 1
                elif token[0] == '}':
                    depth -= 1
                    if depth == 0:
                        end = token.end()
                        break
            assert end is not None
            bodies[label][name] = m.c_tokens(printed[start:end])
        assert all(x + '(' not in bodies[label][name] for name in prep.TARGETS[:2]
                   for x in ('printf', 'osSuspendAllTasks', 'osResumeAllTasks'))
        assert 'context->running=1;' in bodies[label]['dnsSdResponderStart']
        assert 'context->running=0;' in bodies[label]['dnsSdResponderStop']
        paths = m.stable_dependencies(m.audit_sources(record_dir / (label + '-audit.json'), Path(command['cwd'])))
        paths = [share / str(p)[len('/FRAMAC_SHARE/'):] if str(p).startswith('/FRAMAC_SHARE/') else p for p in paths]
        deps[label] = {str(p): h(p) for p in paths}
    rule, normalized = prep.check_bodies(bodies)
    assert effective['reference'] == effective['imported']
    assert all(n in effective['reference'] and n not in effective['bare'] for n in prep.TARGETS)
    assert {k: v for k, v in effective['reference'].items() if k not in prep.TARGETS} == effective['bare']
    def normalized_frontend(label, variant):
        return [s.replace(str(a.view / variant), 'PRIVATE_VIEW') for s in commands[label]['frontend']]
    assert normalized_frontend('reference', 'reference') == normalized_frontend('bare', 'candidate') == normalized_frontend('imported', 'candidate')
    def normalized_deps(label, variant):
        return sorted(p.replace(str(a.view / variant), 'PRIVATE_VIEW') for p in deps[label])
    assert normalized_deps('reference', 'reference') == normalized_deps('bare', 'candidate') == normalized_deps('imported', 'candidate')
    save(a.out / 'profile-body-audit.json', {'trace_active': False, 'raw_body_tokens': bodies,
         'normalization': rule, 'normalized_body_tokens': normalized, 'commands': commands,
         'original_frontend': original_frontend, 'prior_capture': str(a.prior_capture),
         'prior_inputs_before_sha256': h(a.prior_capture / 'inputs-before.json'),
         'scope': 'Two prior successful reference/bare zero-goal records reused; one corrected concrete1/0 sidecar import. Exact effective contracts and bodies/dependencies matched; original failed macro import preserved. No semantic clause change or substantive analysis.'})
    save(a.out / 'consumption.json', {
        'source_inputs': files, 'changes': changes,
        'matched_effective_contracts': {n: effective['imported'][n] for n in prep.TARGETS},
        'all_effective_interfaces': len(effective['imported']), 'unchanged_interfaces_equal': True,
        'candidate_functions': prep.TARGETS, 'frontend': commands['imported']['frontend'],
        'sources': [str(a.view / 'candidate/CycloneTCP' / u) for u in prep.UNITS],
        'cwd': str(a.view / 'candidate/CycloneTCP'), 'sidecar': str(a.out / 'contracts.acsl'),
        'sidecar_sha256': h(a.out / 'contracts.acsl'), 'dependencies': deps, 'root': str(a.root),
        'original': str(a.view / 'reference/CycloneTCP'), 'view': str(a.view),
        'reused_zero_goal_records': True, 'normalization': rule,
        'reviewed': False, 'accepted': False, 'certified': False})
    print(json.dumps({'interfaces': len(effective['imported']), 'units': len(prep.UNITS),
                      'parse_invocations': 1, 'prior_parse_records': 2, 'redundant_scope_normalization': rule}))

if __name__ == '__main__':
    main()
