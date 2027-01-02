#!/usr/bin/env python3
"""Replay the LLDP proofs from the published sidecars. Run with frama-c, frama-c-gui and the solvers on PATH.

  replay.py prepare WORK             check the catalog, rebuild the annotated files, add the local assumptions
  replay.py all WORK [SECONDS]       run the plan (resumable; repeat until it prints "left 0")
  replay.py function WORK NAME...    run the plan for these functions only
  replay.py tally WORK               per-function results -> WORK/tally.json
  replay.py smoke WORK [SECONDS]     contradiction checks (resumable)
  replay.py gui-wp WORK NAME         GUI, WP alone
  replay.py gui-eva WORK NAME        GUI, Eva in the function's context, then WP on what is left
"""
import json, os, shutil, subprocess, sys
from pathlib import Path
H = Path(__file__).resolve().parent; PROOF = H.parents[1]; ROOT = PROOF.parents[1]
if len(sys.argv) < 3: sys.exit(__doc__)
mode, W = sys.argv[1], Path(sys.argv[2]).resolve(); os.environ['LLDP_WORK'] = str(W); rest = sys.argv[3:]


def prepare():
    sys.path.insert(0, str(PROOF / 'specs/tools')); import import_contracts as M, argparse
    M.check_catalog(argparse.Namespace(catalog=PROOF / 'specs/contracts/catalog.json'))
    W.mkdir(parents=True); M.materialize_catalog(PROOF / 'specs/contracts/catalog.json', W / 'lview')
    (W / 'ws').symlink_to(ROOT.parent); (W / 'runs').mkdir()
    (W / 'lview/model/callback').mkdir(parents=True); (W / 'lview/model/wp').mkdir(); shutil.copy(H / 'model/no_dangling.h', W / 'lview/model/wp')
    m = PROOF / 'models/lldp'
    for a, b in ((m / 'mem_init.h', 'mem_init.h'), (H / 'model/tlv_contracts.h', 'tlv_contracts.h'), (m / 'send_callback.h', 'callback/send_callback.h')): shutil.copy(a, W / 'lview/model' / b)
    for name in ('core/socket.h', 'lldp/lldp_misc.h'):      # contracts assumed for functions outside the reserved files
        sys_path = W / 'lview/CycloneTCP' / name; new = H / 'assumptions' / Path(name).name
        if M.c_tokens(M.read(sys_path)) != M.c_tokens(M.read(new)): sys.exit('assumption header is stale: ' + name)
        sys_path.unlink(); shutil.copy(new, sys_path)
    shutil.copytree(H / 'contexts', W / 'lldp')
    subprocess.run(['why3', 'config', 'detect', '-C', str(W / 'why3.conf')], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.STDOUT)
    print('prepared', W)


def plan():
    src = (H / 'final.py').read_text(); ns = {'__file__': str(H / 'final.py')}; exec(src[:src.index('book = json')], ns); return ns['tasks']


NOLET = 'lldpMgmtFindLocalMgmtAddr', 'lldpMgmtFindRemoteMgmtAddr', 'lldpMibConstrInfoLldpdu'   # some of their goals need it


def gui(fn, eva):
    sys.path.insert(0, str(H)); import lrunf as L
    f = next(t[0] for t in plan() if t[1] == 'wp' and t[2] == fn); model = []; ctx = None
    extra = '' if f.endswith('lldp_tlv.c') else L.TLV
    if f.endswith('procedures.c'): extra += f' -include {W}/lview/model/callback/send_callback.h'
    if eva: ctx = next(t for t in plan() if t[1] == 'eva' and fn in t[3][1].split(',')); extra += ctx[4].get('CPPX', '')
    front = [x + extra if x.startswith('-cpp-extra-args=') else x for x in L.FRONT]; front[0] = 'frama-c-gui'
    # first include: WP 33 turns libc's \\dangling into false. In gui-eva Eva then does not check that clause either (the batch plan does).
    front = [x.replace('-cpp-extra-args=', f'-cpp-extra-args=-include {W}/lview/model/wp/no_dangling.h ', 1) for x in front]
    args = front + [f] + ([str(W / 'lldp' / ctx[3][0]), '-main', ctx[2], '-then', '-rte', '-rte-select', fn, '-rte-initialized', fn, '-warn-invalid-pointer',
        '-then', '-no-rte', '-eva', '-eva-precision', ctx[3][2], '-eva-min-loop-unroll', ctx[3][3], '-eva-no-remove-redundant-alarms', *ctx[4].get('EVAX', '').split(), '-then', '-no-eva'] if eva else ['-then'])
    args += ['-wp', *([] if eva else ['-wp-rte', '-rte-initialized', fn, '-warn-invalid-pointer']), '-wp-fct', fn, '-wp-model', 'Typed' if fn in ('lldpGetNextTlv', 'lldpMibConstrShutdownLldpdu') else 'Typed+Cast', *(['-wp-no-let'] if fn in NOLET else []), '-wp-prover', 'alt-ergo,z3,cvc5', '-wp-timeout', '6', '-wp-cache', 'none', '-wp-why3-config', str(W / 'why3.conf')]
    if '--print' in rest: print(' '.join(map(repr, args)))
    else: sys.exit(subprocess.run(args, cwd=W / 'lview/CycloneTCP').returncode)


if mode == 'prepare': prepare()
elif mode in ('all', 'smoke'): sys.exit(subprocess.run([sys.executable, str(H / ('final.py' if mode == 'all' else 'smoke.py')), rest[0] if rest else '100000']).returncode)
elif mode == 'tally': sys.exit(subprocess.run([sys.executable, str(H / 'tally_all.py'), str(W / 'tally.json')]).returncode)
elif mode == 'function':
    for f, tool, name, o, env in plan():
        if name in rest or (tool == 'eva' and set(rest) & set(o[1].split(','))):
            a = ['wp', f, name] + o if tool == 'wp' else ['eva', f, o[0], name] + o[1:]
            subprocess.run([sys.executable, str(H / 'lrunf.py')] + a, env=dict(os.environ, **{k: v for k, v in env.items() if v}))
elif mode in ('gui-wp', 'gui-eva'): gui(rest[0], mode == 'gui-eva')
else: sys.exit(__doc__)
