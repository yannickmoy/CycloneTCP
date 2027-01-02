"""attach.py IMPORTER_OUT...: finish the attachment check of import_contracts.py for the LLDP files.

Three spelling differences stop the shared tool although the specifications agree:
 * libc's error() makes Frama-C rename the local 'error' to 'error_0', a name the importer cannot look up;
 * imported types are printed with typedefs expanded;
 * "&(p->f[0])" is printed without its redundant parentheses.
The C name is restored before the import and typedefs are expanded on both sides; then the tool's own strict
comparison runs (bodies, contracts, logic, declarations). Any other difference fails."""
import importlib.util, json, os, re, subprocess, sys
from pathlib import Path
H = Path(__file__).resolve().parent
ROOT = Path(os.environ.get('ROOT', H / 'pub/ws/CycloneTCP')).resolve()
sys.path.insert(0, str(ROOT / 'proof/frama-c/specs/tools'))
import import_contracts as M, body_annotations as B
spec = importlib.util.spec_from_file_location('bsd', ROOT / 'proof/frama-c/codebase/bsd-socket-misc/verify.py'); V = importlib.util.module_from_spec(spec); spec.loader.exec_module(V)
PAREN = re.compile(r'&\s*\((\(?\w+(?:(?:->|\.)\w+|\[\w+\])+\)?)\)')
def norm(text, table):
    text = V.expand(M, text, table); out = []; last = 0
    for s, e, raw in M.comments(text): out += [text[last:s], PAREN.sub(r'&\1', raw)]; last = e
    return ''.join(out) + text[last:]
bad = 0
for o in map(lambda x: Path(x).resolve(), sys.argv[1:]):
    try:
        info = json.loads((o / 'check-imported-attachments.argv.json').read_text()); argv = info['argv']
        acsl = o / 'resolved/project.acsl'; fixed = o / 'resolved/project-c-names.acsl'; eff = o / 'effective-c-names.c'
        text = M.read(acsl); locals_ = set(re.findall(r'^\s+[\w \*]+?\b(\w+)_0;', M.read(o / 'normalized-project.c'), re.M))
        for n in locals_: text = re.sub(rf'\b{n}_0\b', n, text)
        fixed.write_bytes(M.encoded(text))
        argv = [str(fixed) if x == str(acsl) else str(eff) if x.endswith('/effective-imported-project.c') else x for x in argv]
        r = subprocess.run(argv, cwd=info['cwd'], capture_output=True, text=True); (o / 'attach.log').write_text(r.stdout + r.stderr)
        if r.returncode: raise ValueError('import failed: ' + ' '.join([l for l in r.stdout.split('\n') if 'Error' in l or 'Failure' in l or 'unbound' in l][:3]))
        table = V.typedefs(M.read(o / 'normalized.c'))
        res = B.check_equivalent(M.annotation_api(), *(norm(M.read(o / f), table) for f in ('normalized-labeled-project.c', 'effective-c-names.c')))
        (o / 'attach.json').write_text(json.dumps(dict(res, valid=True, renamed_locals=sorted(locals_)), indent=1)); print(o.name, 'OK', json.dumps(res)[:200], sorted(locals_))
    except (ValueError, OSError) as e: bad = 1; print(o.name, 'FAIL', str(e)[:400])
sys.exit(bad)
