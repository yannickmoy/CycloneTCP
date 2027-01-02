"""Contradiction (smoke) checks on the frozen text: can anything false be proved at a contract, a loop or an instruction? Resumable: a task already finished on this exact text is skipped.
   smoke.py SECONDS   start tasks until SECONDS have passed, three at a time; prints what is left."""
import hashlib, json, os, re, subprocess, sys, threading, time
from pathlib import Path
S = Path(os.environ['LLDP_WORK']); V = S / 'lview/CycloneTCP'; BOOK = S / 'runs/smoke.json'
T, B, KEEP = 'Typed+Cast', 'Bytes', '-wp-no-let'
def text(f):
    fs = [V / f] + sorted((S / 'lview/model').glob('*.h')) + sorted((V / 'lldp').glob('*.h'))
    return hashlib.sha256(b''.join(x.read_bytes() for x in fs)).hexdigest()
def defs(f):
    want = set(re.findall(r'\blldp\w+', (Path(__file__).resolve().parent / 'functions.txt').read_text()))
    return [m for m in re.findall(r'^\w[\w ]*?\*?(lldp\w+)\([^;{]*\)\s*\{', (V / f).read_text(), re.M) if m in want]
F = {k: f'lldp/lldp_{k}.c' for k in ('tlv', 'ext_dot1', 'ext_dot3', 'ext_med', 'mgmt', 'procedures', 'debug')}
tasks = []   # (file, tool, name, options, environment)
def wp(k, fn, props, t=6, limit=280, model=T, **env): tasks.append((F[k], 'wp', fn, [str(t), str(limit)], dict(env, MODEL=model, PROPS=props, NOSPLIT='1', **({'CPPX': ' -DLLDP_BYTE_LAYOUT'} if model == B else {}))))
def eva(k, ctx, entry, names, prec=1, unroll=3, **env): tasks.append((F[k], 'eva', entry, [ctx, ','.join(names), str(prec), str(unroll), '280'], env))
NOT = '-@ensures,-@assigns,-@requires,-@assert,-@invariant,-@variant,-@terminates,-@exits'
# These view bytes through a packed header struct, where a layout mistake of the model could hide: longer time limit.
CAST = '''lldpSetTlv lldpGetNextTlv lldpDecodeMgmtAddrTlv lldpSetOrgDefTlv lldpDeleteOrgDefTlv lldpDot1SetLocalPortVlanId
    lldpDot1SetLocalPortProtoVlanId lldpDot1SetLocalVlanName lldpDot1SetLocalProtocolId lldpDot3SetLocalMacPhyConfigStatus
    lldpDot3SetLocalPowerViaMdi lldpDot3SetLocalLinkAggregation lldpDot3SetLocalMaxFrameSize lldpDot3SetLocalPowerViaMdiMeas
    lldpMedSetLocalCap lldpMedSetLocalNetworkPolicy lldpMedSetLocalLocationId lldpMedSetLocalExtPowerViaMdi lldpDumpTlv
    lldpMgmtFindLocalMgmtAddr lldpMgmtFindRemoteMgmtAddr lldpMgmtGetLocalMgmtAddr lldpMgmtGetRemoteMgmtAddr'''.split()
MEMCMP = 'lldpDot1SetLocalProtocolId', 'lldpMgmtFindLocalMgmtAddr', 'lldpMgmtFindRemoteMgmtAddr', 'lldpRxProcessFrame'   # see final.py
SLOW = 'lldpSetOrgDefTlv', 'lldpDot1SetLocalVlanName', 'lldpDot3SetLocalPowerViaMdi', 'lldpDumpTlv', 'lldpMibConstrInfoLldpdu'
VERB = ' -DLLDP_TRACE_LEVEL=6 -DLLDP_VERBOSE_MODEL'
for k in F:
    for f in defs(F[k]):
        env = dict(WPX='-wp-smoke-tests -wp-smoke-timeout ' + ('6' if f in CAST else '2'))
        if k == 'debug': env['CPPX'] = VERB
        tasks.append((F[k], 'wp', f, ['2', '285' if f not in SLOW else '1200'], dict(env, PROPS=NOT, NOSPLIT='1', MODEL='Typed' if f in ('lldpGetNextTlv', 'lldpMibConstrShutdownLldpdu') else T, **({'NO_DANGLING': 'first'} if f in MEMCMP else {}))))
book = json.loads(BOOK.read_text()) if BOOK.exists() else {}
def key(t): return hashlib.sha256((text(t[0]) + json.dumps(t) + (hashlib.sha256((S / 'lldp' / t[3][0]).read_bytes()).hexdigest() if t[1] == 'eva' else '')).encode()).hexdigest()
todo = [t for t in tasks if key(t) not in book]; lock = threading.Lock(); end = time.time() + float(sys.argv[1]); print(len(tasks), 'tasks,', len(todo), 'to do', flush=True)
def worker():
    while True:
        with lock:
            if not todo or time.time() > end: return
            t = todo.pop(0)
        f, tool, name, o, env = t; k = key(t)
        a = ['wp', f, name] + o if tool == 'wp' else ['eva', f, o[0], name] + o[1:]
        env = {x: y for x, y in env.items() if y}
        r = subprocess.run([sys.executable, str(Path(__file__).resolve().parent / 'lrunf.py')] + a, env=dict(os.environ, **env), capture_output=True, text=True)
        line = next((l for l in r.stdout.split('\n') if l.startswith('==')), r.stderr[-200:]); n = re.search(r'(\d+) / (\d+)', r.stdout)
        with lock:
            book[k] = [name, env.get('PROPS', ''), line.replace(str(S) + '/', ''), n[0] if n else '']; BOOK.write_text(json.dumps(book))
            print(name, env.get('PROPS', '')[:30], line.split('exit')[-1].replace(str(S) + '/', '')[:60], n[0] if n else '', 'DEFAULT SPEC' if 'DEFAULT' in r.stdout else '', flush=True)
ts = [threading.Thread(target=worker) for _ in range(3)]; [t.start() for t in ts]; [t.join() for t in ts]; print('left', len(todo))
