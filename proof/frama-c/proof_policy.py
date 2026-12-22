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
EVA_CONTEXTS.update({('core/nic.c', 'nicGetPhysicalInterface'): {'path': 'proof/frama-c/codebase/contexts/nic_get_physical_interface.c', 'units': [], 'coverage': 'Three explicitly initialized interface objects; count 3, any starting member, parents null or within the active pool including cycles, and driver pointers null or a real descriptor address. Only pointer identity is read from the descriptor. Other layouts and larger pools are not covered.'}, ('core/ethernet.c', 'ethDropMacAddr'): {'path': 'proof/frama-c/codebase/contexts/eth_drop_mac_addr.c', 'units': ['core/nic.c'], 'coverage': 'No-driver behavior only; initialized three-interface pool, matching/nonmatching MAC slots, each refcount 0..3, and one multicast address. Real NIC helper body included. Hardware callbacks and other storage shapes are not covered.'}, ('core/nic.c', 'nicUpdateMacAddrFilter'): {'path': 'proof/frama-c/codebase/contexts/nic_update_mac_filter.c', 'units': [], 'coverage': 'No-driver behavior only in explicitly initialized interface storage; no claim about hardware callbacks.'}, ('ipv4/ipv4_multicast.c', 'ipv4DropMulticastAddr'): {'path': 'proof/frama-c/codebase/contexts/ipv4_drop_multicast.c', 'units': ['core/nic.c', 'core/ethernet.c'], 'coverage': 'No-driver behavior only; three initialized interfaces with count 3 and arbitrary in-pool/null parents including cycles. Fixed multicast 224.1.2.3, matching/nonmatching slots and reference counts 0..3. Real NIC/Ethernet bodies included. Other addresses, larger pools, other layouts and hardware callbacks are not covered.'}})
EVA_CONTEXTS[('ipv4/auto_ip_misc.c', 'autoIpChangeState')] = {
    'path': 'proof/frama-c/codebase/contexts/auto_ip_change_state.c',
    'units': ['proof/frama-c/models/auto_ip_callback_eva.c'],
    'coverage': ('Separate initialized context, network and interface storage; '
                 'null or assumed external callback; null or local interface; '
                 'arbitrary scalar arguments. Non-null callback uses an explicitly '
                 'assumed arbitrary-state abstraction, not an application body. '
                 'Other storage/aliasing arrangements are not covered.'),
}
INPUTS += ['proof/frama-c/models/auto_ip_callback.h',
           'proof/frama-c/models/auto_ip_callback_eva.c']
# Initialized lifecycle contexts; their configuration restrictions are explicit.
EVA_CONTEXTS.update({('ipv4/auto_ip.c', 'autoIpInit'): {'path': 'proof/frama-c/codebase/contexts/ip_lessons_autoIpInit.c',
                                    'units': [],
                                    'coverage': 'Separate initialized '
                                                'one-interface/context/network storage; null and '
                                                'non-null context; default settings for init with '
                                                'null/non-null settings and interface choices. '
                                                'Null application callbacks and link down; other '
                                                'application callbacks and runtime configurations '
                                                'are not covered.'},
 ('ipv4/auto_ip.c', 'autoIpDeinit'): {'path': 'proof/frama-c/codebase/contexts/ip_lessons_autoIpDeinit.c',
                                      'units': [],
                                      'coverage': 'Separate initialized '
                                                  'one-interface/context/network storage; null and '
                                                  'non-null context; default settings for init '
                                                  'with null/non-null settings and interface '
                                                  'choices. Null application callbacks and link '
                                                  'down; other application callbacks and runtime '
                                                  'configurations are not covered.'},
 ('ipv4/auto_ip.c', 'autoIpStart'): {'path': 'proof/frama-c/codebase/contexts/ip_lessons_autoIpStart.c',
                                     'units': [],
                                     'coverage': 'Separate initialized '
                                                 'one-interface/context/network storage; null and '
                                                 'non-null context; default settings for init with '
                                                 'null/non-null settings and interface choices. '
                                                 'Null application callbacks and link down; other '
                                                 'application callbacks and runtime configurations '
                                                 'are not covered.'},
 ('ipv4/auto_ip.c', 'autoIpStop'): {'path': 'proof/frama-c/codebase/contexts/ip_lessons_autoIpStop.c',
                                    'units': [],
                                    'coverage': 'Separate initialized '
                                                'one-interface/context/network storage; null and '
                                                'non-null context; default settings for init with '
                                                'null/non-null settings and interface choices. '
                                                'Null application callbacks and link down; other '
                                                'application callbacks and runtime configurations '
                                                'are not covered.'},
 ('ipv6/slaac.c', 'slaacInit'): {'path': 'proof/frama-c/codebase/contexts/ip_lessons_slaacInit.c',
                                 'units': [],
                                 'coverage': 'Separate initialized one-interface/context/network '
                                             'storage; null and non-null context; default settings '
                                             'for init with null/non-null settings and interface '
                                             'choices. Null application callbacks and link down; '
                                             'other application callbacks and runtime '
                                             'configurations are not covered.'},
 ('ipv6/slaac.c', 'slaacDeinit'): {'path': 'proof/frama-c/codebase/contexts/ip_lessons_slaacDeinit.c',
                                   'units': [],
                                   'coverage': 'Separate initialized one-interface/context/network '
                                               'storage; null and non-null context; default '
                                               'settings for init with null/non-null settings and '
                                               'interface choices. Null application callbacks and '
                                               'link down; other application callbacks and runtime '
                                               'configurations are not covered.'},
 ('ipv6/slaac.c', 'slaacStart'): {'path': 'proof/frama-c/codebase/contexts/ip_lessons_slaacStart.c',
                                  'units': [],
                                  'coverage': 'Separate initialized one-interface/context/network '
                                              'storage; null and non-null context; default '
                                              'settings for init with null/non-null settings and '
                                              'interface choices. Null application callbacks and '
                                              'link down; other application callbacks and runtime '
                                              'configurations are not covered.'},
 ('ipv6/slaac.c', 'slaacStop'): {'path': 'proof/frama-c/codebase/contexts/ip_lessons_slaacStop.c',
                                 'units': [],
                                 'coverage': 'Separate initialized one-interface/context/network '
                                             'storage; null and non-null context; default settings '
                                             'for init with null/non-null settings and interface '
                                             'choices. Null application callbacks and link down; '
                                             'other application callbacks and runtime '
                                             'configurations are not covered.'},
 ('ipv6/ndp_router_adv.c', 'ndpRouterAdvInit'): {'path': 'proof/frama-c/codebase/contexts/ip_lessons_ndpRouterAdvInit.c',
                                                 'units': [],
                                                 'coverage': 'Separate initialized '
                                                             'one-interface/context/network '
                                                             'storage; null and non-null context; '
                                                             'default settings for init with '
                                                             'null/non-null settings and interface '
                                                             'choices. Null application callbacks '
                                                             'and link down; other application '
                                                             'callbacks and runtime configurations '
                                                             'are not covered.'},
 ('ipv6/ndp_router_adv.c', 'ndpRouterAdvDeinit'): {'path': 'proof/frama-c/codebase/contexts/ip_lessons_ndpRouterAdvDeinit.c',
                                                   'units': [],
                                                   'coverage': 'Separate initialized '
                                                               'one-interface/context/network '
                                                               'storage; null and non-null '
                                                               'context; default settings for init '
                                                               'with null/non-null settings and '
                                                               'interface choices. Null '
                                                               'application callbacks and link '
                                                               'down; other application callbacks '
                                                               'and runtime configurations are not '
                                                               'covered.'}})
EVA_CONTEXTS.update({('ipv6/ipv6.c', 'ipv6GetLinkLocalAddr'): {'path': 'proof/frama-c/codebase/contexts/ip_lessons_ipv6GetLinkLocalAddr.c',
                                           'units': [],
                                           'coverage': 'One initialized interface/network, '
                                                       'separate local address/output storage. '
                                                       'Arbitrary address bytes and index; address '
                                                       'states 0..3, prefix lengths 0..128, '
                                                       'arbitrary uint32 lifetimes, permanent '
                                                       'flags 0/1; other interface fields zero. No '
                                                       'application/hardware callbacks. Other '
                                                       'aliases and storage shapes excluded. '
                                                       'Null/non-null input and output choices are '
                                                       'included.'},
 ('ipv6/ipv6.c', 'ipv6GetGlobalAddr'): {'path': 'proof/frama-c/codebase/contexts/ip_lessons_ipv6GetGlobalAddr.c',
                                        'units': [],
                                        'coverage': 'One initialized interface/network, separate '
                                                    'local address/output storage. Arbitrary '
                                                    'address bytes and index; address states 0..3, '
                                                    'prefix lengths 0..128, arbitrary uint32 '
                                                    'lifetimes, permanent flags 0/1; other '
                                                    'interface fields zero. No '
                                                    'application/hardware callbacks. Other aliases '
                                                    'and storage shapes excluded. Null/non-null '
                                                    'input and output choices are included.'},
 ('ipv6/ipv6.c', 'ipv6GetDefaultRouter'): {'path': 'proof/frama-c/codebase/contexts/ip_lessons_ipv6GetDefaultRouter.c',
                                           'units': [],
                                           'coverage': 'One initialized interface/network, '
                                                       'separate local address/output storage. '
                                                       'Arbitrary address bytes and index; address '
                                                       'states 0..3, prefix lengths 0..128, '
                                                       'arbitrary uint32 lifetimes, permanent '
                                                       'flags 0/1; other interface fields zero. No '
                                                       'application/hardware callbacks. Other '
                                                       'aliases and storage shapes excluded. '
                                                       'Null/non-null input and output choices are '
                                                       'included.'},
 ('ipv6/ipv6.c', 'ipv6GetPrefix'): {'path': 'proof/frama-c/codebase/contexts/ip_lessons_ipv6GetPrefix.c',
                                    'units': [],
                                    'coverage': 'One initialized interface/network, separate local '
                                                'address/output storage. Arbitrary address bytes '
                                                'and index; address states 0..3, prefix lengths '
                                                '0..128, arbitrary uint32 lifetimes, permanent '
                                                'flags 0/1; other interface fields zero. No '
                                                'application/hardware callbacks. Other aliases and '
                                                'storage shapes excluded. Null/non-null input and '
                                                'output choices are included.'},
 ('ipv6/ipv6_misc.c', 'ipv6FlushPrefixList'): {'path': 'proof/frama-c/codebase/contexts/ip_lessons_ipv6FlushPrefixList.c',
                                               'units': [],
                                               'coverage': 'One initialized interface/network, '
                                                           'separate local address/output storage. '
                                                           'Arbitrary address bytes and index; '
                                                           'address states 0..3, prefix lengths '
                                                           '0..128, arbitrary uint32 lifetimes, '
                                                           'permanent flags 0/1; other interface '
                                                           'fields zero. No application/hardware '
                                                           'callbacks. Other aliases and storage '
                                                           'shapes excluded.'},
 ('ipv6/ipv6_misc.c', 'ipv6FlushDefaultRouterList'): {'path': 'proof/frama-c/codebase/contexts/ip_lessons_ipv6FlushDefaultRouterList.c',
                                                      'units': [],
                                                      'coverage': 'One initialized '
                                                                  'interface/network, separate '
                                                                  'local address/output storage. '
                                                                  'Arbitrary address bytes and '
                                                                  'index; address states 0..3, '
                                                                  'prefix lengths 0..128, '
                                                                  'arbitrary uint32 lifetimes, '
                                                                  'permanent flags 0/1; other '
                                                                  'interface fields zero. No '
                                                                  'application/hardware callbacks. '
                                                                  'Other aliases and storage '
                                                                  'shapes excluded.'},
 ('ipv6/ipv6_misc.c', 'ipv6IsOnLink'): {'path': 'proof/frama-c/codebase/contexts/ip_lessons_ipv6IsOnLink.c',
                                        'units': [],
                                        'coverage': 'One initialized interface/network, separate '
                                                    'local address/output storage. Arbitrary '
                                                    'address bytes and index; address states 0..3, '
                                                    'prefix lengths 0..128, arbitrary uint32 '
                                                    'lifetimes, permanent flags 0/1; other '
                                                    'interface fields zero. No '
                                                    'application/hardware callbacks. Other aliases '
                                                    'and storage shapes excluded.'},
 ('ipv6/ipv6_misc.c', 'ipv6RemovePrefix'): {'path': 'proof/frama-c/codebase/contexts/ip_lessons_ipv6RemovePrefix.c',
                                            'units': [],
                                            'coverage': 'One initialized interface/network, '
                                                        'separate local address/output storage. '
                                                        'Arbitrary address bytes and index; '
                                                        'address states 0..3, prefix lengths '
                                                        '0..128, arbitrary uint32 lifetimes, '
                                                        'permanent flags 0/1; other interface '
                                                        'fields zero. No application/hardware '
                                                        'callbacks. Other aliases and storage '
                                                        'shapes excluded.'},
 ('ipv6/ipv6_pmtu.c', 'ipv6GetPathMtu'): {'path': 'proof/frama-c/codebase/contexts/ip_lessons_ipv6GetPathMtu.c',
                                          'units': ['ipv6/ndp_cache.c'],
                                          'coverage': 'One initialized interface/network, separate '
                                                      'local address/output storage. Arbitrary '
                                                      'address bytes and index; address states '
                                                      '0..3, prefix lengths 0..128, arbitrary '
                                                      'uint32 lifetimes, permanent flags 0/1; '
                                                      'other interface fields zero. No '
                                                      'application/hardware callbacks. Other '
                                                      'aliases and storage shapes excluded. '
                                                      'Arbitrary cache destination addresses/path '
                                                      'MTUs, interface MTU and tentative MTU.'},
 ('ipv6/ipv6_pmtu.c', 'ipv6UpdatePathMtu'): {'path': 'proof/frama-c/codebase/contexts/ip_lessons_ipv6UpdatePathMtu.c',
                                             'units': ['ipv6/ndp_cache.c'],
                                             'coverage': 'One initialized interface/network, '
                                                         'separate local address/output storage. '
                                                         'Arbitrary address bytes and index; '
                                                         'address states 0..3, prefix lengths '
                                                         '0..128, arbitrary uint32 lifetimes, '
                                                         'permanent flags 0/1; other interface '
                                                         'fields zero. No application/hardware '
                                                         'callbacks. Other aliases and storage '
                                                         'shapes excluded. Arbitrary cache '
                                                         'destination addresses/path MTUs, '
                                                         'interface MTU and tentative MTU.'},
 ('ipv6/ipv6_multicast.c', 'ipv6AddSrcAddr'): {'path': 'proof/frama-c/codebase/contexts/ip_lessons_ipv6AddSrcAddr.c',
                                               'units': [],
                                               'coverage': 'Initialized source list with arbitrary '
                                                           '16-byte source values and count '
                                                           '0..configured capacity; separate '
                                                           'arbitrary source input. Aliases into '
                                                           'the list and other storage layouts '
                                                           'excluded.'},
 ('ipv6/ipv6_multicast.c', 'ipv6RemoveSrcAddr'): {'path': 'proof/frama-c/codebase/contexts/ip_lessons_ipv6RemoveSrcAddr.c',
                                                  'units': [],
                                                  'coverage': 'Initialized source list with '
                                                              'arbitrary 16-byte source values and '
                                                              'count 0..configured capacity; '
                                                              'separate arbitrary source input. '
                                                              'Aliases into the list and other '
                                                              'storage layouts excluded.'},
 ('ipv6/ipv6_multicast.c', 'ipv6CreateMulticastFilterEntry'): {'path': 'proof/frama-c/codebase/contexts/ip_lessons_ipv6CreateMulticastFilterEntry.c',
                                                               'units': [],
                                                               'coverage': 'One initialized '
                                                                           'interface/network, '
                                                                           'separate local '
                                                                           'address/output '
                                                                           'storage. Arbitrary '
                                                                           'address bytes and '
                                                                           'index; address states '
                                                                           '0..3, prefix lengths '
                                                                           '0..128, arbitrary '
                                                                           'uint32 lifetimes, '
                                                                           'permanent flags 0/1; '
                                                                           'other interface fields '
                                                                           'zero. No '
                                                                           'application/hardware '
                                                                           'callbacks. Other '
                                                                           'aliases and storage '
                                                                           'shapes excluded. '
                                                                           'Arbitrary initialized '
                                                                           'filter addresses; '
                                                                           'separate multicast '
                                                                           'input, or any in-table '
                                                                           'entry for delete.'},
 ('ipv6/ipv6_multicast.c', 'ipv6DeleteMulticastFilterEntry'): {'path': 'proof/frama-c/codebase/contexts/ip_lessons_ipv6DeleteMulticastFilterEntry.c',
                                                               'units': [],
                                                               'coverage': 'One initialized '
                                                                           'interface/network, '
                                                                           'separate local '
                                                                           'address/output '
                                                                           'storage. Arbitrary '
                                                                           'address bytes and '
                                                                           'index; address states '
                                                                           '0..3, prefix lengths '
                                                                           '0..128, arbitrary '
                                                                           'uint32 lifetimes, '
                                                                           'permanent flags 0/1; '
                                                                           'other interface fields '
                                                                           'zero. No '
                                                                           'application/hardware '
                                                                           'callbacks. Other '
                                                                           'aliases and storage '
                                                                           'shapes excluded. '
                                                                           'Arbitrary initialized '
                                                                           'filter addresses; '
                                                                           'separate multicast '
                                                                           'input, or any in-table '
                                                                           'entry for delete.'}})
EVA_CONTEXTS.update({('ipv4/ipv4_multicast.c', 'ipv4AcceptMulticastAddr'): {'path': 'proof/frama-c/codebase/contexts/ip_lessons_ipv4AcceptMulticastAddr.c',
                                                        'units': ['core/nic.c', 'core/ethernet.c'],
                                                        'coverage': 'No-driver context: three '
                                                                    'initialized interface objects '
                                                                    'with arbitrary in-pool/null '
                                                                    'parents including cycles, '
                                                                    'matching/nonmatching MAC '
                                                                    'slots, refcounts 0..3, fixed '
                                                                    'IPv4 group 224.1.2.3. Actual '
                                                                    'NIC/Ethernet bodies; other '
                                                                    'addresses, hardware callbacks '
                                                                    'and storage layouts '
                                                                    'excluded.'},
 ('ipv6/ipv6_multicast.c', 'ipv6AcceptMulticastAddr'): {'path': 'proof/frama-c/codebase/contexts/ip_lessons_ipv6AcceptMulticastAddr.c',
                                                        'units': ['core/nic.c', 'core/ethernet.c'],
                                                        'coverage': 'No-driver context: three '
                                                                    'initialized interface objects '
                                                                    'with arbitrary in-pool/null '
                                                                    'parents including cycles, '
                                                                    'matching/nonmatching MAC '
                                                                    'slots, refcounts 0..3, fixed '
                                                                    'IPv6 group ff02::1. Actual '
                                                                    'NIC/Ethernet bodies; other '
                                                                    'addresses, hardware callbacks '
                                                                    'and storage layouts '
                                                                    'excluded.'},
 ('ipv6/ipv6_multicast.c', 'ipv6DropMulticastAddr'): {'path': 'proof/frama-c/codebase/contexts/ip_lessons_ipv6DropMulticastAddr.c',
                                                      'units': ['core/nic.c', 'core/ethernet.c'],
                                                      'coverage': 'No-driver context: three '
                                                                  'initialized interface objects '
                                                                  'with arbitrary in-pool/null '
                                                                  'parents including cycles, '
                                                                  'matching/nonmatching MAC slots, '
                                                                  'refcounts 0..3, fixed IPv6 '
                                                                  'group ff02::1. Actual '
                                                                  'NIC/Ethernet bodies; other '
                                                                  'addresses, hardware callbacks '
                                                                  'and storage layouts excluded.'},
 ('core/ethernet.c', 'ethAcceptMacAddr'): {'path': 'proof/frama-c/codebase/contexts/ip_lessons_ethAcceptMacAddr.c',
                                           'units': ['core/nic.c'],
                                           'coverage': 'No-driver context: three initialized '
                                                       'interface objects with arbitrary '
                                                       'in-pool/null parents including cycles, '
                                                       'matching/nonmatching MAC slots, refcounts '
                                                       '0..3, fixed MAC group 01:00:5e:01:02:03. '
                                                       'Actual NIC/Ethernet bodies; other '
                                                       'addresses, hardware callbacks and storage '
                                                       'layouts excluded.'}})
# These harnesses build their input storage explicitly from ordinary C globals.
for _context in EVA_CONTEXTS.values():
    if '/ip_lessons_' in _context['path']:
        _context['lib_entry'] = False
        _context['coverage'] += ' Mutable globals begin in their C initial state.'
EVA_CONTEXTS.update({('ipv6/ipv6_misc.c', 'ipv6UpdateInStats'): {'path': 'proof/frama-c/codebase/contexts/ip_lessons_ipv6UpdateInStats.c',
                                             'units': [],
                                             'lib_entry': False,
                                             'coverage': 'Separate initialized '
                                                         'one-interface/network storage; arbitrary '
                                                         'destination bytes, size_t packet length '
                                                         'and all counters touched by the target. '
                                                         'Other interface fields and mutable '
                                                         'globals start from C initialization; '
                                                         'other aliases/storage layouts excluded.'},
 ('ipv6/ipv6_misc.c', 'ipv6UpdateOutStats'): {'path': 'proof/frama-c/codebase/contexts/ip_lessons_ipv6UpdateOutStats.c',
                                              'units': [],
                                              'lib_entry': False,
                                              'coverage': 'Separate initialized '
                                                          'one-interface/network storage; '
                                                          'arbitrary destination bytes, size_t '
                                                          'packet length and all counters touched '
                                                          'by the target. Other interface fields '
                                                          'and mutable globals start from C '
                                                          'initialization; other aliases/storage '
                                                          'layouts excluded.'}})
EVA_CONTEXTS[('ipv6/slaac.c', 'slaacStart')]['units'] = ['ipv6/ipv6_misc.c']
EVA_CONTEXTS.update({('ipv4/icmp.c', 'icmpProcessMessage'): {'coverage': 'Separate initialized one-interface/network '
                                                     'storage; one chunk backed by a 256-byte '
                                                     'word-aligned payload, arbitrary initialized '
                                                     'bytes and pseudo-header, length 0..256 and '
                                                     'offset within length. IPv6 ancillary fields '
                                                     'zero; mutable globals in C initial state. '
                                                     'All message-type bytes remain arbitrary. '
                                                     'Larger/multipart buffers, other layouts, '
                                                     'hardware/application environments excluded. '
                                                     'Real buffer and checksum bodies included; '
                                                     'reached callee obligations remain subject to '
                                                     'review.',
                                         'lib_entry': False,
                                         'path': 'proof/frama-c/codebase/contexts/ip_lessons_icmpProcessMessage.c',
                                         'units': ['core/net_mem.c', 'core/ip.c']},
 ('ipv6/icmpv6.c', 'icmpv6ProcessMessage'): {'coverage': 'Separate initialized '
                                                         'one-interface/network storage; one chunk '
                                                         'backed by a 256-byte word-aligned '
                                                         'payload, arbitrary initialized bytes and '
                                                         'pseudo-header, length 0..256 and offset '
                                                         'within length. IPv6 ancillary fields '
                                                         'zero; mutable globals in C initial '
                                                         'state. All message-type bytes remain '
                                                         'arbitrary. Larger/multipart buffers, '
                                                         'other layouts, hardware/application '
                                                         'environments excluded. Real buffer and '
                                                         'checksum bodies included; reached callee '
                                                         'obligations remain subject to review.',
                                             'lib_entry': False,
                                             'path': 'proof/frama-c/codebase/contexts/ip_lessons_icmpv6ProcessMessage.c',
                                             'units': ['core/net_mem.c', 'core/ip.c']}})
EVA_CONTEXTS.update({('ipv6/ndp_misc.c', 'ndpSelectDefaultRouter'): {'coverage': 'Separate initialized '
                                                             'one-interface/network and '
                                                             'address/output storage; arbitrary '
                                                             'address bytes, router lifetimes and '
                                                             'prefix fields as in '
                                                             'ip_lessons_initialized.h; neighbor '
                                                             'states 0..6 and arbitrary '
                                                             'initialized neighbor addresses. '
                                                             'Optional unreachable pointer and '
                                                             'both dontRoute choices. Other '
                                                             'storage/aliasing layouts excluded; '
                                                             'mutable globals in C initial state. '
                                                             'Real prefix/cache search bodies '
                                                             'included.',
                                                 'lib_entry': False,
                                                 'path': 'proof/frama-c/codebase/contexts/ip_lessons_ndpSelectDefaultRouter.c',
                                                 'units': ['ipv6/ndp_cache.c', 'ipv6/ipv6_misc.c']},
 ('ipv6/ndp_misc.c', 'ndpSelectNextHop'): {'coverage': 'Separate initialized one-interface/network '
                                                       'and address/output storage; arbitrary '
                                                       'address bytes, router lifetimes and prefix '
                                                       'fields as in ip_lessons_initialized.h; '
                                                       'neighbor states 0..6 and arbitrary '
                                                       'initialized neighbor addresses. Optional '
                                                       'unreachable pointer and both dontRoute '
                                                       'choices. Other storage/aliasing layouts '
                                                       'excluded; mutable globals in C initial '
                                                       'state. Real prefix/cache search bodies '
                                                       'included.',
                                           'lib_entry': False,
                                           'path': 'proof/frama-c/codebase/contexts/ip_lessons_ndpSelectNextHop.c',
                                           'units': ['ipv6/ndp_cache.c', 'ipv6/ipv6_misc.c']}})
INPUTS += [context['path'] for context in EVA_CONTEXTS.values()]
INPUTS += ["proof/frama-c/codebase/contexts/ip_lessons_initialized.h"]
INPUTS += ['proof/frama-c/codebase/contexts/nic_initialized_pool.h']
INPUTS += ['proof/frama-c/codebase/contexts/ip_checksum_chunks.h']

# Real callee bodies needed by Eva for return/output correlations. These are
# deliberately absent from the fresh, modular WP command.
EVA_EXTRA_UNITS = {
    ('coap/coap_message.c', 'coapGetPayload'): ['coap/coap_option.c'],
    ('coap/coap_client_request.c', 'coapClientGetPayload'):
        ['coap/coap_message.c', 'coap/coap_option.c'],
    ('coap/coap_client_request.c', 'coapClientGetType'): ['coap/coap_message.c'],
}


def mark_external_model(result, assumptions):
    """Keep successful model-conditional runs out of unconditional proof counts."""
    if not assumptions:
        return
    result['assumed_external_contracts'] = list(assumptions)
    if result['status'] == 'proved':
        result['status'] = 'external_model_conditional'
    context = result.get('context_proof')
    if context is not None:
        context['assumed_external_contracts'] = list(assumptions)
        if context.get('status') == 'context_proved':
            context['status'] = 'external_model_context_conditional'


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
        eva = base + ['-main', entry,
                      '-lib-entry' if not context or context.get('lib_entry', True) else '-no-lib-entry',
                      '-then', '-warn-invalid-pointer',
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
# A degenerated individual WP goal is reported, not a reason to kill other goals.
ANALYSIS_BLOCKERS = [w for w in BLOCKING_WARNINGS
                     if w not in {GENERATED_ASSIGNS_WARNING, 'Degenerated'}]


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
    # WP can reuse a call-point goal name in several named behaviors.
    # Preserve each obligation; only an identical name/behavior pair is duplicate.
    ids = [(g.get('goal'), g.get('behavior', '')) for g in goals]
    if (any(not isinstance(key, str) or not key or not isinstance(behavior, str)
            for key, behavior in ids) or len(set(ids)) != len(ids)):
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

