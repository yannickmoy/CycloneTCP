"""Final pass on the frozen text. Resumable: a task already finished on this exact text is skipped.
   final.py SECONDS   start tasks until SECONDS have passed, three at a time; prints what is left."""
import hashlib, json, os, re, subprocess, sys, threading, time
from pathlib import Path
S = Path(os.environ['LLDP_WORK']); V = S / 'lview/CycloneTCP'; BOOK = S / 'runs/final.json'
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
SPLIT = '-eva-domains symbolic-locations,equality -eva-split-limit 200'
TLV, MG = defs(F['tlv']), defs(F['mgmt'])
rest = (Path(__file__).resolve().parent / 'management-setters.txt').read_text().split(); find = [f for f in MG if 'FindLocal' in f or 'FindRemoteMgmt' in f]
eva('tlv', 'loops.c', 'lldpLoopsEntry', [f for f in TLV if 'Decode' not in f]); eva('tlv', 'decode.c', 'decode', ['lldpDecodeMgmtAddrTlv'], 0, 0, EVAX='-eva-split-limit 600')
for c in 'next_type_high.c', 'next_low_even.c', 'next_low_odd.c': eva('tlv', c, 'lldpNextEntry', ['lldpGetNextTlv'], 0, 600)
eva('ext_dot1', 'dot1.c', 'lldpDot1Entry', defs(F['ext_dot1'])); eva('ext_dot3', 'dot3.c', 'lldpDot3Entry', defs(F['ext_dot3'])); eva('ext_med', 'med.c', 'lldpMedEntry', defs(F['ext_med']))
for e, n in (('ppvidEntry', 'lldpDot1SetLocalPortProtoVlanId'), ('nameEntry', 'lldpDot1SetLocalVlanName'), ('protoEntry', 'lldpDot1SetLocalProtocolId')): eva('ext_dot1', 'dot1-linked.c', e, [n])
for e, n in (('policyEntry', 'lldpMedSetLocalNetworkPolicy'), ('placeEntry', 'lldpMedSetLocalLocationId')): eva('ext_med', 'med-linked.c', e, [n])
others = [f for f in MG if f not in rest and f not in find]
for e in 'mgmtA', 'mgmtB', 'mgmtC', 'mgmtD': eva('mgmt', 'mgmt.c', e, others, 0, 0)
eva('mgmt', 'mgmt.c', 'searchLocal', find, 0, 0, EVAX=SPLIT); eva('mgmt', 'mgmt.c', 'searchRemote', find, 0, 0, EVAX=SPLIT)
eva('mgmt', 'scalar.c', 'scalarA', rest); eva('mgmt', 'scalar.c', 'scalarB', rest)
PR = defs(F['procedures'])
for e in 'procA', 'procB', 'procC', 'procD': eva('procedures', 'proc.c', e, PR)
DB = defs(F['debug']); VERB = ' -DLLDP_TRACE_LEVEL=6 -DLLDP_VERBOSE_MODEL'
eva('debug', 'trace.c', 'debugA', DB); eva('debug', 'trace.c', 'debugA', DB, CPPX=VERB)
eva('debug', 'trace.c', 'dumpExact', ['lldpDumpTlv'], 0, 1, CPPX=VERB)
for f in rest: wp('mgmt', f, '', 3, 100)
for f in DB: wp('debug', f, '', 6, 150, WPX='-wp-variant-with-terminates')
for f, hs in ((DB[0], ('@assert', '-@assert')), (DB[1], ('org_value,org_rest,org_index', '@assigns'))) if DB[0] == 'lldpDumpDataUnit' else ():
    for h in hs: tasks.append((F['debug'], 'wp', f, ['6', '280'], dict(MODEL=T, PROPS=h, NOSPLIT='1', WPX=KEEP, CPPX=VERB)))
for k, fs in (('tlv', [f for f in TLV if 'Set' not in f]), ('ext_dot1', defs(F['ext_dot1'])), ('ext_dot3', defs(F['ext_dot3'])), ('ext_med', defs(F['ext_med'])), ('mgmt', others + find), ('procedures', PR)):
    for f in fs:
        for h in '@assert', '-@assert': wp(k, f, h, 5, WPX=KEEP if k in ('procedures',) or f in find else '')
wp('tlv', 'lldpDecodeMgmtAddrTlv', '', 12, model=B)
for f in 'lldpSetTlv', 'lldpSetOrgDefTlv':
    for g in ('position,whole,move_fits,src_ready,move_kept', 'move_bytes,move_done,ready_replace,ready_insert', 'head_replace,tail_replace,head_insert,tail_insert,init_insert', 'room,size_new,prefix,suffix,org_at_before,org_at_after,payload_written',
              'value_start,value_moved,value_mid,value_ready,value_apart,org_readable', 'valid_src,valid_dest', 'header_scalars,header_prefix', 'header_suffix,header_value', 'header_written'): wp('tlv', f, g, 20)
    wp('tlv', f, '@assert', 4); wp('tlv', f, '-@assert', 6)
    wp('tlv', f, 'payload_bytes,payload_each,payload_k,org_dest,valid_dest,valid_src,org_readable,org_at_before,org_at_after', 20, model=B)
wp('tlv', 'lldpSetOrgDefTlv', '@assigns', 30, model=B)
I = 'lldpMibConstrInfoLldpdu'
wp('procedures', I, 'cursor,apart,fields_apart,desc_kept,sent_kept,walk_kept,walk_next,same_agent,current,stopped', 20, WPX=KEEP); wp('procedures', I, '@assigns', 12, WPX=KEEP); wp('procedures', I, '@requires', 12, WPX=KEEP)
wp('procedures', 'lldpMibConstrShutdownLldpdu', 'found_bytes,found_apart,ttl_bytes', 15)
for f in find: wp('mgmt', f, 'value_place,value_index,value_source,value_valid,value_bytes,decoded,addr_field,addr_len,addr_index,addr_source,addr_valid,addr_bytes,index_range', 12, WPX=KEEP); wp('mgmt', f, '@requires', 12, WPX=KEEP)
wp('ext_dot1', 'lldpDot1SetLocalVlanName', 'exit_table,exit_port,exit_length,exit_bytes', 15)
tasks.append((F['ext_dot1'], 'wp', 'lldpDot1SetLocalVlanName', ['15', '280'], dict(MODEL=T, PROPS='unit_kept')))   # split into cases
for k, f in (('ext_dot1', 'lldpDot1SetLocalVlanName'), ('ext_dot1', 'lldpDot1SetLocalProtocolId'), ('ext_med', 'lldpMedSetLocalLocationId')): wp(k, f, 'copy_done,copy_at,copy_k,payload_ready', 15, model=B)
for f in 'lldpSetTlv', 'lldpSetOrgDefTlv': tasks.append((F['tlv'], 'wp', f, ['20', '400'], dict(MODEL=T, PROPS='pointer_value')))
tasks.append((F['ext_med'], 'wp', 'lldpMedSetLocalLocationId', ['30', '400'], dict(MODEL=T, PROPS='unit_kept')))
tasks.append((F['debug'], 'wp', 'lldpGetParamName', ['6', '150'], dict(MODEL=T, CPPX=VERB, WPX='-wp-variant-with-terminates')))
for f in find:
    for g in 'given_start,given,addr_short,addr_given', 'addr_first,addr_rest,parts_place', 'addr_ready,addr_sum,addr_call', 'valid_s1,valid_s2': wp('mgmt', f, g, 15, WPX=KEEP, NOSPLIT='1')
for g in 'port_start,port_ok,value_valid,value_read', 'value_each,value_bytes', 'value_place,value_index,value_source', '@requires': wp('procedures', I, g, 15, WPX=KEEP, NOSPLIT='1', limit=400)
eva('tlv', 'next_place.c', 'nextPlace', ['lldpGetNextTlv'], 0, 1)   # each cursor position on its own
# lldpGetNextTlv: Typed+Cast places the bit-fields on the wrong bytes and contradicts Eva's facts; in Typed the header pointer is unknown
tasks = [x for x in tasks if not (x[1] == 'wp' and x[2] == 'lldpGetNextTlv')]
for g in '@assigns', '@ensures', '@assert', '-@assigns,-@ensures,-@assert': wp('tlv', 'lldpGetNextTlv', g, 15, limit=400, model='Typed')
# These call memcmp: their WP runs need wp/no_dangling.h (added by the runner; the tag makes older results stale)
MEMCMP = 'lldpDot1SetLocalProtocolId', 'lldpMgmtFindLocalMgmtAddr', 'lldpMgmtFindRemoteMgmtAddr', 'lldpRxProcessFrame'
SLOW = 'lldpSetOrgDefTlv', 'lldpMibConstrInfoLldpdu'
new = []
for f, tool, fn, o, env in tasks:
    if tool == 'wp' and fn in MEMCMP: env = dict(env, NO_DANGLING='first')
    if tool == 'wp' and fn in SLOW and env.get('PROPS') in ('@assert', '-@assert'): o = [o[0], '1200']
    if tool == 'wp' and fn == 'lldpMibConstrShutdownLldpdu': env = {k: v for k, v in dict(env, MODEL='Typed').items() if k != 'CPPX'}   # one cell per uint16_t contradicts the two readable bytes of ttl
    new.append((f, tool, fn, o, env))
tasks = new
book = json.loads(BOOK.read_text()) if BOOK.exists() else {}
def key(t): return hashlib.sha256((text(t[0]) + json.dumps(t) + (hashlib.sha256((S / 'lldp' / t[3][0]).read_bytes()).hexdigest() if t[1] == 'eva' else '')).encode()).hexdigest()
todo = [t for t in tasks if key(t) not in book]; todo.sort(key=lambda t: 0 if t[4].get('PROPS') in ('pointer_value', 'unit_kept') or t[2] == 'lldpGetNextTlv' else 1); lock = threading.Lock(); end = time.time() + float(sys.argv[1]); print(len(tasks), 'tasks,', len(todo), 'to do', flush=True)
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
