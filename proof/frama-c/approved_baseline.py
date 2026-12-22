#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-or-later
"""Pinned upstream plus authorized runtime fixes and the diagnostic return temporary."""
from functools import lru_cache
import hashlib
from pathlib import Path
import subprocess
import tempfile

BASE = '28b61194d167b9abc157fdcb62e0adb4c5b36db5'
PATCH = 'proof/frama-c/core/implementation-fixes.patch'
PATCH_SHA256 = 'b968db5cd02b643c51fc87c307f1bd0a23cca8bf2d243cdd8b63207396d6c7cc'
PREFIX_PATCH = 'proof/frama-c/codebase/ipv4-prefix-fix.patch'
PREFIX_PATCH_SHA256 = '9093f497148e1c242e40f140f302f91c34f5275d2a60c4f35c5ada6bb1f2bad3'
RUNTIME_PATCH = 'proof/frama-c/codebase/runtime-fixes.patch'
RUNTIME_PATCH_SHA256 = '292e7c7b1f0c59d1b4474d6a2949760812f51c44fb73977e13e65eff6a645323'
RETURN_TEMPORARY_PATCH = 'proof/frama-c/codebase/ipv4-hole-return-temporary.patch'
RETURN_TEMPORARY_PATCH_SHA256 = '788437713ec68c3b1ff50cf59ee72868ed3e5fb3d252c3907d7a39be6ad5705e'
FILES = ('core/bsd_socket_options.c', 'core/tcp_misc.c', 'ipv4/ipv4_misc.c',
         'mibs/mib_common.c', 'http/http_client.c', 'snmp/snmp_agent_message.c',
         'ipv4/ipv4_frag.c')
INPUTS = ['proof/frama-c/approved_baseline.py', PATCH, PREFIX_PATCH, RUNTIME_PATCH, RETURN_TEMPORARY_PATCH]
CONFIG_SHA256 = {
    'config/fs_port_config.h': 'ca31568f7c1207914bb566c043f3168d68e2a985e98900c2a418a818b1ea4b9b',
    'config/fs_port_custom.h': '7ca9a8eef540176f43af8c8b2aafb4cf015aca4f57db79fbf9e065ac19eb83aa',
}
INPUTS += list(CONFIG_SHA256)

@lru_cache(maxsize=2)
def corrected_sources(root, patch_bytes):
    with tempfile.TemporaryDirectory(prefix='cyclonetcp-approved-fixes-') as td:
        folder = Path(td)
        for name in FILES:
            path = folder / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(subprocess.check_output(['git', 'show', BASE + ':' + name], cwd=root))
        subprocess.run(['git', 'apply', '--check', '-'], input=patch_bytes, cwd=folder, check=True, capture_output=True)
        subprocess.run(['git', 'apply', '-'], input=patch_bytes, cwd=folder, check=True, capture_output=True)
        return {name: (folder / name).read_text() for name in FILES}

def expected_source(root, name):
    # These user-supplied POSIX configuration headers were added after BASE.
    # Pin their complete bytes; do not exempt new production files from review.
    if name in CONFIG_SHA256:
        data = (root / name).read_bytes()
        if hashlib.sha256(data).hexdigest() != CONFIG_SHA256[name]:
            raise RuntimeError('Approved filesystem configuration differs: ' + name)
        return data.decode()
    patch_bytes = (root / PATCH).read_bytes()
    if hashlib.sha256(patch_bytes).hexdigest() != PATCH_SHA256:
        raise RuntimeError('Authorized implementation patch differs from its reviewed digest')
    prefix_bytes = (root / PREFIX_PATCH).read_bytes()
    if hashlib.sha256(prefix_bytes).hexdigest() != PREFIX_PATCH_SHA256:
        raise RuntimeError('Authorized IPv4 prefix patch differs from its reviewed digest')
    runtime_bytes = (root / RUNTIME_PATCH).read_bytes()
    if hashlib.sha256(runtime_bytes).hexdigest() != RUNTIME_PATCH_SHA256:
        raise RuntimeError('Authorized runtime patch differs from its reviewed digest')
    temporary_bytes = (root / RETURN_TEMPORARY_PATCH).read_bytes()
    if hashlib.sha256(temporary_bytes).hexdigest() != RETURN_TEMPORARY_PATCH_SHA256:
        raise RuntimeError('Authorized return-temporary refactoring differs from its reviewed digest')
    if name in FILES:
        return corrected_sources(root, patch_bytes + prefix_bytes + runtime_bytes + temporary_bytes)[name]
    # Some upstream driver comments use legacy encodings. Preserve every byte
    # while comparing C tokens instead of rejecting an otherwise unchanged file.
    return subprocess.check_output(['git', 'show', BASE + ':' + name], cwd=root).decode(
        'utf-8', errors='surrogateescape')
