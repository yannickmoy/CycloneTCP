#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-or-later
"""Inventory core definitions before preprocessing; never drop disabled code."""
import hashlib
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[3]
PATTERN = re.compile(r'^([\w \t*\n]+?)\b(\w+)\s*\(([^;{}]*?)\)\s*\{', re.M)


def definitions(text):
    # Keep offsets and newlines, but hide comments, strings and directives.
    masked = re.sub(r'/\*[\s\S]*?\*/|//[^\n]*|"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'',
                    lambda m: ''.join('\n' if c == '\n' else ' ' for c in m[0]), text)
    lines, directive = [], False
    for line in masked.splitlines(keepends=True):
        if directive or line.lstrip().startswith('#'):
            directive = line.rstrip('\r\n').endswith('\\')
            lines.append(''.join('\n' if c == '\n' else ' ' for c in line))
        else:
            lines.append(line)
    masked = ''.join(lines)
    result = []
    end = 0
    for match in PATTERN.finditer(masked):
        if match.start() < end or match[2] in {'if', 'while', 'for', 'switch'}:
            continue
        depth, end = 1, match.end()
        while depth and end < len(masked):
            depth += (masked[end] == '{') - (masked[end] == '}')
            end += 1
        if depth:
            raise ValueError('Unbalanced function: ' + match[2])
        start = match.start() + len(match[1]) - len(match[1].lstrip())
        result.append({'name': match[2], 'line': text.count('\n', 0, start) + 1,
                       'signature': text[start:match.end() - 1].strip(),
                       'start': start, 'body_start': match.end(), 'end': end})
    return result


def source_inventory(root=ROOT):
    files = sorted((root / 'core').glob('*.[ch]'))
    if not files:
        raise ValueError('No core source files')
    entries, sources = [], {}
    for path in files:
        relative = str(path.relative_to(root))
        text = path.read_text()
        sources[relative] = {'sha256': hashlib.sha256(path.read_bytes()).hexdigest(),
                             'conditional_directives': len(re.findall(r'^\s*#\s*(?:if|ifdef|ifndef|elif|else)\b', text, re.M))}
        for fn in definitions(text):
            entries.append({'file': relative, **fn})
    keys = [(e['file'], e['name']) for e in entries]
    if len(set(keys)) != len(keys):
        raise ValueError('Duplicate source definition requires explicit configuration handling')
    return {'sources': sources, 'functions': entries, 'function_count': len(entries)}


if __name__ == '__main__':
    print(json.dumps(source_inventory(), indent=2))
