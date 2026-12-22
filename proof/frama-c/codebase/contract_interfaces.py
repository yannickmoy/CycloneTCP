#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-or-later
"""Expose existing definition contracts after complete public types are visible.

Generated units contain declarations only. They neither inline callee bodies nor
invent or prove specifications. Source guards and exact contracts are retained.
"""
import collections
import hashlib
import json
from pathlib import Path
import re


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def active_guards(text):
    # Comments cannot contribute preprocessor control flow. Preserve newlines.
    text = re.sub(r'/\*.*?\*/|//[^\n]*', lambda m: '\n' * m[0].count('\n'), text, flags=re.S)
    text = text.replace('\\\n', ' ')
    stack = []
    for match in re.finditer(r'^\s*#\s*(if|ifdef|ifndef|elif|else|endif)\b([^\n]*)', text, re.M):
        kind = match[1]
        directive = '#' + kind + match[2].rstrip() + '\n'
        if kind in ('if','ifdef','ifndef'):
            stack.append([directive])
        elif kind in ('elif','else'):
            if not stack: raise ValueError('Unmatched preprocessor branch')
            stack[-1].append(directive)
        else:
            if not stack: raise ValueError('Unmatched preprocessor end')
            stack.pop()
    return ''.join(''.join(frame) for frame in stack), len(stack)


def attached_contract(text, function):
    prefix = text[:function['start']]
    matches = list(re.finditer(r'/\*@.*?\*/', prefix, re.S))
    if not matches: raise ValueError('Missing definition contract: '+function['name'])
    match = matches[-1]
    tail = prefix[match.end():]
    if re.sub(r'^\s*#endif[^\n]*', '', tail, flags=re.M).strip():
        raise ValueError('Non-attached definition contract: '+function['name'])
    opening, depth = active_guards(prefix[:match.start()])
    trace = re.search(r'^\s*#define\s+TRACE_LEVEL\s+([^\n]+)',text,re.M)
    if re.search(r'\bTRACE_LEVEL\b', opening):
        if not trace: raise ValueError('Unresolved callee trace level')
        opening = re.sub(r'\bTRACE_LEVEL\b',lambda _: '('+trace[1].strip()+')',opening)
    return opening + match[0] + '\n' + function['signature'] + ';\n' + '#endif\n'*depth


class ContractInterfaces:
    def __init__(self, root, inventory, manifest_path):
        self.root = root
        self.manifest_path = manifest_path
        self.manifest_hash = digest(manifest_path)
        self.names = json.loads(manifest_path.read_text())
        candidates = collections.defaultdict(list)
        for fn in inventory['functions']:
            if not re.search(r'\bstatic\b', fn['signature']):
                candidates[(fn['file'],fn['name'])].append(fn)
        self.entries = {}
        self.sources = {}
        for entry in self.names:
            key = (entry['source'],entry['name'])
            functions = candidates.get(key,[])
            if len(functions)!=1:
                raise ValueError('Contract interface requires a unique definition: '+str(key))
            fn = functions[0]
            source = root / fn['file']
            text = self.sources.setdefault(fn['file'], source.read_bytes().decode('latin1'))
            # Inventory character offsets use UTF-8 where the file is UTF-8.
            try: text = source.read_text(encoding='utf-8')
            except UnicodeDecodeError: pass
            self.sources[fn['file']] = text
            self.entries[fn['name']] = (fn,attached_contract(text,fn))

    def generate(self, source_files, folder, force_names=None):
        available = set(source_files)
        text = '\n'.join((self.root/p).read_bytes().decode('latin1') for p in source_files)
        called = set(re.findall(r'\b(\w+)\s*\(',text)) if force_names is None else set(force_names)
        entries = [(name,fn,annotation) for name,(fn,annotation) in self.entries.items()
                   if name in called and fn['file'] not in available]
        if not entries: return None
        includes = ['#include "core/net.h"']
        for source in sorted({fn['file'] for _,fn,_ in entries}):
            # Include the callee's declared types/globals, not its executable body.
            data = self.sources[source]
            prefix = data[:min(f['start'] for f,_ in self.entries.values() if f['file']==source)]
            for match in re.finditer(r'^\s*(#\s*include\s+[<"][^>"\n]+[>"])',prefix,re.M):
                opening, depth = active_guards(prefix[:match.start()])
                includes.append(opening+match[1]+'\n'+'#endif\n'*depth)
        body = '/* Generated from existing source contracts; no callee implementations. */\n'
        body += '\n'.join(dict.fromkeys(includes))+'\n\n'
        body += '\n'.join('/* '+fn['file']+': '+name+' */\n'+annotation for name,fn,annotation in sorted(entries))
        folder.mkdir(parents=True,exist_ok=True)
        path = folder / 'callee-contracts.c';path.write_text(body)
        return {'path':str(path),'sha256':digest(path),
                'manifest_sha256':self.manifest_hash,
                'contracts':[{'source':fn['file'],'name':name,'source_sha256':digest(self.root/fn['file'])}
                             for name,fn,_ in sorted(entries)],
                'scope':'Existing callee contracts only; implementations are not proved or imported'}
