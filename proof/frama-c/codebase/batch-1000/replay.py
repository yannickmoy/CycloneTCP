#!/usr/bin/env python3
"""Replay the batch-1000 results. Run with frama-c, frama-c-gui and the solvers on PATH.

  replay.py prepare WORK [SDKS]      rebuild the workspace: annotated sources, contexts, models, configurations.
                                     SDKS: folder with the vendor headers (see sdk-sources.json); only the drivers need it
  replay.py eva WORK FILE            Eva on one file, all its functions; prints the open properties
  replay.py wp WORK FILE FUNCTION    WP alone on one function
  replay.py gui-eva WORK FILE        GUI on the Eva run
  replay.py gui-wp WORK FILE FUNCTION
  replay.py termination WORK SECONDS termination of all functions by WP, resumable
  replay.py tally WORK               merge the runs of the current text -> WORK/runs/tally2.json
FILE is a path such as http/http_server.c."""
import json, os, shutil, subprocess, sys
from pathlib import Path
H = Path(__file__).resolve().parent; ROOT = H.parents[3]; BASE = ROOT.parent
if len(sys.argv) < 3: sys.exit(__doc__)
mode, W, rest = sys.argv[1], Path(sys.argv[2]).resolve(), sys.argv[3:]
TOOLS = next((p for p in (BASE, BASE.parent) if (p / '.proof-tools').exists()), BASE) / '.proof-tools'
PL = json.loads((H / 'plan.json').read_text())
def prepare():
    W.mkdir(parents=True); (W / 'runs').mkdir(); (W / 'cache').mkdir(); (W / 'view').mkdir(); (W / 'csrc').mkdir()
    for n in ('Common', 'CycloneCRYPTO', 'CycloneSSL'): (W / 'view' / n).symlink_to(BASE / n)
    shutil.copytree(ROOT, W / 'view/CycloneTCP', ignore=shutil.ignore_patterns('proof', 'fixes', '.git', '__term.c'))
    if rest: (W / 'sdk').symlink_to(Path(rest[0]).resolve())
    for p in (H / 'work').rglob('*'):
        if p.is_file():
            q = W / p.relative_to(H / 'work'); q.parent.mkdir(parents=True, exist_ok=True)
            q.write_bytes(p.read_bytes().replace(b'@WORK@', str(W).encode()).replace(b'@ROOT@', str(ROOT).encode()).replace(b'@BASE@', str(BASE).encode()).replace(b'@TOOLS@', str(TOOLS).encode()).replace(b'@ALTERGO@', (shutil.which('alt-ergo') or 'alt-ergo').encode()).replace(b'@TOP@', str(TOOLS.parent).encode()))
    print('ready:', W)
def run(a, **env): sys.exit(subprocess.run([sys.executable, *map(str, a)], cwd=W, env={**os.environ, 'MODEL': os.environ.get('MODEL', 'Typed+Cast'), **env}).returncode)
def gui(prefix):
    d = max(W.glob(f'runs/{prefix}-*'), key=lambda p: p.stat().st_mtime); a = json.loads((d / 'argv.json').read_text())['argv']
    i = len(a) - 1 - a[::-1].index('-report'); a = ['frama-c-gui'] + a[1:i - 1]     # without the final report
    if '-wp-report-json' in a: i = a.index('-wp-report-json'); del a[i:i + 2]
    sys.exit(subprocess.run(a, cwd=W / 'view/CycloneTCP').returncode)
if mode == 'prepare': prepare()
elif mode == 'eva': run(['eva.py', rest[0], PL['eva_precision'].get(rest[0], '0'), '7200'])
elif mode == 'wp': run(['wp.py', rest[0], rest[1], '5', '1800'], **({'MODEL': PL['wp_model'][rest[0]]} if rest[0] in PL['wp_model'] else {}), **({'INC': PL['wp_include'][rest[0]]} if rest[0] in PL['wp_include'] else {}))
elif mode == 'gui-eva': gui('eva-' + Path(rest[0]).stem)
elif mode == 'gui-wp': gui('wp-' + rest[1])
elif mode == 'termination': run(['term.py', rest[0]])
elif mode == 'tally': run(['tally2.py'])
else: sys.exit(__doc__)
