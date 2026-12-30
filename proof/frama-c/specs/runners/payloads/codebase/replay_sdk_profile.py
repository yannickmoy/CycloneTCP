#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-or-later
"""Replay a pinned SDK compilation/parse diagnostic; never emits proof success."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import shlex
import subprocess
import sys


def output(command, cwd=None):
    return subprocess.check_output(command, cwd=cwd, text=True).strip()


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def expand(text, values):
    for key, value in values.items():
        text = text.replace('${' + key + '}', str(value))
    if '${' in text:
        raise ValueError('Unknown placeholder: ' + text)
    return text


def ensure_repo(name, specification, sdk_root, fetch):
    path = sdk_root / name
    if not path.exists():
        if not fetch:
            raise ValueError(f'Missing {path}; use --fetch to download its pinned revision')
        path.mkdir(parents=True)
        subprocess.run(['git', 'init', '--quiet', str(path)], check=True)
        subprocess.run(['git', '-C', str(path), 'remote', 'add', 'origin', specification['url']], check=True)
        subprocess.run(['git', '-C', str(path), 'fetch', '--depth=1', '--filter=blob:none',
                        'origin', specification['commit']], check=True, timeout=300)
        if specification['sparse_directories'] is not None:
            subprocess.run(['git', '-C', str(path), 'sparse-checkout', 'init', '--cone'], check=True)
            subprocess.run(['git', '-C', str(path), 'sparse-checkout', 'set',
                            *specification['sparse_directories']], check=True)
        subprocess.run(['git', '-C', str(path), 'checkout', '--quiet', '--detach',
                        specification['commit']], check=True, timeout=300)
    actual = output(['git', '-C', str(path), 'rev-parse', 'HEAD'])
    if actual != specification['commit']:
        raise ValueError(f'{path}: expected revision {specification["commit"]}, found {actual}')
    if output(['git', '-C', str(path), 'status', '--porcelain', '--untracked-files=normal']):
        raise ValueError(f'{path} has local changes; use an unchanged SDK checkout')
    return actual


def run(command, root, folder, name, timeout):
    (folder / (name + '-command.txt')).write_text(shlex.join(command) + '\n')
    with (folder / (name + '.log')).open('w') as stream:
        try:
            result = subprocess.run(command, cwd=root, stdout=stream, stderr=subprocess.STDOUT,
                                    timeout=timeout)
            return {'exit_code': result.returncode, 'timeout': False}
        except subprocess.TimeoutExpired:
            return {'exit_code': None, 'timeout': True}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('source', nargs='?', help='exact C path from sdk-profiles.json')
    ap.add_argument('--root', type=Path, default=Path.cwd(), help='CycloneTCP checkout root')
    ap.add_argument('--manifest', type=Path)
    ap.add_argument('--sdk-root', type=Path)
    ap.add_argument('--out', type=Path, help='new diagnostic output directory; must not exist')
    ap.add_argument('--fetch', action='store_true', help='download missing pinned SDK checkouts only')
    ap.add_argument('--parse', action='store_true', help='also parse with Frama-C; no Eva/WP proofs')
    ap.add_argument('--list', action='store_true')
    ap.add_argument('--timeout', type=int, default=45)
    args = ap.parse_args()
    root = args.root.resolve()
    here = root / 'proof/frama-c/codebase'
    manifest_path = (args.manifest or here / 'sdk-profiles.json').resolve()
    manifest = json.loads(manifest_path.read_text())
    if manifest['schema_version'] != 1:
        raise ValueError('Unsupported SDK profile schema')
    if args.list:
        for name, profile in manifest['profiles'].items():
            status = 'parsed' if profile['observed_parse_exit_code'] == 0 else 'blocked'
            print(status, name)
        return 0
    if args.source not in manifest['profiles']:
        ap.error('source must name a profile; use --list')
    profile = manifest['profiles'][args.source]
    for name, expected in {**manifest['shared_input_sha256'],
                           args.source: profile['source_sha256']}.items():
        if digest(root / name) != expected:
            raise ValueError(f'{name} differs from the recorded inputs; update/review the manifest first')
    common = root.parent / 'Common'
    if output(['git', '-C', str(common), 'rev-parse', 'HEAD']) != manifest['observed_environment']['common_commit']:
        raise ValueError('Common revision differs from the recorded environment')
    gcc = output(['gcc', '-dumpfullversion'])
    if gcc != manifest['observed_environment']['gcc']:
        raise ValueError('GCC differs from the recorded version: ' + gcc)
    frama = output(['frama-c', '-version']) if args.parse else None
    if args.parse and frama != manifest['observed_environment']['frama_c']:
        raise ValueError('Frama-C differs from the recorded version: ' + str(frama))
    sdk_root = (args.sdk_root or here / 'out-sdk-cache').resolve()
    commits = {name: ensure_repo(name, manifest['repositories'][name], sdk_root, args.fetch)
               for name in profile['repositories']}
    folder = (args.out or here / 'out-sdk-replay' / args.source.replace('/', '__')).resolve()
    folder.mkdir(parents=True, exist_ok=False)
    cfg = folder / 'profile-config'
    values = {'ROOT': root, 'SDK_ROOT': sdk_root, 'PROFILE_CONFIG': cfg}
    for name in profile['config_recipes']:
        recipe = manifest['config_recipes'][name]
        dest = cfg / name
        dest.parent.mkdir(parents=True, exist_ok=True)
        source = Path(expand(recipe['source'], values))
        if not source.exists():
            raise ValueError('Missing SDK template/header: ' + str(source))
        if recipe['kind'] == 'symlink':
            dest.symlink_to(source)
        elif recipe['kind'] == 'copy_template':
            text = source.read_text()
            for old, new in recipe['replacements']:
                if old not in text:
                    raise ValueError('Template replacement not found: ' + old)
                text = text.replace(old, new)
            dest.write_text(text)
            if digest(dest) != recipe['sha256']:
                raise ValueError('Generated template differs from recorded output: ' + name)
        else:
            raise ValueError('Unknown config recipe')
    netcfg = folder / 'config'
    netcfg.mkdir()
    text = '#include "' + str(here / 'config/net_config.h') + '"\n'
    for key, value in profile['feature_overrides'].items():
        if not re.fullmatch(r'\w+', key) or not re.fullmatch(r'\w+', value):
            raise ValueError('Invalid feature override')
        text += '#undef ' + key + '\n#define ' + key + ' ' + value + '\n'
    (netcfg / 'net_config.h').write_text(text)
    dependencies = [root / 'config', root.parent / 'CycloneCRYPTO',
                    root.parent / 'CycloneCRYPTO/config', root.parent / 'CycloneSSL',
                    root.parent / 'CycloneSSL/config']
    flags = ['-std=c11', '-U__linux__', '-U__FreeBSD__', '-I' + str(common), '-I.',
             '-I' + str((root / args.source).parent), '-I' + str(netcfg), '-Iproof/frama-c/config',
             *['-I' + str(p) for p in dependencies if p.is_dir()],
             *[expand(x, values) for x in profile['extra_args']]]
    record = {'scope': manifest['scope'], 'source': args.source, 'sdk_commits': commits,
              'manifest_sha256': digest(manifest_path), 'gcc': gcc, 'frama_c': frama,
              'full_contract_certificate': False}
    record['native'] = run(['gcc', *flags, '-fsyntax-only', args.source], root, folder, 'native', args.timeout)
    if record['native']['exit_code'] == 0 and args.parse:
        major, minor = gcc.split('.')[:2]
        cpp = ['-include', str(root / 'proof/frama-c/models/string-no-non-escaping/string.h'),
               *flags, '-D__GNUC__=' + major, '-D__GNUC_MINOR__=' + minor,
               '-include', str(common / 'error.h'), '-include', 'strings.h']
        command = ['frama-c', '-machdep', 'x86_64', '-cpp-extra-args=' + shlex.join(cpp),
                   args.source, '-print', '-ocode', str(folder / 'parsed.c')]
        record['parse'] = run(command, root, folder, 'parse', args.timeout)
    (folder / 'result.json').write_text(json.dumps(record, indent=2) + '\n')
    print(json.dumps({'source': args.source, 'native': record['native'],
                      'parse': record.get('parse'), 'full_contract_certificate': False,
                      'evidence': str(folder)}, indent=2))
    return 0 if record['native']['exit_code'] == 0 and (not args.parse or record.get('parse', {}).get('exit_code') == 0) else 1


if __name__ == '__main__':
    try:
        raise SystemExit(main())
    except (ValueError, OSError, subprocess.SubprocessError) as error:
        print(str(error), file=sys.stderr)
        raise SystemExit(2)
