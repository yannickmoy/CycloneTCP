#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-or-later
"""Explicit library models and separated full-contract/context proof results."""
import argparse
import collections
import csv
import hashlib
import importlib.util
import json
import os
import signal
import time
from pathlib import Path
import re
import shlex
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
STRING_MODEL = HERE / 'models/string-no-non-escaping/string.h'
STANDARD_STRING_SHA256 = '172a0edb54fac8b88599ca0966c97dba88f88a5822841923f1c8bd9140efa0d0'
INPUTS = ['proof/frama-c/proof_policy.py', str(STRING_MODEL.relative_to(ROOT))]

# These entries construct concrete storage shapes instead of asking Eva to
# synthesize nested pointer graphs. They remain context-scoped, never full
# contract certificates. Additional bodies are linked only into Eva's project.
EVA_CONTEXTS = {
    ('ipv6/ipv6_frag.c', 'ipv6FindHole'): {
        'path': 'proof/frama-c/codebase/contexts/ipv6_find_hole.c',
        'units': ['core/net_mem.c'],
        'coverage': ('Initialized local IPv6 fragment; distinct slices of one '
                     'payload array, each NET_MEM_POOL_BUFFER_SIZE bytes; '
                     'arbitrary initialized payload values, chunk count and '
                     'lengths; all uint16_t offsets and unfragmentable-part '
                     'lengths satisfying the overflow precondition. Other '
                     'storage/aliasing shapes and larger chunks are not covered.'),
    },
    ('ipv4/ipv4_frag.c', 'ipv4FindHole'): {
        'path': 'proof/frama-c/codebase/contexts/ipv4_find_hole.c',
        'units': ['core/net_mem.c'],
        'coverage': ('Initialized local fragment; distinct slices of one payload '
                     'array, each NET_MEM_POOL_BUFFER_SIZE bytes; arbitrary '
                     'initialized payload values, chunk count and lengths; '
                     'all uint16_t offsets and header lengths satisfying the '
                     'overflow precondition. Other storage/aliasing shapes '
                     'and larger chunks are not covered.'),
    },
}

EVA_CONTEXTS.update({
    ('coap/coap_message.c', 'coapGetType'): {'path': 'proof/frama-c/codebase/contexts/coap_get_type.c', 'units': [], 'coverage': 'Initialized local packet buffer with arbitrary bytes and length 0..COAP_MAX_MSG_SIZE; separate local outputs. Client wrappers additionally exercise null arguments. Larger parser buffers and other storage/aliasing layouts are not covered.'},
    ('coap/coap_message.c', 'coapGetPayload'): {'path': 'proof/frama-c/codebase/contexts/coap_get_payload.c', 'units': [], 'coverage': 'Initialized local packet buffer with arbitrary bytes and length 0..COAP_MAX_MSG_SIZE; separate local outputs. Client wrappers additionally exercise null arguments. Larger parser buffers and other storage/aliasing layouts are not covered.'},
    ('coap/coap_client_request.c', 'coapClientGetType'): {'path': 'proof/frama-c/codebase/contexts/coap_client_get_type.c', 'units': [], 'coverage': 'Initialized local packet buffer with arbitrary bytes and length 0..COAP_MAX_MSG_SIZE; separate local outputs. Client wrappers additionally exercise null arguments. Larger parser buffers and other storage/aliasing layouts are not covered.'},
    ('coap/coap_client_request.c', 'coapClientGetPayload'): {'path': 'proof/frama-c/codebase/contexts/coap_client_get_payload.c', 'units': [], 'coverage': 'Initialized local packet buffer with arbitrary bytes and length 0..COAP_MAX_MSG_SIZE; separate local outputs. Client wrappers additionally exercise null arguments. Larger parser buffers and other storage/aliasing layouts are not covered.'},
    ('coap/coap_message.c', 'coapParseMessageHeader'): {'path': 'proof/frama-c/codebase/contexts/coap_parse_message_header.c', 'units': [], 'coverage': 'Initialized local packet buffer with arbitrary bytes and length 0..COAP_MAX_MSG_SIZE; separate local outputs. Client wrappers additionally exercise null arguments. Larger parser buffers and other storage/aliasing layouts are not covered.'},
    ('coap/coap_option.c', 'coapParseOption'): {'path': 'proof/frama-c/codebase/contexts/coap_parse_option.c', 'units': [], 'coverage': 'Initialized local packet buffer with arbitrary bytes and length 0..COAP_MAX_MSG_SIZE; separate local outputs. Client wrappers additionally exercise null arguments. Larger parser buffers and other storage/aliasing layouts are not covered.'},
    ('coap/coap_option.c', 'coapParseOptions'): {'path': 'proof/frama-c/codebase/contexts/coap_parse_options.c', 'units': [], 'coverage': 'Initialized local packet buffer with arbitrary bytes and length 0..COAP_MAX_MSG_SIZE; separate local outputs. Client wrappers additionally exercise null arguments. Larger parser buffers and other storage/aliasing layouts are not covered.'},
})
EVA_CONTEXTS.update({('core/ip.c', 'ipCalcChecksum'): {'path': 'proof/frama-c/codebase/contexts/ip_checksum.c', 'units': [], 'coverage': 'Initialized local uint32_t storage with arbitrary byte values, offsets 0..3 and ranges within 1536 bytes. Chunk contexts use up to the configured fragment chunk count, distinct storage and arbitrary size_t request offsets/lengths. Optional header: at most 40 initialized bytes. Other layouts and larger buffers are not covered.'}, ('core/ip.c', 'ipCalcUpperLayerChecksum'): {'path': 'proof/frama-c/codebase/contexts/ip_upper_checksum.c', 'units': [], 'coverage': 'Initialized local uint32_t storage with arbitrary byte values, offsets 0..3 and ranges within 1536 bytes. Chunk contexts use up to the configured fragment chunk count, distinct storage and arbitrary size_t request offsets/lengths. Optional header: at most 40 initialized bytes. Other layouts and larger buffers are not covered.'}, ('core/ip.c', 'ipCalcChecksumEx'): {'path': 'proof/frama-c/codebase/contexts/ip_checksum_ex.c', 'units': [], 'coverage': 'Initialized local uint32_t storage with arbitrary byte values, offsets 0..3 and ranges within 1536 bytes. Chunk contexts use up to the configured fragment chunk count, distinct storage and arbitrary size_t request offsets/lengths. Optional header: at most 40 initialized bytes. Other layouts and larger buffers are not covered.'}, ('core/ip.c', 'ipCalcUpperLayerChecksumEx'): {'path': 'proof/frama-c/codebase/contexts/ip_upper_checksum_ex.c', 'units': [], 'coverage': 'Initialized local uint32_t storage with arbitrary byte values, offsets 0..3 and ranges within 1536 bytes. Chunk contexts use up to the configured fragment chunk count, distinct storage and arbitrary size_t request offsets/lengths. Optional header: at most 40 initialized bytes. Other layouts and larger buffers are not covered.'}})
EVA_CONTEXTS.update({('ipv4/ipv4_frag.c', 'ipv4InsertHole'): {'path': 'proof/frama-c/codebase/contexts/ipv4_insert_hole.c', 'units': ['core/net_mem.c'], 'coverage': 'Initialized local fragment and configured bounded payload chunks with arbitrary bytes and lengths; all scalar offsets and header lengths satisfying the overflow precondition. Previous hole is null or a separate initialized local object. Previous-hole aliases into payload and other storage layouts are not covered.'}, ('ipv6/ipv6_frag.c', 'ipv6InsertHole'): {'path': 'proof/frama-c/codebase/contexts/ipv6_insert_hole.c', 'units': ['core/net_mem.c'], 'coverage': 'Initialized local fragment and configured bounded payload chunks with arbitrary bytes and lengths; all scalar offsets and header lengths satisfying the overflow precondition. Previous hole is null or a separate initialized local object. Previous-hole aliases into payload and other storage layouts are not covered.'}})
INPUTS += [context['path'] for context in EVA_CONTEXTS.values()]
INPUTS += ['proof/frama-c/codebase/contexts/ip_checksum_chunks.h']

# Real callee bodies needed by Eva for return/output correlations. These are
# deliberately absent from the fresh, modular WP command.
EVA_EXTRA_UNITS = {
    ('coap/coap_message.c', 'coapGetPayload'): ['coap/coap_option.c'],
    ('coap/coap_client_request.c', 'coapClientGetPayload'):
        ['coap/coap_message.c', 'coap/coap_option.c'],
    ('coap/coap_client_request.c', 'coapClientGetType'): ['coap/coap_message.c'],
}


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check_local_string_model(standard, local=STRING_MODEL):
    if digest(standard) != STANDARD_STRING_SHA256:
        raise ValueError('Installed string.h differs from the pinned Frama-C 33 model')
    text, n = re.subn(r'/\*@ predicate non_escaping\{L\}[\s\S]*?\*/\n', '', standard.read_text())
    if n != 1:
        raise ValueError('Expected exactly one non_escaping predicate')
    text, n = re.subn(r'^  (?:@ )?requires danglingness[^;]*;\n', '', text, flags=re.M)
    if n != 4 or 'non_escaping' in text or local.read_bytes() != text.encode():
        raise ValueError('Local string.h must remove only non_escaping and its four requires clauses')
    return {'kind': 'local-no-non-escaping', 'path': str(local.relative_to(ROOT)),
            'sha256': digest(local), 'standard_sha256': digest(standard),
            'assumption': 'String library model with non_escaping predicate and all four uses removed'}


def add_arguments(parser):
    parser.add_argument('--string-model', choices=['standard', 'local-no-non-escaping'],
                        default='local-no-non-escaping')
    parser.add_argument('--eva-before-wp', action=argparse.BooleanOptionalAction, default=True)
    parser.add_argument('--prover-jobs', type=int, default=1)
    parser.add_argument('--eva-timeout', type=int, default=10,
                        help='wall-clock seconds per Eva entry context')
    parser.add_argument('--context-wp-timeout', type=int, default=15,
                        help='wall-clock seconds for an additional context-scoped WP attempt')


def model(args, env):
    if args.string_model == 'standard':
        return {'kind': 'standard'}
    share = subprocess.check_output(['frama-c', '-print-share-path'], env=env, text=True).strip()
    return check_local_string_model(Path(share) / 'libc/string.h')


def cpp_arguments(cpp, args):
    if args.string_model == 'local-no-non-escaping':
        return shlex.join(['-include', str(STRING_MODEL)]) + ' ' + cpp
    return cpp


def wrapper(source, name, destination):
    """Include the real TU, then append a same-signature diagnostic entry wrapper."""
    spec = importlib.util.spec_from_file_location('policy_inventory', HERE / 'core/inventory.py')
    inv = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(inv)
    text = source.read_bytes().decode('utf-8', errors='replace')
    matches = [f for f in inv.definitions(text) if f['name'] == name]
    if len(matches) != 1:
        raise ValueError('Entry wrapper requires one unambiguous source definition')
    fn = matches[0]
    signature = fn['signature']
    head, tail = re.split(r'\b' + re.escape(name) + r'\s*\(', signature, maxsplit=1)
    parameters = tail.rsplit(')', 1)[0].strip()
    if '...' in parameters:
        raise ValueError('Variadic entry requires a reviewed harness')
    # Split parameters only at top level; retain callback and array declarators.
    parts, depth, start = [], 0, 0
    for i, char in enumerate(parameters):
        depth += (char in '([') - (char in ')]')
        if char == ',' and depth == 0:
            parts.append(parameters[start:i]); start = i + 1
    parts.append(parameters[start:])
    names = []
    for part in parts:
        if part.strip() in ('', 'void'):
            continue
        match = re.search(r'\(\s*\*\s*(\w+)\s*\)', part)
        if not match:
            match = re.search(r'(\w+)\s*(?:\[[^]]*\]\s*)*$', part)
        if not match:
            raise ValueError('Unsupported entry parameter: ' + part)
        names.append(match[1])
    entry = 'proofEvaGeneratedEntry'
    if entry in text:
        raise ValueError('Generated entry name already exists')
    before = text[:fn['start']].rstrip()
    contract = ''
    if before.endswith('*/'):
        pos = before.rfind('/*')
        if before[pos:].startswith('/*@'):
            contract = before[pos:] + '\n'
    declaration = re.sub(r'\b' + re.escape(name) + r'(?=\s*\()', entry, signature, count=1)
    call = name + '(' + ', '.join(names) + ')'
    statement = call + ';' if re.sub(r'\b(static|inline|extern)\b', '', head).strip() == 'void' else 'return ' + call + ';'
    destination.write_text('#include "' + str(source) + '"\n' + contract + declaration +
                           '\n{ ' + statement + ' }\n')
    return entry, bool(contract)


def context_properties(path, name):
    """Separate the callee's entry assumptions from obligations in its body.

    Frama-C reports a function-level requires as `precondition`, aggregating
    caller statuses at the declaration. Calls inside the target instead have
    kind `precondition of <callee>` and remain target proof obligations (also
    for recursive calls). Keep entry and generated-wrapper checks as diagnostics.
    """
    with path.open() as stream:
        reader = csv.DictReader(stream, delimiter='\t')
        if not {'function', 'property kind', 'status', 'property'} <= set(reader.fieldnames or ()):
            raise ValueError('Missing property-report columns')
        rows = list(reader)
    target = [r for r in rows if r['function'] == name]
    entry = [r for r in target if r['property kind'] == 'precondition']
    obligations = [r for r in target if r['property kind'] != 'precondition']
    calls = [r for r in rows if r['function'] == 'proofEvaGeneratedEntry'
             and r['property kind'] == 'precondition of ' + name]
    counts = lambda group: dict(collections.Counter(r['status'] for r in group))
    return {
        'target_properties': len(obligations),
        'target_status_counts': counts(obligations),
        'unproved_target_properties': [r for r in obligations if r['status'] != 'Valid'],
        'entry_preconditions': entry,
        'entry_precondition_status_counts': counts(entry),
        'wrapper_call_preconditions': calls,
        'wrapper_call_precondition_status_counts': counts(calls),
    }


def run_eva(command, source, name, folder, args, env, run_process):
    if not args.eva_before_wp:
        return {'status': 'disabled', 'scope': 'generated-entry-context'}
    folder.mkdir(parents=True, exist_ok=True)
    # A failed rerun must never leave a previous entry context available to WP.
    for filename in ('eva.sav', 'report.csv', 'result.json'):
        (folder / filename).unlink(missing_ok=True)
    result = {'status': 'not_started', 'scope': 'generated-entry-context',
              'full_contract_certificate': False, 'context_depth': 1, 'context_width': 1}
    try:
        context = EVA_CONTEXTS.get((source, name))
        if context:
            path = ROOT / context['path']
            (folder / 'entry.c').write_bytes(path.read_bytes())
            entry, copied_contract = 'proofEvaGeneratedEntry', False
            result.update(entry_kind='constructed-storage', entry_context=context,
                          entry_context_sha256=digest(path))
        else:
            entry, copied_contract = wrapper(ROOT / source, name, folder / 'entry.c')
        base = command[:command.index('-then')]
        base = [str(folder / 'entry.c') if x == source else x for x in base]
        extra_units = list(context['units'] if context else [])
        extra_units += EVA_EXTRA_UNITS.get((source, name), [])
        result['extra_units'] = list(dict.fromkeys(extra_units))
        base += [unit for unit in result['extra_units'] if unit not in base]
        targets = command[command.index('-rte-initialized') + 1]
        eva = base + ['-main', entry, '-lib-entry', '-then', '-warn-invalid-pointer',
                      '-rte', '-rte-select', name, '-rte-initialized', targets,
                      '-then', '-no-rte', '-eva', '-eva-precision', '4',
                      '-eva-no-skip-stdlib-specs', '-eva-no-remove-redundant-alarms',
                      '-eva-context-depth', '1', '-eva-context-width', '1',
                      '-then', '-report', '-report-csv', str(folder / 'report.csv'),
                      '-save', str(folder / 'eva.sav')]
        (folder / 'command.txt').write_text(shlex.join(eva) + '\n')
        code, _, timeout = run_process(eva, ROOT, env, folder / 'proof.log', args.eva_timeout)
        result.update(status='timeout' if timeout else 'tool_error' if code else 'completed',
                      exit_code=code, copied_entry_contract=copied_contract)
        if (folder / 'report.csv').exists():
            result.update(context_properties(folder / 'report.csv', name))
    except (ValueError, OSError) as exc:
        result.update(status='entry_unavailable', error=str(exc))
    (folder / 'result.json').write_text(json.dumps(result, indent=2) + '\n')
    return result


def context_wp(command, name, folder, args, env, run_process, blockers, check_report):
    """Never promote this additional attempt to a full-contract certificate."""
    result = {'status': 'unavailable', 'scope': 'generated-entry-context',
              'full_contract_certificate': False}
    if not getattr(args, 'eva_before_wp', True):
        result['status'] = 'disabled'
        return result
    if not (folder / 'eva.sav').exists():
        return result
    out = folder / 'combined'; out.mkdir(exist_ok=True)
    for filename in ('report.json', 'properties.csv', 'result.json'):
        (out / filename).unlink(missing_ok=True)
    wp = command[command.index('-then') + 1:]
    wp = [x for x in wp if x != '-wp-rte']
    i = wp.index('-wp-strategy'); del wp[i:i+2]
    for option, value in [('-wp-prover', 'qed,alt-ergo,z3,cvc5'),
                          ('-wp-report-json', str(out / 'report.json')),
                          ('-wp-session', str(out / 'session'))]:
        wp[wp.index(option) + 1] = value
    why3 = command[command.index('-wp-why3-config') + 1]
    cmd = ['frama-c', '-load', str(folder / 'eva.sav'), '-no-eva',
           '-wp-why3-config', why3, *wp, '-then', '-report',
           '-report-csv', str(out / 'properties.csv')]
    (out / 'command.txt').write_text(shlex.join(cmd) + '\n')
    code, blocked, timeout = run_process(cmd, ROOT, env, out / 'proof.log', args.context_wp_timeout, True)
    result.update(status='blocked' if blocked else 'timeout' if timeout else 'tool_error' if code else 'unproved',
                  exit_code=code, warnings=blocked)
    if not code and not timeout and (out / 'report.json').exists():
        log = (out / 'proof.log').read_text()
        result['warnings'] = blockers(log)
        try:
            scheduled = re.findall(r'\[wp\] (\d+) goals? scheduled', log)
            if len(scheduled) != 1: raise ValueError('Missing unique WP schedule')
            selected = set(command[command.index('-wp-fct') + 1].split(','))
            counts, _, failures = check_report(out / 'report.json', selected, selected, int(scheduled[0]))
            result.update(context_properties(out / 'properties.csv', name))
            eva_log = (folder / 'proof.log').read_text()
            reachable = f'Values at end of function {name}:' in eva_log
            result.update(goals=counts, unproved_goals=failures)
            if (reachable and result['target_properties'] and
                    not result['unproved_target_properties'] and
                    not failures and not result['warnings']):
                result['status'] = 'context_proved'
        except (ValueError, KeyError) as exc:
            result.update(status='invalid_report', error=str(exc))
    (out / 'result.json').write_text(json.dumps(result, indent=2) + '\n')
    return result


BLOCKING_WARNINGS = ['might be unsound', 'Degenerated', "Neither code nor specification",
                    'Neither code nor explicit assigns',
                    "No 'assigns' specification", 'Memory model hypotheses',
                    'Unknown callee', "Missing 'calls'"]

# Allow generated frames to reach WP, while keeping their assumptions visible
# to the acceptance checks. Other categorical model blockers still stop a run.
GENERATED_ASSIGNS_WARNING = 'Neither code nor explicit assigns'
ANALYSIS_BLOCKERS = [w for w in BLOCKING_WARNINGS if w != GENERATED_ASSIGNS_WARNING]


def run_process(cmd, root, env, log, limit, fail_fast=False):
    """Stop only our own process group; categorical blockers can never pass."""
    with log.open('w') as stream:
        launch = (['prlimit', '--as=1610612736', '--', *cmd]
                  if Path(cmd[0]).name == 'frama-c' else cmd)
        proc = subprocess.Popen(launch, cwd=root, env=env, stdout=stream,
                                stderr=subprocess.STDOUT, start_new_session=True)
        deadline = time.monotonic() + limit
        blocked, timed_out = [], False
        try:
            while proc.poll() is None:
                if fail_fast or '-wp' in cmd:
                    text = log.read_text(errors='replace')
                    blocked = [needle for needle in ANALYSIS_BLOCKERS if needle in text]
                timed_out = time.monotonic() >= deadline
                if blocked or timed_out:
                    try: os.killpg(proc.pid, signal.SIGKILL)
                    except ProcessLookupError: pass
                    proc.wait()
                    break
                time.sleep(0.1)
            return proc.returncode, blocked, timed_out
        finally:
            if proc.poll() is None:
                try: os.killpg(proc.pid, signal.SIGKILL)
                except ProcessLookupError: pass
                proc.wait()



def check_wp_report(path, expected, allow_no_rte=(), scheduled=None):
    goals = json.loads(path.read_text())
    if not isinstance(goals, list) or not goals:
        raise ValueError('Missing proof obligations')
    ids = [g.get('goal') for g in goals]
    if any(not isinstance(key, str) for key in ids) or len(set(ids)) != len(ids):
        raise ValueError('Missing or duplicate goal identifier')
    if scheduled is not None and len(goals) != scheduled:
        raise ValueError('Report does not contain every scheduled goal')
    counts, rte, failures = collections.Counter(), collections.Counter(), []
    for goal in goals:
        if goal.get('smoke'):
            if goal.get('passed') is not True: failures.append(goal.get('goal'))
            continue
        name = goal.get('function')
        if name not in expected: raise ValueError('Unexpected function: ' + str(name))
        counts[name] += 1
        rte[name] += '_assert_rte_' in goal.get('goal', '')
        if goal.get('passed') is not True or goal.get('verdict') != 'valid':
            failures.append(goal.get('goal', '<unnamed>'))
    for name in expected:
        if not counts[name] or (not rte[name] and name not in allow_no_rte):
            raise ValueError('Missing function/RTE coverage: ' + name)
    return dict(counts), dict(rte), failures

