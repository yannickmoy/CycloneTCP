#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-or-later
"""Inventory every production definition, retaining file/conditional variants."""
import collections
import hashlib
import importlib.util
import json
import os
import re
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
spec=importlib.util.spec_from_file_location('core_inventory',HERE.parent/'core/inventory.py')
core=importlib.util.module_from_spec(spec);spec.loader.exec_module(core)
# Require a real type token at the start; huge masked register headers must
# not trigger quadratic matching from every blank preprocessor line.
core.PATTERN=re.compile(r'^([ \t]*[A-Za-z_][\w \t*\n]*?)\b(\w+)\s*\(([^;{}]*?)\)\s*\{',re.M)
definitions=core.definitions


def read_source(path):
    data=path.read_bytes()
    try:return data.decode('utf-8')
    except UnicodeDecodeError:return data.decode('latin-1')


def source_inventory(root=ROOT, dirs=None):
    files=[]
    for directory, children, names in os.walk(root):
        children[:]=sorted(c for c in children if not c.startswith('.') and c not in {'proof', 'fixes'}
                           and (Path(directory)!=root or dirs is None or c in dirs))
        files.extend(Path(directory)/n for n in names if Path(n).suffix in {'.c','.h'})
    files.sort()
    if not files:raise ValueError('No production source files in selected scope')
    entries=[];sources={}
    for path in files:
        name=str(path.relative_to(root));text=read_source(path)
        found=definitions(text);counts=collections.Counter(f['name'] for f in found);occurrences=collections.Counter()
        sources[name]={'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'definitions':len(found)}
        for f in found:
            occurrences[f['name']]+=1
            entries.append({**f,'file':name,'id':f"{name}:{f['name']}:{occurrences[f['name']]}",
                            'variant':occurrences[f['name']],'variants_in_file':counts[f['name']]})
    return {'sources':sources,'functions':entries,'function_count':len(entries),
            'c_units':sorted(n for n in sources if n.endswith('.c'))}


if __name__=='__main__':print(json.dumps(source_inventory(),indent=2))
