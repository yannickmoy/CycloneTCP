#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-or-later
"""Pinned vendor headers/configurations for host-profile proof attempts.

This supplies build inputs, not MMIO, interrupt, assembly, or device contracts.
"""
import json
import hashlib
from pathlib import Path
import subprocess
import replay_sdk_profile as replay


def file_digest(path):
    value = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            value.update(block)
    return value.hexdigest()


class SdkProfiles:
    def __init__(self, root, sdk_root, selected_files, manifest_path=None):
        self.root = root
        self.sdk_root = sdk_root.resolve()
        self.manifest_path = manifest_path or root / 'proof/frama-c/codebase/sdk-profiles.json'
        self.manifest = json.loads(self.manifest_path.read_text())
        expected = self.manifest['observed_environment']
        if replay.output(['gcc', '-dumpfullversion']) != expected['gcc']:
            raise ValueError('GCC differs from the pinned SDK profile environment')
        if replay.output(['git', '-C', str(root.parent / 'Common'), 'rev-parse', 'HEAD']) != expected['common_commit']:
            raise ValueError('Common revision differs from the pinned SDK profile environment')
        self.profiles = {name: p for name, p in self.manifest['profiles'].items()
                         if name in selected_files and p['observed_native_exit_code'] == 0
                         and p['observed_parse_exit_code'] == 0}
        self.inputs = {str(self.manifest_path): replay.digest(self.manifest_path)}
        for name, expected in self.manifest['shared_input_sha256'].items():
            if replay.digest(root / name) != expected:
                raise ValueError('SDK shared input changed; review its profile: ' + name)
        for name, p in self.profiles.items():
            if replay.digest(root / name) != p['source_sha256']:
                raise ValueError('SDK source changed; review its profile: ' + name)
        self.repositories = sorted({n for p in self.profiles.values() for n in p['repositories']})
        self.commits = self.check_repositories()
        # Freeze the actual tracked SDK files present in sparse checkouts.
        for name in self.repositories:
            repo = self.sdk_root / name
            files = subprocess.check_output(['git', '-C', str(repo), 'ls-files', '-z']).decode().split('\0')
            for filename in files:
                path = repo / filename
                if filename and path.is_file():
                    self.inputs[str(path)] = file_digest(path)

    def check_repositories(self):
        return {name: replay.ensure_repo(name, self.manifest['repositories'][name],
                                        self.sdk_root, False)
                for name in self.repositories}

    def prepare(self, file, folder):
        profile = self.profiles.get(file)
        if profile is None:
            return None
        cfg = folder / 'profile-config'
        values = {'ROOT': self.root, 'SDK_ROOT': self.sdk_root, 'PROFILE_CONFIG': cfg}
        for name in profile['config_recipes']:
            recipe = self.manifest['config_recipes'][name]
            dest = cfg / name
            dest.parent.mkdir(parents=True, exist_ok=True)
            if dest.exists() or dest.is_symlink():
                dest.unlink()
            source = Path(replay.expand(recipe['source'], values))
            if recipe['kind'] == 'symlink':
                dest.symlink_to(source)
            elif recipe['kind'] == 'copy_template':
                text = source.read_text()
                for old, new in recipe['replacements']:
                    if old not in text:
                        raise ValueError('Missing SDK template replacement: ' + old)
                    text = text.replace(old, new)
                dest.write_text(text)
                if replay.digest(dest) != recipe['sha256']:
                    raise ValueError('SDK template output changed: ' + name)
            else:
                raise ValueError('Unknown SDK configuration recipe')
        return {
            'extra_args': [replay.expand(x, values) for x in profile['extra_args']],
            'feature_overrides': profile['feature_overrides'],
            'commits': {name: self.commits[name] for name in profile['repositories']},
            'configuration_sha256': {str(cfg / name): replay.digest(cfg / name)
                                     for name in profile['config_recipes']},
            'scope': self.manifest['scope'],
        }

    def check(self):
        if self.check_repositories() != self.commits:
            raise ValueError('SDK repositories changed during verification')
        for name, expected in self.inputs.items():
            if file_digest(Path(name)) != expected:
                raise ValueError('SDK input changed during verification: ' + name)
