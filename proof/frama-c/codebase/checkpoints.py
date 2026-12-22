#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-or-later
"""Atomic, input-bound checkpoints for interrupted proof attempts.

A checkpoint is not a certificate. Only the runner's final checks and summary
establish that every selected attempt was completed with unchanged inputs.
"""
import fcntl
import hashlib
import json
import os
from pathlib import Path
import shutil
import tempfile


def digest(path):
    value = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            value.update(block)
    return value.hexdigest()


def atomic_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temporary = tempfile.mkstemp(prefix='.' + path.name + '.', dir=path.parent)
    try:
        with os.fdopen(fd, 'w') as stream:
            json.dump(value, stream, indent=2)
            stream.write('\n')
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, path)
        directory = os.open(path.parent, os.O_RDONLY | os.O_DIRECTORY)
        try:
            os.fsync(directory)
        finally:
            os.close(directory)
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)


def lock_output(out):
    stream = (out / '.runner.lock').open('a')
    try:
        fcntl.flock(stream, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        stream.close()
        raise ValueError('Another runner is using this output directory')
    return stream  # Keep open for the entire invocation.


def executable_inputs(environment, names):
    result = {}
    for name in names:
        found = shutil.which(name, path=environment['PATH'])
        if found is None:
            raise ValueError('Missing proof executable: ' + name)
        path = Path(found).resolve()
        result[name] = {'path': str(path), 'sha256': digest(path)}
    return result


class Checkpoints:
    def __init__(self, out, fingerprint, units, resume=False):
        self.out = out.resolve()
        self.folder = self.out / 'checkpoints'
        self.manifest = self.out / 'run-inputs.json'
        self.units = {name: {f['id'] for f in functions}
                      for name, functions in units.items()}
        document = {'schema_version': 1, 'fingerprint': fingerprint}
        if resume:
            if not self.manifest.exists():
                raise ValueError('Cannot resume without the original run-inputs.json')
            if json.loads(self.manifest.read_text()) != document:
                raise ValueError('Resume inputs, selection, tools or proof settings differ')
        else:
            if (self.manifest.exists() or self.folder.exists() or
                    any(self.out.glob('*/profile.json')) or
                    any(self.out.glob('*/*/result.json'))):
                raise ValueError('Use a new output directory, or --resume with its saved manifest')
            atomic_json(self.manifest, document)
        self.manifest_hash = digest(self.manifest)
        self.folder.mkdir(exist_ok=True)

    def path(self, file):
        if file not in self.units:
            raise ValueError('Unknown checkpoint unit: ' + file)
        return self.folder / (file.replace('/', '__') + '.json')

    def evidence(self, paths):
        result = {}
        for path in paths:
            if path.is_file():
                relative = path.absolute().relative_to(self.out)
                result[str(relative)] = digest(path)
        return result

    def base_evidence(self, folder):
        paths = [p for p in folder.iterdir() if p.is_file() and p.name != 'profile.json']
        for name in ['config', 'profile-config']:
            paths.extend((folder / name).rglob('*'))
        return self.evidence(paths)

    def batch_evidence(self, folder):
        return self.evidence(folder.rglob('*'))

    def validate(self, file, state):
        if state['manifest_sha256'] != self.manifest_hash or state['file'] != file:
            raise ValueError('Checkpoint belongs to another run or unit: ' + file)
        if not set(state['results']) <= self.units[file]:
            raise ValueError('Unexpected checkpoint identities: ' + file)
        if any(r['status'] == 'not_attempted' for r in state['results'].values()):
            raise ValueError('Incomplete attempt stored as a checkpoint result: ' + file)
        for name, expected in state['evidence_sha256'].items():
            relative = Path(name)
            if relative.is_absolute() or '..' in relative.parts:
                raise ValueError('Invalid checkpoint evidence path: ' + name)
            path = self.out / relative
            if not path.is_file() or digest(path) != expected:
                raise ValueError('Checkpoint evidence changed or disappeared: ' + name)

    def load(self, file):
        path = self.path(file)
        if not path.exists():
            return None
        state = json.loads(path.read_text())
        self.validate(file, state)
        return state

    def save(self, file, profile, results, evidence):
        completed = {k: v for k, v in results.items() if v['status'] != 'not_attempted'}
        if not set(completed) <= self.units[file]:
            raise ValueError('Unexpected checkpoint identities: ' + file)
        state = {'file': file, 'manifest_sha256': self.manifest_hash,
                 'profile': profile, 'results': completed,
                 'evidence_sha256': evidence}
        atomic_json(self.path(file), state)

    def check(self, profiles, results):
        if digest(self.manifest) != self.manifest_hash:
            raise ValueError('Run input manifest changed')
        expected_paths = {self.path(file) for file in self.units}
        if set(self.folder.glob('*.json')) != expected_paths:
            raise ValueError('Missing or unexpected unit checkpoints')
        recorded = {}
        for file in self.units:
            state = self.load(file)
            if set(state['results']) != self.units[file]:
                raise ValueError('Incomplete checkpoint unit: ' + file)
            if state['profile'] != profiles[file]:
                raise ValueError('Checkpoint profile differs: ' + file)
            recorded.update(state['results'])
        if recorded != results:
            raise ValueError('Checkpoint results differ from the final aggregation')


def check_rebuilt_profile(previous, current):
    # Callee interfaces for finished functions are retained; pending functions
    # will generate their own interfaces as their attempts start.
    clean = lambda profile: {k: v for k, v in profile.items() if k != 'contract_interfaces'}
    if clean(previous) != clean(current):
        raise ValueError('Rebuilt unit profile differs from its checkpoint')
