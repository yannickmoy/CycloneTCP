"""ann.py FILE...: attach specs/<file>.spec to the C file (pristine copy or csrc/ when a fix exists) -> view.
Sections:  @@ contract F | @@ loop F K | @@ before F "text" [N] | @@ global   (body = ACSL without comment marks)
@@ callsat F "text" [N] is the same as before. The result's C tokens are checked equal to the input's."""
import re, sys
from pathlib import Path
S = Path(__file__).resolve().parent; C = Path('@ROOT@')
TOK = re.compile(r'/\*.*?\*/|//[^\n]*|"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'|\w+|\s+|[^\w\s]', re.S)
def toks(t): return [m[0] for m in TOK.finditer(t) if not m[0].isspace() and not m[0].startswith(('/*', '//'))]
def mask(t): return TOK.sub(lambda m: re.sub(r'[^\n]', ' ', m[0]) if m[0].startswith(('/*', '//', '"', "'")) else m[0], t)
def source(f): return S/'csrc'/f if (S/'csrc'/f).exists() else C/f
def definition(t, m, f):
    for x in re.finditer(r'^[A-Za-z_][\w \t\*\(\)]*?\b%s\s*\(' % re.escape(f), m, re.M):
        i = m.index('(', x.end()-1); d = 0
        while True:
            d += (m[i] == '(') - (m[i] == ')'); i += 1
            if not d: break
        j = i
        while m[j].isspace(): j += 1
        if m[j] != '{': continue
        k = j; d = 0
        while True:
            d += (m[k] == '{') - (m[k] == '}'); k += 1
            if not d: return x.start(), j, k
    raise SystemExit('no definition of ' + f)
def loops(m, a, b):
    out = []; dow = []
    for x in re.finditer(r'\b(for|while|do)\b', m[a:b]):
        p = a + x.start()
        if x[1] == 'while':
            q = p - 1
            while m[q].isspace(): q -= 1
            e = m.index('(', p); d = 0
            while True:
                d += (m[e] == '(') - (m[e] == ')'); e += 1
                if not d: break
            while m[e].isspace(): e += 1
            if m[q] == '}' and m[e] == ';' and any(True for _ in dow): dow.pop(); continue
        if x[1] == 'do': dow.append(p)
        out.append(p)
    return out
def annotate(file, text=None, spec=None):
    t = text or source(file).read_bytes().decode('latin-1'); m = mask(t); ins = []
    spec = spec or (S/'specs'/(file.replace('/', '__') + '.spec')).read_text()
    for sec in re.split(r'^@@ ', spec, flags=re.M)[1:]:
        head, body = sec.split('\n', 1); body = re.sub(r'(?<=[\w\)\]])\s*\.\.\s*(?=[\w\(\\])', ' .. ', body.strip()); h = re.match(r'(\w+)(?: (\w+))?(?: (.*))?$', head.strip())
        if not body and h[1] != 'model': continue
        c = '/*@ ' + body + '\n*/\n'
        if h[1] == 'model': continue
        if h[1] == 'global': ins.append((m.index('\n', [x.start() for x in re.finditer(r'^#include', m, re.M)][-1]) + 1, c)); continue
        a, j, b = definition(t, m, h[2])
        if h[1] == 'contract': ins.append((a, c))
        elif h[1] == 'loop':
            L = loops(m, j, b); k = int(h[3])
            if k >= len(L): raise SystemExit(f'{h[2]}: only {len(L)} loops')
            ins.append((L[k], c))
        else:
            q = re.match(r'"(.*)"(?: (\d+))?$', h[3]); p = j
            for _ in range(int(q[2] or 0) + 1):
                p = t.find(q[1], p + 1)
                if p < 0 or p >= b: raise SystemExit(f'{h[2]}: text not found: {q[1]}')
            ins.append((p, c))
    for p, c in sorted(ins, key=lambda x: -x[0]): t = t[:p] + c + t[p:]
    return t
if __name__ == '__main__':
    for f in sys.argv[1:]:
        o = annotate(f); assert toks(o) == toks(source(f).read_bytes().decode('latin-1')), 'C changed'
        (S/'view/CycloneTCP'/f).write_bytes(o.encode('latin-1'))
