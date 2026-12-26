"""Replay MIB OID encoders callers, retaining incomplete results for each target."""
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
p.add_argument('--actual-helper', action='store_true', help='Include actual helper RTE/functional closure with kernel loop unfolding6')
args = p.parse_args()
run, work = args.run.resolve(), args.out.resolve()
work.mkdir()
failures = []
for item in json.load((base/'mib-oid-encode-targets.json').open()):
    file, fn = item['file'], item['name']
    out = work/fn
    out.mkdir()
    profile = run/file.replace('/', '__')
    target = profile/fn
    src = target/'eva'/fn/'command.txt'
    wp = target/'command.txt'
    entry = target/'eva'/fn/'entry.c'
    fingerprint = json.load((run/'run-inputs.json').open())['fingerprint']
    assert all(v.digest(root/x) == fingerprint['sha256'][x] for x in [file, file[:-2]+'.h'])
    extra = {pathlib.Path(__file__).resolve(), run/'run-inputs.json', src, wp, entry,
             profile/'config/net_config.h', run/'why3.conf'} | set((target/'interfaces').glob('*.c'))
    before = v.inputs(extra)
    v.write_json(out/'inputs-before.json', before)
    a = shlex.split(src.read_text())
    a[a.index('-report-csv')+1] = str(out/'eva-properties.csv')
    a[a.index('-save')+1] = str(out/'eva.sav')
    i = a.index('-eva')
    a[i:i] = ['-deps', '-show-indirect-deps', '-from-verify-assigns']
    c = shlex.split(wp.read_text())
    c = ['-no-eva']+c[c.index('-wp'):]
    c.remove('-wp-rte')
    c[c.index('-wp-fct')+1] = fn+',proofEvaGeneratedEntry'
    c[c.index('-wp-prover')+1] = 'alt-ergo,z3,cvc5'
    c[c.index('-wp-script')+1] = 'init'
    i = c.index('-wp-strategy')
    del c[i:i+2]
    c[c.index('-wp-timeout')+1] = '2'
    c[c.index('-wp-report-json')+1] = str(out/'report.json')
    c[c.index('-wp-session')+1] = str(out/'session')
    if args.actual_helper:
        a[1:1] = ['-ulevel', '6']
        for flag in ['-rte-select', '-rte-initialized']:
            a[a.index(flag)+1] = fn+',oidEncodeSubIdentifier'
        c[c.index('-wp-fct')+1] = fn+',oidEncodeSubIdentifier,proofEvaGeneratedEntry'
        c[c.index('-wp-prover')+1] = 'tip,alt-ergo,z3,cvc5'
        c += ['-wp-strategy', 'OidArithmeticSMT', '-wp-no-simplify-land-mask']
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
              if x['function'] in [fn, 'proofEvaGeneratedEntry'] + (['oidEncodeSubIdentifier'] if args.actual_helper else [])]
    v.write_json(out/'result.json', {'goals': goals, 'checks': checks, 'actual_helper_closure': args.actual_helper, 'kernel_unfolding': 6 if args.actual_helper else 0})
    counts = dict(collections.Counter(x['status'] for x in checks))
    print(fn, len(goals), sum(x['passed'] for x in goals), counts, flush=True)
    if not goals or not all(x['passed'] for x in goals) or not checks or not all(x['status'] == 'Valid' for x in checks):
        failures.append(fn)
v.write_json(work/'summary.json', {'unresolved': failures})
if failures:
    raise SystemExit(1)
