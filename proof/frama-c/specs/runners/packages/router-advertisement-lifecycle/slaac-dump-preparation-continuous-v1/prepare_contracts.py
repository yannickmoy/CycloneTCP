"""Preparation only: emit source-bound enabled-trace candidate interfaces.

Run only after the actual native/formal profile has been measured. The profile
JSON is an explicit input, not a way to silently change production constants.
No analysis command is executed here.
"""
from pathlib import Path
import argparse
import hashlib
import json
import os

p = argparse.ArgumentParser()
p.add_argument('--profile', type=Path, required=True)
p.add_argument('--out', type=Path, required=True)
p.add_argument('--entry', type=Path, required=True)
a = p.parse_args()
profile = json.loads(a.profile.read_text())
sizes = profile['measured_sizes']
for key in ['IPV6_ADDR_LIST_SIZE', 'IPV6_PREFIX_LIST_SIZE',
            'IPV6_ROUTER_LIST_SIZE', 'IPV6_DNS_SERVER_LIST_SIZE']:
    assert isinstance(sizes[key], int) and not isinstance(sizes[key], bool)
    assert 1 <= sizes[key] < 65536, key
assert profile['SLAAC_TRACE_LEVEL'] == 4
assert profile['sizeof_size_t'] == 8 and profile['PRIuSIZE'] == 'zu'
assert profile['noRTOS'] is True
assert profile['IPV6_SUPPORT'] == 1 and profile['SLAAC_SUPPORT'] == 1
out = a.out.resolve()
out.mkdir(exist_ok=False)

dump = r'''   requires reached_context: \valid_read(context);
   requires reached_interface_pointer: \initialized(&context->interface);
   requires reached_interface: \valid_read(context->interface);
   requires reached_addresses: \forall integer i; 0 <= i < @ADDR@ ==>
      \initialized(context->interface->ipv6Context.addrList[i].addr.w + (0 .. 7));
   requires reached_prefixes: \forall integer i; 0 <= i < @PREFIX@ ==>
      \initialized(context->interface->ipv6Context.prefixList[i].prefix.w + (0 .. 7));
   requires reached_prefix_lengths: \forall integer i; 0 <= i < @PREFIX@ ==>
      \initialized(&context->interface->ipv6Context.prefixList[i].prefixLen);
   requires reached_routers: \forall integer i; 0 <= i < @ROUTER@ ==>
      \initialized(context->interface->ipv6Context.routerList[i].addr.w + (0 .. 7));
   requires reached_dns: \forall integer i; 0 <= i < @DNS@ ==>
      \initialized(context->interface->ipv6Context.dnsServerList[i].w + (0 .. 7));
   requires reached_mtu: \initialized(&context->interface->ipv6Context.linkMtu);
   terminates \true;
   exits \false;
   // Actual logging/static-buffer effects are not hidden by a bounded frame.
'''
for token, key in [('ADDR', 'IPV6_ADDR_LIST_SIZE'), ('PREFIX', 'IPV6_PREFIX_LIST_SIZE'),
                   ('ROUTER', 'IPV6_ROUTER_LIST_SIZE'), ('DNS', 'IPV6_DNS_SERVER_LIST_SIZE')]:
    dump = dump.replace('@' + token + '@', str(sizes[key]))
formatter = r'''   requires reached_address: \valid_read(ipAddr);
   requires reached_words: \initialized(ipAddr->w + (0 .. 7));
   requires writable_output: str == \null || \valid(str + (0 .. 39));
   requires input_output_separation: str == \null ||
      \separated(ipAddr, str + (0 .. 39));
   terminates \true;
   exits \false;
   // Static-buffer and sprintf effects remain unbounded in this candidate.
   ensures result_nonnull: \result != \null;
   ensures supplied_output: str != \null ==> \result == str;
   // No initialized-string post is supplied as a logging-call bridge.
'''
empty = '   terminates \\true;\n   exits \\false;\n   assigns \\nothing;\n'
specs = {'slaacDumpConfig': dump, 'ipv6AddrToString': formatter,
         'osSuspendAllTasks': empty, 'osResumeAllTasks': empty}
for name, clauses in specs.items():
    (out / (name + '.acsl.in')).write_text('function ' + name + ':\n  contract:\n' + clauses)

interfaces = []
for name, cfile, hfile in [
        ('slaacDumpConfig', 'CycloneTCP/ipv6/slaac_misc.c', 'CycloneTCP/ipv6/slaac_misc.h'),
        ('ipv6AddrToString', 'CycloneTCP/ipv6/ipv6.c', 'CycloneTCP/ipv6/ipv6.h'),
        ('osSuspendAllTasks', 'Common/os_port_none.c', 'Common/os_port_none.h'),
        ('osResumeAllTasks', 'Common/os_port_none.c', 'Common/os_port_none.h')]:
    interfaces.append({'function': name, 'template': name + '.acsl.in',
                       'sites': {cfile: 'remove' if name == 'slaacDumpConfig' else 'replace',
                                 hfile: 'remove'}})
# The original assigns-nothing annotation is conditional on disabled tracing.
# Remove it, then place the enabled candidate after its unchanged #endif. This
# preserves every executable/preprocessor token and prevents an inactive spec.
annotation_edits = [{
    'path': 'CycloneTCP/ipv6/slaac_misc.c',
    'before': '#endif\nvoid slaacDumpConfig(SlaacContext *context)',
    'after': '#endif\n/*@\n' + dump + '*/\nvoid slaacDumpConfig(SlaacContext *context)',
    'reason': 'Enabled-trace candidate is outside the preserved disabled-trace guard'}]
entry = a.entry.resolve()
manifest = {'interfaces': interfaces, 'annotation_edits': annotation_edits,
            'extra_sources': [{'source': os.path.relpath(entry, out),
                               'destination': 'CycloneTCP/proof/frama-c/codebase/contexts/slaac-dump-entry.c'}]}
(out / 'interfaces.json').write_text(json.dumps(manifest, indent=2) + '\n')
(out / 'scope.json').write_text(json.dumps({
    'reviewed': False, 'accepted': False, 'certified': False,
    'status': 'unexecuted candidate obligations',
    'profile': str(a.profile.resolve()),
    'profile_sha256': hashlib.sha256(a.profile.read_bytes()).hexdigest(),
    'profile_values': profile,
    'scope': 'Enabled INFO, actual Linux x86_64/noRTOS; all reached slot payloads initialized, validity/state flags unused.',
    'stronger_storage': 'Readable containing context/interface objects, not a minimal physical-field extent theorem.',
    'frames': 'No whole-context preservation or bounded logger/static-buffer frame is claimed.',
    'helper_cuts': 'Fresh actual formatter and noRTOS helpers must be scheduled independently; no initialized-string provider or libc proof.',
    'termination': 'Termination and no-exit are attempted obligations, not assumptions established by generation.',
    'ordinary_callers': 'Actual ParseRouterAdv caller remains a separate broader boundary.',
    'disabled_trace': 'Previously reviewed disabled body is neither repeated nor transferred.'}, indent=2) + '\n')
os.sync()
print('PREPARED', out)
