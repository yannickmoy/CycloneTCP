"""Replay IPv4 setters, actual no-RTOS locks, caller checks and dependencies.

The gateway's merged arbitrary-address context leaves one From clause Unknown.
A separate 256-octet context validates it with all other address bits arbitrary.
Original and supplemental statuses are retained separately.
"""
import argparse
import collections
import csv
import json
from pathlib import Path
import shlex
import sys

ROOT = Path.cwd()
BASE = ROOT / 'proof/frama-c/codebase'
sys.path.insert(0, str(BASE))
import verify_response_body as v


def rows(path):
    with path.open() as stream:
        return list(csv.DictReader(stream, delimiter='\t'))


def gateway_dependencies(eva_argv, out, extra):
    out.mkdir()
    entry = out / 'entry.c'
    text = '''#include "ipv4/ipv4.c"
#include <__fc_builtin.h>
void proofEvaGeneratedEntry(void) {
 NetInterface interface; NetContext net; interface.netContext=&net;
 uint32_t suffix=Frama_C_interval(0,16777215);
 uint32_t prefix=suffix << 8;
 ipv4SetDefaultGatewayEx(NULL,0,prefix);
 ipv4SetDefaultGatewayEx(&interface+1,UINT32_MAX,prefix);
'''
    for octet in range(256):
        text += f' ipv4SetDefaultGatewayEx(&interface,0,prefix|{octet});\n'
    entry.write_text(text + '}\n')
    a = list(eva_argv)
    source = next(x for x in a if x.endswith('/entry.c'))
    a[a.index(source)] = str(entry)
    a[a.index('-report-csv') + 1] = str(out / 'properties.csv')
    a[a.index('-save') + 1] = str(out / 'eva.sav')
    before = v.inputs(extra | {entry})
    v.write_json(out / 'inputs-before.json', before)
    v.command_run(a, out)
    properties = rows(out / 'properties.csv')
    dependencies = [x for x in properties if x['function'] == 'ipv4SetDefaultGatewayEx' and x['property kind'] == 'from clause']
    callers = [x for x in properties if x['function'] == 'proofEvaGeneratedEntry' and x['property kind'] == 'precondition of ipv4SetDefaultGatewayEx']
    selected = [x for x in properties if x['function'] in ['ipv4SetDefaultGatewayEx', 'netLock', 'netUnlock', 'osAcquireMutex', 'osReleaseMutex', 'proofEvaGeneratedEntry']]
    # The arbitrary-value equality can remain Unknown in Eva; the independent
    # and original same-process WP runs prove it. No failed guard is accepted.
    unresolved = [x for x in selected if x['status'] != 'Valid']
    assert len(dependencies) == 5 and all(x['status'] == 'Valid' for x in dependencies)
    assert len(callers) == 774 and all(x['status'] == 'Valid' for x in callers)
    assert all(x['function'] == 'ipv4SetDefaultGatewayEx' and x['property kind'] == 'postcondition' and x['status'] == 'Unknown' for x in unresolved)
    after = v.inputs(extra | {entry})
    v.write_json(out / 'inputs-after.json', after)
    v.write_json(out / 'status.json', {'inputs_unchanged': before == after})
    assert before == after
    result = {'dependencies': dependencies, 'caller_requirements': callers, 'properties': selected, 'remaining_eva_postconditions': unresolved, 'coverage': 'All 256 low address octets, arbitrary other 24 bits, current address slot 0; NULL and one-past invalid-index calls.'}
    v.write_json(out / 'result.json', result)
    return result


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--run', type=Path, required=True)
    p.add_argument('--out', type=Path, required=True)
    args = p.parse_args()
    run, work = args.run.resolve(), args.out.resolve()
    work.mkdir()
    fingerprint = json.loads((run / 'run-inputs.json').read_text())['fingerprint']
    for item in json.loads((BASE / 'ipv4-setters-targets.json').read_text()):
        file, fn = item['file'], item['name']
        names = [fn, 'netLock', 'netUnlock', 'osAcquireMutex', 'osReleaseMutex', 'proofEvaGeneratedEntry']
        out = work / fn
        out.mkdir()
        profile = run / file.replace('/', '__')
        target = profile / fn
        source = target / 'eva' / fn / 'command.txt'
        wp = target / 'command.txt'
        entry = source.parent / 'entry.c'
        assert all(v.digest(ROOT / x) == fingerprint['sha256'][x] for x in [file, file[:-2] + '.h', 'core/net.c', 'core/net.h'])
        extra = {run / 'run-inputs.json', source, wp, entry, profile / 'config/net_config.h', run / 'why3.conf'} | set((target / 'interfaces').glob('*.c'))
        before = v.inputs(extra)
        v.write_json(out / 'inputs-before.json', before)
        a = shlex.split(source.read_text())
        for flag in ['-rte-select', '-rte-initialized']:
            a[a.index(flag) + 1] = ','.join(names[:-1])
        a[a.index('-report-csv') + 1] = str(out / 'eva-properties.csv')
        a[a.index('-save') + 1] = str(out / 'eva.sav')
        i = a.index('-eva')
        a[i:i] = ['-deps', '-show-indirect-deps', '-from-verify-assigns', '-eva-split-return-function', fn + ':full', '-eva-partition-history', '2', '-eva-interprocedural-history']
        c = shlex.split(wp.read_text())
        c = ['-no-eva'] + c[c.index('-wp'):]
        c.remove('-wp-rte')
        for flag, value in [('-wp-fct', ','.join(names)), ('-wp-prover', 'tip,alt-ergo,z3,cvc5'), ('-wp-script', 'init'), ('-wp-strategy', 'Memory'), ('-wp-report-json', str(out / 'report.json')), ('-wp-session', str(out / 'session'))]:
            c[c.index(flag) + 1] = value
        c += ['-then', '-report', '-report-csv', str(out / 'properties.csv')]
        v.command_run(a + ['-then'] + c, out)
        goals = json.loads((out / 'report.json').read_text())
        checks = [x for x in rows(out / 'properties.csv') if x['function'] in names]
        unresolved = [x for x in checks if x['status'] != 'Valid']
        assert goals and all(x['passed'] for x in goals)
        assert len({(x['goal'], x.get('behavior')) for x in goals}) == len(goals)
        supplement = None
        if fn == 'ipv4SetDefaultGatewayEx':
            assert len(unresolved) == 1 and unresolved[0]['function'] == fn and unresolved[0]['property kind'] == 'from clause' and unresolved[0]['status'] == 'Unknown'
            supplement = gateway_dependencies(a, out / 'octet-dependencies', extra)
        else:
            assert checks and not unresolved
        assert '[wp:union]' not in (out / 'command.log').read_text()
        after = v.inputs(extra)
        v.write_json(out / 'inputs-after.json', after)
        v.write_json(out / 'status.json', {'inputs_unchanged': before == after})
        v.write_json(out / 'result.json', {'goals': goals, 'checks': checks, 'original_unresolved_dependencies': unresolved, 'supplemental_dependencies': supplement})
        print(fn, len(goals), 'passed;', dict(collections.Counter(x['status'] for x in checks)), flush=True)
        assert before == after


if __name__ == '__main__':
    main()
