"""Replay Network name setters functions callers, retaining incomplete results for each target."""
import argparse
import collections
import csv
import json
import pathlib
import shlex
import sys
import subprocess

root = pathlib.Path.cwd()
base = root/'proof/frama-c/codebase'
sys.path.insert(0, str(base))
import verify_response_body as v

p = argparse.ArgumentParser(description=__doc__)
p.add_argument('--run', type=pathlib.Path, required=True)
p.add_argument('--out', type=pathlib.Path, required=True)
args = p.parse_args()
run, work = args.run.resolve(), args.out.resolve()
work.mkdir()
failures = []
for item in json.load((base/'net-name-setters-targets.json').open()):
    file, fn = item['file'], item['name']
    out = work/fn
    out.mkdir()
    profile = run/file.replace('/', '__')
    target = profile/fn
    src = target/'eva'/fn/'command.txt'
    wp = target/'command.txt'
    generated_entry = target/'eva'/fn/'entry.c'
    entry = base/'contexts'/('net_name_setters_'+fn+'.c')
    fingerprint = json.load((run/'run-inputs.json').open())['fingerprint']
    assert all(v.digest(root/x) == fingerprint['sha256'][x] for x in [file, file[:-2]+'.h'])
    extra = {pathlib.Path(__file__).resolve(), run/'run-inputs.json', src, wp, entry, generated_entry,
             profile/'config/net_config.h', run/'why3.conf'} | set((target/'interfaces').glob('*.c'))
    before = v.inputs(extra)
    v.write_json(out/'inputs-before.json', before)
    a = shlex.split(src.read_text())
    a[a.index(str(generated_entry))] = str(entry)
    precision = a.index('-eva-precision') + 2
    a[precision:precision] = ['-eva-ilevel', '256']
    a[a.index('-report-csv')+1] = str(out/'eva-properties.csv')
    a[a.index('-save')+1] = str(out/'eva.sav')
    a[a.index('-rte-select')+1] = fn+',netLock,netUnlock,osAcquireMutex,osReleaseMutex'
    a[a.index('-rte-initialized')+1] = fn+',netLock,netUnlock,osAcquireMutex,osReleaseMutex'
    i = a.index('-eva')
    a[i:i] = ['-deps', '-show-indirect-deps', '-from-verify-assigns']
    c = shlex.split(wp.read_text())
    c = ['-no-eva']+c[c.index('-wp'):]
    c.remove('-wp-rte')
    c[c.index('-wp-fct')+1] = fn+',netLock,netUnlock,osAcquireMutex,osReleaseMutex,proofEvaGeneratedEntry'
    c[c.index('-wp-prover')+1] = 'alt-ergo,z3,cvc5'
    c[c.index('-wp-script')+1] = 'init'
    strategy = c.index('-wp-strategy')
    del c[strategy:strategy+2]
    c[c.index('-wp-timeout')+1] = '2'
    c[c.index('-wp-report-json')+1] = str(out/'report.json')
    c[c.index('-wp-session')+1] = str(out/'session')
    c += ['-then', '-report', '-report-csv', str(out/'properties.csv')]
    status = {}
    try:
        v.command_run(a+['-then']+c, out)
    except (RuntimeError, subprocess.TimeoutExpired) as exc:
        status['error'] = str(exc)
    after = v.inputs(extra)
    status['inputs_unchanged'] = before == after
    v.write_json(out/'inputs-after.json', after)
    v.write_json(out/'status.json', status)
    assert before == after
    if status.get('error'):
        failures.append(fn)
        print(fn, status, flush=True)
        continue
    goals = json.load((out/'report.json').open())
    checks = [x for x in csv.DictReader((out/'properties.csv').open(), delimiter='\t')
              if x['function'] in [fn, 'netLock', 'netUnlock', 'osAcquireMutex', 'osReleaseMutex', 'proofEvaGeneratedEntry']]
    v.write_json(out/'result.json', {'goals': goals, 'checks': checks})
    counts = dict(collections.Counter(x['status'] for x in checks))
    print(fn, len(goals), sum(x['passed'] for x in goals), counts, flush=True)
    if not goals or not all(x['passed'] for x in goals) or not checks or not all(x['status'] == 'Valid' for x in checks):
        failures.append(fn)
v.write_json(work/'summary.json', {'unresolved': failures})
if failures:
    raise SystemExit(1)
