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
STRING_AXIOMATIC_MODEL = STRING_MODEL.with_name('__fc_string_axiomatic.h')
STANDARD_STRING_AXIOMATIC_SHA256 = 'a6fb0dc9236f583fa6eaed1515ea1ab18cea95980432c9a10628a89938d4ae36'
INPUTS = ['proof/frama-c/proof_policy.py', str(STRING_MODEL.relative_to(ROOT)),
          str(STRING_AXIOMATIC_MODEL.relative_to(ROOT))]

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
    ('coap/coap_message.c', 'coapCompareToken'): {
        'path': 'proof/frama-c/codebase/contexts/coap_compare_token.c',
        'units': [],
        'lib_entry': False,
        'coverage': ('Two initialized local byte arrays, each containing a packed '
                     'header plus 15 trailing bytes. Arbitrary header/token bytes '
                     'cover all four-bit token lengths 0..15, equal and unequal '
                     'lengths, and matching/nonmatching tokens. Separate-buffer '
                     'and same-pointer calls are included; shifted overlaps and '
                     'other storage shapes are not covered.'),
    },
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
                                                       'All three starting interfaces are retained '
                                                       'through separate call sites with definite addresses. '
                                                       'Actual NIC/Ethernet bodies; other '
                                                       'addresses, hardware callbacks and storage '
                                                       'layouts excluded.'}})
EVA_CONTEXTS[('ipv4/arp.c', 'arpEnable')] = {
    'path': 'proof/frama-c/codebase/contexts/ip_lessons_arpEnable.c',
    'units': ['ipv4/arp_cache.c', 'core/net_mem.c'],
    'coverage': 'One separate initialized interface/network; null and non-null '
                'arguments at separate call sites, enable 0/1, each ARP state '
                '0..6. Slot zero may own one queued heap buffer with zero or '
                'one 16-byte heap chunk; other queues empty. Allocation failures '
                'retained. Actual ARP, buffer-release and no-RTOS clock/mutex/free '
                'bodies. Multiple pending packets, larger/multipart buffers, '
                'other aliases and storage shapes excluded.'}
# Verify release helpers in the same constructed ownership context as arpEnable.
for _arp_release_source, _arp_release_name in (
        ('ipv4/arp_cache.c', 'arpFlushCache'),
        ('ipv4/arp_cache.c', 'arpFlushQueuedPackets'),
        ('core/net_mem.c', 'netBufferFree'),
        ('core/net_mem.c', 'netBufferSetLength'),
        ('core/net_mem.c', 'memPoolFree')):
    EVA_CONTEXTS[(_arp_release_source, _arp_release_name)] = dict(
        EVA_CONTEXTS[('ipv4/arp.c', 'arpEnable')])
    EVA_CONTEXTS[(_arp_release_source, _arp_release_name)]['coverage'] += (
        ' Helper reached through arpEnable; netBufferSetLength only called with length zero.')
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
for _port in ('1', '2'):
    EVA_CONTEXTS[(f'drivers/mac/stm32mp13xx_eth{_port}_driver.c',
                  f'stm32mp13xxEth{_port}CalcCrc')] = {
        'path': f'proof/frama-c/codebase/contexts/mp13_crc{_port}.c',
        'units': [], 'lib_entry': False,
        'coverage': ('One 64-byte static buffer with arbitrary initialized bytes and '
                     'length 0..64, plus a null-pointer/zero-length call. Larger '
                     'buffers and other storage layouts excluded; other globals '
                     'start in their C initial state. The CRC body has no calls '
                     'or hardware accesses.')}

for _name in ('netGenerateRandRange', 'netGenerateRand', 'netGenerateRandBit'):
    EVA_CONTEXTS[('core/net_misc.c', _name)] = {
        'path': 'proof/frama-c/codebase/contexts/rand_range_initialized.c',
        'units': [], 'lib_entry': False,
        'coverage': ('One static context with arbitrary initialized 36 state bytes and '
                     'entropy word, arbitrary uint32_t bounds, real generator bodies, '
                     'and a null-context call only for max <= min. Other context '
                     'fields/globals start in their C initial state. Functional/RTE '
                     'scope only; no distribution or security claim.')}

INPUTS += [context['path'] for context in EVA_CONTEXTS.values()]
INPUTS += ["proof/frama-c/codebase/contexts/ip_lessons_initialized.h"]
INPUTS += ['proof/frama-c/codebase/contexts/nic_initialized_pool.h']
INPUTS += ['proof/frama-c/codebase/contexts/ip_checksum_chunks.h']

# Constructed byte-buffer contexts for reviewed driver CRC helpers.
EVA_CONTEXTS.update({('drivers/eth/adin1110_driver.c', 'adin1110CalcCrc'): {'coverage': 'Arbitrary initialized bytes '
                                                                    'in one 64-byte array, length '
                                                                    '0..64, and NULL with zero '
                                                                    'length. No target global '
                                                                    'reads; other buffer sizes, '
                                                                    'aliases and storage shapes '
                                                                    'are outside this context. '
                                                                    'Independent WP covers the '
                                                                    'stated contract.',
                                                        'lib_entry': False,
                                                        'path': 'proof/frama-c/codebase/contexts/crc_adin1110CalcCrc.c',
                                                        'units': []},
 ('drivers/eth/adin1111_driver.c', 'adin1111CalcCrc'): {'coverage': 'Arbitrary initialized bytes '
                                                                    'in one 64-byte array, length '
                                                                    '0..64, and NULL with zero '
                                                                    'length. No target global '
                                                                    'reads; other buffer sizes, '
                                                                    'aliases and storage shapes '
                                                                    'are outside this context. '
                                                                    'Independent WP covers the '
                                                                    'stated contract.',
                                                        'lib_entry': False,
                                                        'path': 'proof/frama-c/codebase/contexts/crc_adin1111CalcCrc.c',
                                                        'units': []},
 ('drivers/eth/dm9000_driver.c', 'dm9000CalcCrc'): {'coverage': 'Arbitrary initialized bytes in '
                                                                'one 64-byte array, length 0..64, '
                                                                'and NULL with zero length. No '
                                                                'target global reads; other buffer '
                                                                'sizes, aliases and storage shapes '
                                                                'are outside this context. '
                                                                'Independent WP covers the stated '
                                                                'contract.',
                                                    'lib_entry': False,
                                                    'path': 'proof/frama-c/codebase/contexts/crc_dm9000CalcCrc.c',
                                                    'units': []},
 ('drivers/eth/enc28j60_driver.c', 'enc28j60CalcCrc'): {'coverage': 'Arbitrary initialized bytes '
                                                                    'in one 64-byte array, length '
                                                                    '0..64, and NULL with zero '
                                                                    'length. No target global '
                                                                    'reads; other buffer sizes, '
                                                                    'aliases and storage shapes '
                                                                    'are outside this context. '
                                                                    'Independent WP covers the '
                                                                    'stated contract.',
                                                        'lib_entry': False,
                                                        'path': 'proof/frama-c/codebase/contexts/crc_enc28j60CalcCrc.c',
                                                        'units': []},
 ('drivers/eth/enc424j600_driver.c', 'enc424j600CalcCrc'): {'coverage': 'Arbitrary initialized '
                                                                        'bytes in one 64-byte '
                                                                        'array, length 0..64, and '
                                                                        'NULL with zero length. No '
                                                                        'target global reads; '
                                                                        'other buffer sizes, '
                                                                        'aliases and storage '
                                                                        'shapes are outside this '
                                                                        'context. Independent WP '
                                                                        'covers the stated '
                                                                        'contract.',
                                                            'lib_entry': False,
                                                            'path': 'proof/frama-c/codebase/contexts/crc_enc424j600CalcCrc.c',
                                                            'units': []},
 ('drivers/eth/enc624j600_driver.c', 'enc624j600CalcCrc'): {'coverage': 'Arbitrary initialized '
                                                                        'bytes in one 64-byte '
                                                                        'array, length 0..64, and '
                                                                        'NULL with zero length. No '
                                                                        'target global reads; '
                                                                        'other buffer sizes, '
                                                                        'aliases and storage '
                                                                        'shapes are outside this '
                                                                        'context. Independent WP '
                                                                        'covers the stated '
                                                                        'contract.',
                                                            'lib_entry': False,
                                                            'path': 'proof/frama-c/codebase/contexts/crc_enc624j600CalcCrc.c',
                                                            'units': []},
 ('drivers/eth/ksz8851_driver.c', 'ksz8851CalcCrc'): {'coverage': 'Arbitrary initialized bytes in '
                                                                  'one 64-byte array, length '
                                                                  '0..64, and NULL with zero '
                                                                  'length. No target global reads; '
                                                                  'other buffer sizes, aliases and '
                                                                  'storage shapes are outside this '
                                                                  'context. Independent WP covers '
                                                                  'the stated contract.',
                                                      'lib_entry': False,
                                                      'path': 'proof/frama-c/codebase/contexts/crc_ksz8851CalcCrc.c',
                                                      'units': []},
 ('drivers/eth/lan9250_driver.c', 'lan9250CalcCrc'): {'coverage': 'Arbitrary initialized bytes in '
                                                                  'one 64-byte array, length '
                                                                  '0..64, and NULL with zero '
                                                                  'length. No target global reads; '
                                                                  'other buffer sizes, aliases and '
                                                                  'storage shapes are outside this '
                                                                  'context. Independent WP covers '
                                                                  'the stated contract.',
                                                      'lib_entry': False,
                                                      'path': 'proof/frama-c/codebase/contexts/crc_lan9250CalcCrc.c',
                                                      'units': []},
 ('drivers/switch/adin2111_driver.c', 'adin2111CalcCrc'): {'coverage': 'Arbitrary initialized '
                                                                       'bytes in one 64-byte '
                                                                       'array, length 0..64, and '
                                                                       'NULL with zero length. No '
                                                                       'target global reads; other '
                                                                       'buffer sizes, aliases and '
                                                                       'storage shapes are outside '
                                                                       'this context. Independent '
                                                                       'WP covers the stated '
                                                                       'contract.',
                                                           'lib_entry': False,
                                                           'path': 'proof/frama-c/codebase/contexts/crc_adin2111CalcCrc.c',
                                                           'units': []}})

# Real callee bodies needed by Eva for return/output correlations. These are
# deliberately absent from the fresh, modular WP command.
# Reviewed pure CRC leaves with pinned SDK build profiles. No hardware accesses.
for _source, _function in [('drivers/mac/at32f4xx_eth_driver.c', 'at32f4xxEthCalcCrc'), ('drivers/mac/gd32e5xx_eth_driver.c', 'gd32e5xxEthCalcCrc'), ('drivers/mac/gd32f2xx_eth_driver.c', 'gd32f2xxEthCalcCrc'), ('drivers/mac/gd32f3xx_eth_driver.c', 'gd32f3xxEthCalcCrc'), ('drivers/mac/gd32f4xx_eth_driver.c', 'gd32f4xxEthCalcCrc'), ('drivers/mac/mimxrt1020_eth_driver.c', 'mimxrt1020EthCalcCrc'), ('drivers/mac/mimxrt1040_eth_driver.c', 'mimxrt1040EthCalcCrc'), ('drivers/mac/mimxrt1050_eth_driver.c', 'mimxrt1050EthCalcCrc'), ('drivers/mac/mimxrt1060_eth1_driver.c', 'mimxrt1060Eth1CalcCrc'), ('drivers/mac/mimxrt1060_eth2_driver.c', 'mimxrt1060Eth2CalcCrc'), ('drivers/mac/mimxrt1160_eth1_driver.c', 'mimxrt1160Eth1CalcCrc'), ('drivers/mac/mimxrt1160_eth2_driver.c', 'mimxrt1160Eth2CalcCrc'), ('drivers/mac/mimxrt1170_eth1_driver.c', 'mimxrt1170Eth1CalcCrc'), ('drivers/mac/mimxrt1170_eth2_driver.c', 'mimxrt1170Eth2CalcCrc'), ('drivers/mac/mk6x_eth_driver.c', 'mk6xEthCalcCrc'), ('drivers/mac/mkv5x_eth_driver.c', 'mkv5xEthCalcCrc'), ('drivers/mac/stm32f1xx_eth_driver.c', 'stm32f1xxEthCalcCrc'), ('drivers/mac/stm32f2xx_eth_driver.c', 'stm32f2xxEthCalcCrc'), ('drivers/mac/stm32f4xx_eth_driver.c', 'stm32f4xxEthCalcCrc'), ('drivers/mac/stm32f7xx_eth_driver.c', 'stm32f7xxEthCalcCrc'), ('drivers/mac/stm32h5xx_eth_driver.c', 'stm32h5xxEthCalcCrc'), ('drivers/mac/stm32h7rsxx_eth_driver.c', 'stm32h7rsxxEthCalcCrc'), ('drivers/mac/stm32h7xx_eth_driver.c', 'stm32h7xxEthCalcCrc'), ('drivers/mac/stm32n6xx_eth_driver.c', 'stm32n6xxEthCalcCrc'), ('drivers/mac/xmc4400_eth_driver.c', 'xmc4400EthCalcCrc'), ('drivers/mac/xmc4500_eth_driver.c', 'xmc4500EthCalcCrc'), ('drivers/mac/xmc4700_eth_driver.c', 'xmc4700EthCalcCrc'), ('drivers/mac/xmc4800_eth_driver.c', 'xmc4800EthCalcCrc')]:
    EVA_CONTEXTS[(_source, _function)] = {
        'path': 'proof/frama-c/codebase/contexts/crc_' + _function + '.c',
        'units': [], 'lib_entry': False,
        'coverage': 'Arbitrary initialized bytes in one 64-byte array, length 0..64, and NULL/0. No target global reads. Other sizes and storage shapes are outside this context; independent WP uses the complete stated contract.'
    }


# Register-filter contexts: the target-local address ranges remain explicit assumptions.
for _source, _function in [('drivers/mac/mimxrt1020_eth_driver.c', 'mimxrt1020EthUpdateMacAddrFilter'), ('drivers/mac/mimxrt1040_eth_driver.c', 'mimxrt1040EthUpdateMacAddrFilter'), ('drivers/mac/mimxrt1050_eth_driver.c', 'mimxrt1050EthUpdateMacAddrFilter'), ('drivers/mac/mimxrt1060_eth1_driver.c', 'mimxrt1060Eth1UpdateMacAddrFilter'), ('drivers/mac/mimxrt1060_eth2_driver.c', 'mimxrt1060Eth2UpdateMacAddrFilter'), ('drivers/mac/mimxrt1160_eth1_driver.c', 'mimxrt1160Eth1UpdateMacAddrFilter'), ('drivers/mac/mimxrt1160_eth2_driver.c', 'mimxrt1160Eth2UpdateMacAddrFilter'), ('drivers/mac/mimxrt1170_eth1_driver.c', 'mimxrt1170Eth1UpdateMacAddrFilter'), ('drivers/mac/mimxrt1170_eth2_driver.c', 'mimxrt1170Eth2UpdateMacAddrFilter'), ('drivers/mac/mk6x_eth_driver.c', 'mk6xEthUpdateMacAddrFilter'), ('drivers/mac/mkv5x_eth_driver.c', 'mkv5xEthUpdateMacAddrFilter')]:
    EVA_CONTEXTS[(_source, _function)] = {
        'path': 'proof/frama-c/codebase/contexts/filter_' + _function + '.c',
        'units': [], 'lib_entry': False,
        'coverage': 'One static interface with arbitrary initialized MAC-address/filter bytes, other fields initially zero. Free and occupied entries, unicast and multicast addresses are allowed. The separately supplied physical register interval remains an environment assumption; no real peripheral or concurrency semantics.'
    }


EVA_EXTRA_UNITS = {
    ('coap/coap_message.c', 'coapGetPayload'): ['coap/coap_option.c'],
    ('coap/coap_client_request.c', 'coapClientGetPayload'):
        ['coap/coap_message.c', 'coap/coap_option.c'],
    ('coap/coap_client_request.c', 'coapClientGetType'): ['coap/coap_message.c'],
}


EVA_CONTEXTS[('drivers/mac/stm32f4xx_eth_driver.c', 'stm32f4xxEthUpdateMacAddrFilter')] = {
    'path': 'proof/frama-c/codebase/contexts/filter_stm32f4xxEthUpdateMacAddrFilter.c',
    'units': ['core/ethernet.c'],
    'lib_entry': False,
    'coverage': 'One static interface with arbitrary initialized MAC/filter data and both mode flags. Free/occupied, unicast/multicast, promiscuous and accept-all branches are allowed. Actual CRC body and Ethernet constants included. Explicit ordinary-volatile register mapping; not other storage shapes, physical device side effects or concurrency.'
}


EVA_CONTEXTS.update({('drivers/mac/stm32f1xx_eth_driver.c', 'stm32f1xxEthUpdateMacAddrFilter'): {'path': 'proof/frama-c/codebase/contexts/filter_stm32f1xxEthUpdateMacAddrFilter.c',
                                                                             'units': ['core/ethernet.c'],
                                                                             'lib_entry': False,
                                                                             'coverage': 'One '
                                                                                         'static '
                                                                                         'interface '
                                                                                         'with '
                                                                                         'arbitrary '
                                                                                         'initialized '
                                                                                         'MAC/filter '
                                                                                         'data and '
                                                                                         'both '
                                                                                         'mode '
                                                                                         'flags. '
                                                                                         'Free/occupied, '
                                                                                         'unicast/multicast, '
                                                                                         'promiscuous '
                                                                                         'and '
                                                                                         'accept-all '
                                                                                         'branches '
                                                                                         'allowed. '
                                                                                         'Actual '
                                                                                         'CRC body '
                                                                                         'and '
                                                                                         'Ethernet '
                                                                                         'constants '
                                                                                         'included. '
                                                                                         'Ordinary-volatile '
                                                                                         'register '
                                                                                         'mapping '
                                                                                         'is '
                                                                                         'explicit; '
                                                                                         'other '
                                                                                         'storage '
                                                                                         'shapes, '
                                                                                         'physical '
                                                                                         'device '
                                                                                         'side '
                                                                                         'effects '
                                                                                         'and '
                                                                                         'concurrency '
                                                                                         'not '
                                                                                         'covered.'},
 ('drivers/mac/stm32f2xx_eth_driver.c', 'stm32f2xxEthUpdateMacAddrFilter'): {'path': 'proof/frama-c/codebase/contexts/filter_stm32f2xxEthUpdateMacAddrFilter.c',
                                                                             'units': ['core/ethernet.c'],
                                                                             'lib_entry': False,
                                                                             'coverage': 'One '
                                                                                         'static '
                                                                                         'interface '
                                                                                         'with '
                                                                                         'arbitrary '
                                                                                         'initialized '
                                                                                         'MAC/filter '
                                                                                         'data and '
                                                                                         'both '
                                                                                         'mode '
                                                                                         'flags. '
                                                                                         'Free/occupied, '
                                                                                         'unicast/multicast, '
                                                                                         'promiscuous '
                                                                                         'and '
                                                                                         'accept-all '
                                                                                         'branches '
                                                                                         'allowed. '
                                                                                         'Actual '
                                                                                         'CRC body '
                                                                                         'and '
                                                                                         'Ethernet '
                                                                                         'constants '
                                                                                         'included. '
                                                                                         'Ordinary-volatile '
                                                                                         'register '
                                                                                         'mapping '
                                                                                         'is '
                                                                                         'explicit; '
                                                                                         'other '
                                                                                         'storage '
                                                                                         'shapes, '
                                                                                         'physical '
                                                                                         'device '
                                                                                         'side '
                                                                                         'effects '
                                                                                         'and '
                                                                                         'concurrency '
                                                                                         'not '
                                                                                         'covered.'},
 ('drivers/mac/stm32f7xx_eth_driver.c', 'stm32f7xxEthUpdateMacAddrFilter'): {'path': 'proof/frama-c/codebase/contexts/filter_stm32f7xxEthUpdateMacAddrFilter.c',
                                                                             'units': ['core/ethernet.c'],
                                                                             'lib_entry': False,
                                                                             'coverage': 'One '
                                                                                         'static '
                                                                                         'interface '
                                                                                         'with '
                                                                                         'arbitrary '
                                                                                         'initialized '
                                                                                         'MAC/filter '
                                                                                         'data and '
                                                                                         'both '
                                                                                         'mode '
                                                                                         'flags. '
                                                                                         'Free/occupied, '
                                                                                         'unicast/multicast, '
                                                                                         'promiscuous '
                                                                                         'and '
                                                                                         'accept-all '
                                                                                         'branches '
                                                                                         'allowed. '
                                                                                         'Actual '
                                                                                         'CRC body '
                                                                                         'and '
                                                                                         'Ethernet '
                                                                                         'constants '
                                                                                         'included. '
                                                                                         'Ordinary-volatile '
                                                                                         'register '
                                                                                         'mapping '
                                                                                         'is '
                                                                                         'explicit; '
                                                                                         'other '
                                                                                         'storage '
                                                                                         'shapes, '
                                                                                         'physical '
                                                                                         'device '
                                                                                         'side '
                                                                                         'effects '
                                                                                         'and '
                                                                                         'concurrency '
                                                                                         'not '
                                                                                         'covered.'}})


EVA_CONTEXTS.update({('drivers/mac/at32f4xx_eth_driver.c', 'at32f4xxEthUpdateMacAddrFilter'): {'path': 'proof/frama-c/codebase/contexts/filter_at32f4xxEthUpdateMacAddrFilter.c',
                                                                           'units': ['core/ethernet.c'],
                                                                           'lib_entry': False,
                                                                           'coverage': 'One static '
                                                                                       'interface '
                                                                                       'with '
                                                                                       'arbitrary '
                                                                                       'initialized '
                                                                                       'MAC/filter '
                                                                                       'data. '
                                                                                       'Free/occupied '
                                                                                       'and '
                                                                                       'unicast/multicast '
                                                                                       'entries '
                                                                                       'allowed. '
                                                                                       'Actual CRC '
                                                                                       'body and '
                                                                                       'Ethernet '
                                                                                       'constants '
                                                                                       'included. '
                                                                                       'Ordinary-volatile '
                                                                                       'register '
                                                                                       'mapping is '
                                                                                       'explicitly '
                                                                                       'assumed; '
                                                                                       'other '
                                                                                       'storage '
                                                                                       'shapes, '
                                                                                       'physical '
                                                                                       'device '
                                                                                       'side '
                                                                                       'effects '
                                                                                       'and '
                                                                                       'concurrency '
                                                                                       'not '
                                                                                       'covered.'},
 ('drivers/mac/gd32e5xx_eth_driver.c', 'gd32e5xxEthUpdateMacAddrFilter'): {'path': 'proof/frama-c/codebase/contexts/filter_gd32e5xxEthUpdateMacAddrFilter.c',
                                                                           'units': ['core/ethernet.c'],
                                                                           'lib_entry': False,
                                                                           'coverage': 'One static '
                                                                                       'interface '
                                                                                       'with '
                                                                                       'arbitrary '
                                                                                       'initialized '
                                                                                       'MAC/filter '
                                                                                       'data. '
                                                                                       'Free/occupied '
                                                                                       'and '
                                                                                       'unicast/multicast '
                                                                                       'entries '
                                                                                       'allowed. '
                                                                                       'Actual CRC '
                                                                                       'body and '
                                                                                       'Ethernet '
                                                                                       'constants '
                                                                                       'included. '
                                                                                       'Ordinary-volatile '
                                                                                       'register '
                                                                                       'mapping is '
                                                                                       'explicitly '
                                                                                       'assumed; '
                                                                                       'other '
                                                                                       'storage '
                                                                                       'shapes, '
                                                                                       'physical '
                                                                                       'device '
                                                                                       'side '
                                                                                       'effects '
                                                                                       'and '
                                                                                       'concurrency '
                                                                                       'not '
                                                                                       'covered.'},
 ('drivers/mac/gd32f2xx_eth_driver.c', 'gd32f2xxEthUpdateMacAddrFilter'): {'path': 'proof/frama-c/codebase/contexts/filter_gd32f2xxEthUpdateMacAddrFilter.c',
                                                                           'units': ['core/ethernet.c'],
                                                                           'lib_entry': False,
                                                                           'coverage': 'One static '
                                                                                       'interface '
                                                                                       'with '
                                                                                       'arbitrary '
                                                                                       'initialized '
                                                                                       'MAC/filter '
                                                                                       'data. '
                                                                                       'Free/occupied '
                                                                                       'and '
                                                                                       'unicast/multicast '
                                                                                       'entries '
                                                                                       'allowed. '
                                                                                       'Actual CRC '
                                                                                       'body and '
                                                                                       'Ethernet '
                                                                                       'constants '
                                                                                       'included. '
                                                                                       'Ordinary-volatile '
                                                                                       'register '
                                                                                       'mapping is '
                                                                                       'explicitly '
                                                                                       'assumed; '
                                                                                       'other '
                                                                                       'storage '
                                                                                       'shapes, '
                                                                                       'physical '
                                                                                       'device '
                                                                                       'side '
                                                                                       'effects '
                                                                                       'and '
                                                                                       'concurrency '
                                                                                       'not '
                                                                                       'covered.'},
 ('drivers/mac/gd32f3xx_eth_driver.c', 'gd32f3xxEthUpdateMacAddrFilter'): {'path': 'proof/frama-c/codebase/contexts/filter_gd32f3xxEthUpdateMacAddrFilter.c',
                                                                           'units': ['core/ethernet.c'],
                                                                           'lib_entry': False,
                                                                           'coverage': 'One static '
                                                                                       'interface '
                                                                                       'with '
                                                                                       'arbitrary '
                                                                                       'initialized '
                                                                                       'MAC/filter '
                                                                                       'data. '
                                                                                       'Free/occupied '
                                                                                       'and '
                                                                                       'unicast/multicast '
                                                                                       'entries '
                                                                                       'allowed. '
                                                                                       'Actual CRC '
                                                                                       'body and '
                                                                                       'Ethernet '
                                                                                       'constants '
                                                                                       'included. '
                                                                                       'Ordinary-volatile '
                                                                                       'register '
                                                                                       'mapping is '
                                                                                       'explicitly '
                                                                                       'assumed; '
                                                                                       'other '
                                                                                       'storage '
                                                                                       'shapes, '
                                                                                       'physical '
                                                                                       'device '
                                                                                       'side '
                                                                                       'effects '
                                                                                       'and '
                                                                                       'concurrency '
                                                                                       'not '
                                                                                       'covered.'},
 ('drivers/mac/gd32f4xx_eth_driver.c', 'gd32f4xxEthUpdateMacAddrFilter'): {'path': 'proof/frama-c/codebase/contexts/filter_gd32f4xxEthUpdateMacAddrFilter.c',
                                                                           'units': ['core/ethernet.c'],
                                                                           'lib_entry': False,
                                                                           'coverage': 'One static '
                                                                                       'interface '
                                                                                       'with '
                                                                                       'arbitrary '
                                                                                       'initialized '
                                                                                       'MAC/filter '
                                                                                       'data. '
                                                                                       'Free/occupied '
                                                                                       'and '
                                                                                       'unicast/multicast '
                                                                                       'entries '
                                                                                       'allowed. '
                                                                                       'Actual CRC '
                                                                                       'body and '
                                                                                       'Ethernet '
                                                                                       'constants '
                                                                                       'included. '
                                                                                       'Ordinary-volatile '
                                                                                       'register '
                                                                                       'mapping is '
                                                                                       'explicitly '
                                                                                       'assumed; '
                                                                                       'other '
                                                                                       'storage '
                                                                                       'shapes, '
                                                                                       'physical '
                                                                                       'device '
                                                                                       'side '
                                                                                       'effects '
                                                                                       'and '
                                                                                       'concurrency '
                                                                                       'not '
                                                                                       'covered.'},
 ('drivers/mac/stm32h5xx_eth_driver.c', 'stm32h5xxEthUpdateMacAddrFilter'): {'path': 'proof/frama-c/codebase/contexts/filter_stm32h5xxEthUpdateMacAddrFilter.c',
                                                                             'units': ['core/ethernet.c'],
                                                                             'lib_entry': False,
                                                                             'coverage': 'One '
                                                                                         'static '
                                                                                         'interface '
                                                                                         'with '
                                                                                         'arbitrary '
                                                                                         'initialized '
                                                                                         'MAC/filter '
                                                                                         'data and '
                                                                                         'both '
                                                                                         'mode '
                                                                                         'flags. '
                                                                                         'Free/occupied '
                                                                                         'and '
                                                                                         'unicast/multicast '
                                                                                         'entries '
                                                                                         'allowed. '
                                                                                         'Actual '
                                                                                         'CRC body '
                                                                                         'and '
                                                                                         'Ethernet '
                                                                                         'constants '
                                                                                         'included. '
                                                                                         'Ordinary-volatile '
                                                                                         'register '
                                                                                         'mapping '
                                                                                         'is '
                                                                                         'explicitly '
                                                                                         'assumed; '
                                                                                         'other '
                                                                                         'storage '
                                                                                         'shapes, '
                                                                                         'physical '
                                                                                         'device '
                                                                                         'side '
                                                                                         'effects '
                                                                                         'and '
                                                                                         'concurrency '
                                                                                         'not '
                                                                                         'covered.'},
 ('drivers/mac/stm32h7rsxx_eth_driver.c', 'stm32h7rsxxEthUpdateMacAddrFilter'): {'path': 'proof/frama-c/codebase/contexts/filter_stm32h7rsxxEthUpdateMacAddrFilter.c',
                                                                                 'units': ['core/ethernet.c'],
                                                                                 'lib_entry': False,
                                                                                 'coverage': 'One '
                                                                                             'static '
                                                                                             'interface '
                                                                                             'with '
                                                                                             'arbitrary '
                                                                                             'initialized '
                                                                                             'MAC/filter '
                                                                                             'data '
                                                                                             'and '
                                                                                             'both '
                                                                                             'mode '
                                                                                             'flags. '
                                                                                             'Free/occupied '
                                                                                             'and '
                                                                                             'unicast/multicast '
                                                                                             'entries '
                                                                                             'allowed. '
                                                                                             'Actual '
                                                                                             'CRC '
                                                                                             'body '
                                                                                             'and '
                                                                                             'Ethernet '
                                                                                             'constants '
                                                                                             'included. '
                                                                                             'Ordinary-volatile '
                                                                                             'register '
                                                                                             'mapping '
                                                                                             'is '
                                                                                             'explicitly '
                                                                                             'assumed; '
                                                                                             'other '
                                                                                             'storage '
                                                                                             'shapes, '
                                                                                             'physical '
                                                                                             'device '
                                                                                             'side '
                                                                                             'effects '
                                                                                             'and '
                                                                                             'concurrency '
                                                                                             'not '
                                                                                             'covered.'},
 ('drivers/mac/stm32h7xx_eth_driver.c', 'stm32h7xxEthUpdateMacAddrFilter'): {'path': 'proof/frama-c/codebase/contexts/filter_stm32h7xxEthUpdateMacAddrFilter.c',
                                                                             'units': ['core/ethernet.c'],
                                                                             'lib_entry': False,
                                                                             'coverage': 'One '
                                                                                         'static '
                                                                                         'interface '
                                                                                         'with '
                                                                                         'arbitrary '
                                                                                         'initialized '
                                                                                         'MAC/filter '
                                                                                         'data and '
                                                                                         'both '
                                                                                         'mode '
                                                                                         'flags. '
                                                                                         'Free/occupied '
                                                                                         'and '
                                                                                         'unicast/multicast '
                                                                                         'entries '
                                                                                         'allowed. '
                                                                                         'Actual '
                                                                                         'CRC body '
                                                                                         'and '
                                                                                         'Ethernet '
                                                                                         'constants '
                                                                                         'included. '
                                                                                         'Ordinary-volatile '
                                                                                         'register '
                                                                                         'mapping '
                                                                                         'is '
                                                                                         'explicitly '
                                                                                         'assumed; '
                                                                                         'other '
                                                                                         'storage '
                                                                                         'shapes, '
                                                                                         'physical '
                                                                                         'device '
                                                                                         'side '
                                                                                         'effects '
                                                                                         'and '
                                                                                         'concurrency '
                                                                                         'not '
                                                                                         'covered.'},
 ('drivers/mac/stm32n6xx_eth_driver.c', 'stm32n6xxEthUpdateMacAddrFilter'): {'path': 'proof/frama-c/codebase/contexts/filter_stm32n6xxEthUpdateMacAddrFilter.c',
                                                                             'units': ['core/ethernet.c'],
                                                                             'lib_entry': False,
                                                                             'coverage': 'One '
                                                                                         'static '
                                                                                         'interface '
                                                                                         'with '
                                                                                         'arbitrary '
                                                                                         'initialized '
                                                                                         'MAC/filter '
                                                                                         'data and '
                                                                                         'both '
                                                                                         'mode '
                                                                                         'flags. '
                                                                                         'Free/occupied '
                                                                                         'and '
                                                                                         'unicast/multicast '
                                                                                         'entries '
                                                                                         'allowed. '
                                                                                         'Actual '
                                                                                         'CRC body '
                                                                                         'and '
                                                                                         'Ethernet '
                                                                                         'constants '
                                                                                         'included. '
                                                                                         'Ordinary-volatile '
                                                                                         'register '
                                                                                         'mapping '
                                                                                         'is '
                                                                                         'explicitly '
                                                                                         'assumed; '
                                                                                         'other '
                                                                                         'storage '
                                                                                         'shapes, '
                                                                                         'physical '
                                                                                         'device '
                                                                                         'side '
                                                                                         'effects '
                                                                                         'and '
                                                                                         'concurrency '
                                                                                         'not '
                                                                                         'covered.'},
 ('drivers/mac/xmc4400_eth_driver.c', 'xmc4400EthUpdateMacAddrFilter'): {'path': 'proof/frama-c/codebase/contexts/filter_xmc4400EthUpdateMacAddrFilter.c',
                                                                         'units': ['core/ethernet.c'],
                                                                         'lib_entry': False,
                                                                         'coverage': 'One static '
                                                                                     'interface '
                                                                                     'with '
                                                                                     'arbitrary '
                                                                                     'initialized '
                                                                                     'MAC/filter '
                                                                                     'data and '
                                                                                     'both mode '
                                                                                     'flags. '
                                                                                     'Free/occupied '
                                                                                     'and '
                                                                                     'unicast/multicast '
                                                                                     'entries '
                                                                                     'allowed. '
                                                                                     'Actual CRC '
                                                                                     'body and '
                                                                                     'Ethernet '
                                                                                     'constants '
                                                                                     'included. '
                                                                                     'Ordinary-volatile '
                                                                                     'register '
                                                                                     'mapping is '
                                                                                     'explicitly '
                                                                                     'assumed; '
                                                                                     'other '
                                                                                     'storage '
                                                                                     'shapes, '
                                                                                     'physical '
                                                                                     'device side '
                                                                                     'effects and '
                                                                                     'concurrency '
                                                                                     'not '
                                                                                     'covered.'},
 ('drivers/mac/xmc4500_eth_driver.c', 'xmc4500EthUpdateMacAddrFilter'): {'path': 'proof/frama-c/codebase/contexts/filter_xmc4500EthUpdateMacAddrFilter.c',
                                                                         'units': ['core/ethernet.c'],
                                                                         'lib_entry': False,
                                                                         'coverage': 'One static '
                                                                                     'interface '
                                                                                     'with '
                                                                                     'arbitrary '
                                                                                     'initialized '
                                                                                     'MAC/filter '
                                                                                     'data and '
                                                                                     'both mode '
                                                                                     'flags. '
                                                                                     'Free/occupied '
                                                                                     'and '
                                                                                     'unicast/multicast '
                                                                                     'entries '
                                                                                     'allowed. '
                                                                                     'Actual CRC '
                                                                                     'body and '
                                                                                     'Ethernet '
                                                                                     'constants '
                                                                                     'included. '
                                                                                     'Ordinary-volatile '
                                                                                     'register '
                                                                                     'mapping is '
                                                                                     'explicitly '
                                                                                     'assumed; '
                                                                                     'other '
                                                                                     'storage '
                                                                                     'shapes, '
                                                                                     'physical '
                                                                                     'device side '
                                                                                     'effects and '
                                                                                     'concurrency '
                                                                                     'not '
                                                                                     'covered.'},
 ('drivers/mac/xmc4700_eth_driver.c', 'xmc4700EthUpdateMacAddrFilter'): {'path': 'proof/frama-c/codebase/contexts/filter_xmc4700EthUpdateMacAddrFilter.c',
                                                                         'units': ['core/ethernet.c'],
                                                                         'lib_entry': False,
                                                                         'coverage': 'One static '
                                                                                     'interface '
                                                                                     'with '
                                                                                     'arbitrary '
                                                                                     'initialized '
                                                                                     'MAC/filter '
                                                                                     'data and '
                                                                                     'both mode '
                                                                                     'flags. '
                                                                                     'Free/occupied '
                                                                                     'and '
                                                                                     'unicast/multicast '
                                                                                     'entries '
                                                                                     'allowed. '
                                                                                     'Actual CRC '
                                                                                     'body and '
                                                                                     'Ethernet '
                                                                                     'constants '
                                                                                     'included. '
                                                                                     'Ordinary-volatile '
                                                                                     'register '
                                                                                     'mapping is '
                                                                                     'explicitly '
                                                                                     'assumed; '
                                                                                     'other '
                                                                                     'storage '
                                                                                     'shapes, '
                                                                                     'physical '
                                                                                     'device side '
                                                                                     'effects and '
                                                                                     'concurrency '
                                                                                     'not '
                                                                                     'covered.'},
 ('drivers/mac/xmc4800_eth_driver.c', 'xmc4800EthUpdateMacAddrFilter'): {'path': 'proof/frama-c/codebase/contexts/filter_xmc4800EthUpdateMacAddrFilter.c',
                                                                         'units': ['core/ethernet.c'],
                                                                         'lib_entry': False,
                                                                         'coverage': 'One static '
                                                                                     'interface '
                                                                                     'with '
                                                                                     'arbitrary '
                                                                                     'initialized '
                                                                                     'MAC/filter '
                                                                                     'data and '
                                                                                     'both mode '
                                                                                     'flags. '
                                                                                     'Free/occupied '
                                                                                     'and '
                                                                                     'unicast/multicast '
                                                                                     'entries '
                                                                                     'allowed. '
                                                                                     'Actual CRC '
                                                                                     'body and '
                                                                                     'Ethernet '
                                                                                     'constants '
                                                                                     'included. '
                                                                                     'Ordinary-volatile '
                                                                                     'register '
                                                                                     'mapping is '
                                                                                     'explicitly '
                                                                                     'assumed; '
                                                                                     'other '
                                                                                     'storage '
                                                                                     'shapes, '
                                                                                     'physical '
                                                                                     'device side '
                                                                                     'effects and '
                                                                                     'concurrency '
                                                                                     'not '
                                                                                     'covered.'}})


def absolute_address_options(target):
    """Keep absolute-address assumptions explicit and target-local."""
    value = (target or {}).get('absolute_valid_range')
    if value is None:
        return []
    if not target.get('assumed_external_contracts'):
        raise ValueError('Absolute register range requires recorded environment assumptions')
    match = re.fullmatch(r'(0[xX][0-9a-fA-F]+|[0-9]+)-(0[xX][0-9a-fA-F]+|[0-9]+)', value)
    if not match:
        raise ValueError('Invalid absolute register range')
    lo, hi = (int(x, 16 if x.lower().startswith('0x') else 10) for x in match.groups())
    if not 0 <= lo <= hi < 2**64:
        raise ValueError('Absolute register range must be ordered and fit 64 bits')
    return ['-absolute-valid-range', value]


def volatile_transform_options(target):
    """Keep later RTE/Eva/WP stages in the instrumented MMIO project."""
    functions = (target or {}).get('volatile_functions')
    if not functions:
        return []
    if not target.get('assumed_external_contracts'):
        raise ValueError('Volatile instrumentation requires recorded environment assumptions')
    if not isinstance(functions, list) or not all(
            isinstance(name, str) and re.fullmatch(r'[A-Za-z_]\w*', name)
            for name in functions):
        raise ValueError('Expected named functions for volatile instrumentation')
    return ['-volatile', '-volatile-fct', ','.join(functions),
            '-then-last', '-set-project-as-default']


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


def refine_strncmp_zero(text):
    """Expose the length case split only in the narrow-character axiom."""
    start = text.index('/*@ axiomatic StrNCmp {')
    end = text.index('/*@ axiomatic StrChr {', start)
    old = r'  @         || \forall ℤ i; 0 <= i < n ==> s1[i] == s2[i]);'
    new = ('  @         || (strlen(s1) >= n\n'
           r'  @             && \forall ℤ i; 0 <= i < n ==> s1[i] == s2[i]));')
    block = text[start:end]
    if block.count(old) != 1:
        raise ValueError('Expected exactly one unguarded strncmp_zero branch')
    return text[:start] + block.replace(old, new) + text[end:]


def refine_memset_initialization(text):
    """State initialization of the bytes that the C library call writes."""
    anchor = '  @ ensures acsl_c_equiv: memset((char*)s,c,n);\n'
    if text.count(anchor) != 1:
        raise ValueError('Expected exactly one memset value postcondition')
    return text.replace(anchor, anchor +
                        r'  @ ensures initialized_s: \initialized((char*)s + (0..n-1));' + '\n')


def check_local_string_model(standard, local=STRING_MODEL):
    if digest(standard) != STANDARD_STRING_SHA256:
        raise ValueError('Installed string.h differs from the pinned Frama-C 33 model')
    text, n = re.subn(r'/\*@ predicate non_escaping\{L\}[\s\S]*?\*/\n', '', standard.read_text())
    if n != 1:
        raise ValueError('Expected exactly one non_escaping predicate')
    text, n = re.subn(r'^  (?:@ )?requires danglingness[^;]*;\n', '', text, flags=re.M)
    if n != 4 or 'non_escaping' in text:
        raise ValueError('Expected exactly four non_escaping requires clauses')
    if local.read_bytes() != refine_memset_initialization(text).encode():
        raise ValueError('Local string.h must contain only the non_escaping removals and memset initialization guarantee')
    standard_axioms = standard.with_name('__fc_string_axiomatic.h')
    local_axioms = local.with_name('__fc_string_axiomatic.h')
    if digest(standard_axioms) != STANDARD_STRING_AXIOMATIC_SHA256:
        raise ValueError('Installed string axioms differ from the pinned Frama-C 33 model')
    expected = refine_strncmp_zero(standard_axioms.read_text()).encode()
    if local_axioms.read_bytes() != expected:
        raise ValueError('Local string axioms must change only the strncmp_zero length guard')
    return {'kind': 'local-no-non-escaping', 'path': str(local.relative_to(ROOT)),
            'sha256': digest(local), 'standard_sha256': digest(standard),
            'axiomatic': {'path': str(local_axioms.relative_to(ROOT)),
                          'sha256': digest(local_axioms),
                          'standard_sha256': digest(standard_axioms),
                          'change': 'Explicit strlen(s1) >= n guard in strncmp_zero'},
            'assumption': ('String library model with non_escaping predicate and all four uses removed; '
                           'strncmp_zero has an explicit length case split; '
                           'memset guarantees initialization of its written byte range')}



EVA_CONTEXTS[('ipv6/ipv6.c', 'ipv6StringToAddr')] = {
    'path': 'proof/frama-c/codebase/contexts/blocked_ipv6_string.c', 'units': [],
    'lib_entry': False,
    'coverage': 'Separate output and 48-byte initialized input with arbitrary bytes and final NUL. Empty, valid, compressed and invalid strings reachable; longer strings and aliases excluded.'}
EVA_CONTEXTS[('core/net.c', 'netGetDefaultInterface')] = {
    'path': 'proof/frama-c/codebase/contexts/blocked_default_interface.c', 'units': [],
    'lib_entry': False,
    'coverage': 'Two separate initialized context/interface pairs. Null and nonnull default, null/local/default arguments including context == netDefaultContext. Other storage shapes excluded.'}

EVA_CONTEXTS[('core/nic.c', 'nicTick')] = {
    'path': 'proof/frama-c/codebase/contexts/blocked_nic_tick.c',
    'units': ['drivers/loopback/loopback_driver.c'], 'lib_entry': False,
    'coverage': 'Initialized separate interface, configured both false/true, null or real loopback descriptor. All dispatch branches reachable; hardware drivers and other storage layouts excluded.'}

EVA_CONTEXTS[('drivers/eth/enc28j60_driver.c', 'enc28j60SetBit')] = {'path': 'proof/frama-c/codebase/contexts/blocked_spi_bits.c', 'units': ['proof/frama-c/models/spi_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface and explicit assumed SPI descriptor. All uint16 address/mask values; transfer may return any byte. Hardware state values, other software effects, layouts and backends excluded.'}
EVA_CONTEXTS[('drivers/eth/enc28j60_driver.c', 'enc28j60ClearBit')] = {'path': 'proof/frama-c/codebase/contexts/blocked_spi_bits.c', 'units': ['proof/frama-c/models/spi_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface and explicit assumed SPI descriptor. All uint16 address/mask values; transfer may return any byte. Hardware state values, other software effects, layouts and backends excluded.'}

for _getter in ['socketGetLocalAddr', 'socketGetRemoteAddr']:
    EVA_CONTEXTS[('core/socket.c', _getter)] = {
        'path': 'proof/frama-c/codebase/contexts/blocked_socket_getters.c',
        'units': [], 'lib_entry': False,
        'coverage': 'Successful getter paths with separate local socket/address/port storage; arbitrary initialized address bytes and all uint16 ports. Nullable arguments and other storage layouts excluded; independent WP covers the full contracts.'}


# Reviewed optional external-interrupt dispatch contexts.
EVA_CONTEXTS[('drivers/eth/adin1110_driver.c', 'adin1110EnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_adin1110EnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/eth/adin1110_driver.c', 'adin1110DisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_adin1110DisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/eth/adin1111_driver.c', 'adin1111EnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_adin1111EnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/eth/adin1111_driver.c', 'adin1111DisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_adin1111DisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/eth/dm9000_driver.c', 'dm9000EnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_dm9000EnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/eth/dm9000_driver.c', 'dm9000DisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_dm9000DisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/eth/enc28j60_driver.c', 'enc28j60EnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_enc28j60EnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/eth/enc28j60_driver.c', 'enc28j60DisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_enc28j60DisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/eth/enc424j600_driver.c', 'enc424j600EnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_enc424j600EnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/eth/enc424j600_driver.c', 'enc424j600DisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_enc424j600DisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/eth/enc624j600_driver.c', 'enc624j600EnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_enc624j600EnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/eth/enc624j600_driver.c', 'enc624j600DisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_enc624j600DisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/eth/ksz8851_driver.c', 'ksz8851EnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_ksz8851EnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/eth/ksz8851_driver.c', 'ksz8851DisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_ksz8851DisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/eth/lan8650_driver.c', 'lan8650EnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_lan8650EnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/eth/lan8650_driver.c', 'lan8650DisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_lan8650DisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/eth/lan8651_driver.c', 'lan8651EnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_lan8651EnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/eth/lan8651_driver.c', 'lan8651DisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_lan8651DisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/eth/lan9250_driver.c', 'lan9250EnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_lan9250EnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/eth/lan9250_driver.c', 'lan9250DisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_lan9250DisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/eth/ncn26010_driver.c', 'ncn26010EnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_ncn26010EnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/eth/ncn26010_driver.c', 'ncn26010DisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_ncn26010DisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/eth/ncv7410_driver.c', 'ncv7410EnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_ncv7410EnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/eth/ncv7410_driver.c', 'ncv7410DisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_ncv7410DisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/eth/w3150a_driver.c', 'w3150aEnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_w3150aEnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/eth/w3150a_driver.c', 'w3150aDisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_w3150aDisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/eth/w5100_driver.c', 'w5100EnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_w5100EnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/eth/w5100_driver.c', 'w5100DisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_w5100DisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/eth/w5100s_driver.c', 'w5100sEnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_w5100sEnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/eth/w5100s_driver.c', 'w5100sDisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_w5100sDisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/eth/w5200_driver.c', 'w5200EnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_w5200EnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/eth/w5200_driver.c', 'w5200DisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_w5200DisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/eth/w5500_driver.c', 'w5500EnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_w5500EnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/eth/w5500_driver.c', 'w5500DisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_w5500DisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/eth/w6100_driver.c', 'w6100EnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_w6100EnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/eth/w6100_driver.c', 'w6100DisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_w6100DisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/adin1100_driver.c', 'adin1100EnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_adin1100EnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/adin1100_driver.c', 'adin1100DisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_adin1100DisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/adin1101_driver.c', 'adin1101EnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_adin1101EnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/adin1101_driver.c', 'adin1101DisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_adin1101DisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/adin1200_driver.c', 'adin1200EnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_adin1200EnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/adin1200_driver.c', 'adin1200DisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_adin1200DisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/adin1300_driver.c', 'adin1300EnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_adin1300EnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/adin1300_driver.c', 'adin1300DisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_adin1300DisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/ar8031_driver.c', 'ar8031EnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_ar8031EnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/ar8031_driver.c', 'ar8031DisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_ar8031DisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/ar8035_driver.c', 'ar8035EnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_ar8035EnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/ar8035_driver.c', 'ar8035DisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_ar8035DisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/dm9161_driver.c', 'dm9161EnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_dm9161EnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/dm9161_driver.c', 'dm9161DisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_dm9161DisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/dm9162_driver.c', 'dm9162EnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_dm9162EnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/dm9162_driver.c', 'dm9162DisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_dm9162DisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/dp83620_driver.c', 'dp83620EnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_dp83620EnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/dp83620_driver.c', 'dp83620DisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_dp83620DisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/dp83630_driver.c', 'dp83630EnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_dp83630EnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/dp83630_driver.c', 'dp83630DisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_dp83630DisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/dp83640_driver.c', 'dp83640EnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_dp83640EnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/dp83640_driver.c', 'dp83640DisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_dp83640DisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/dp83822_driver.c', 'dp83822EnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_dp83822EnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/dp83822_driver.c', 'dp83822DisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_dp83822DisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/dp83825_driver.c', 'dp83825EnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_dp83825EnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/dp83825_driver.c', 'dp83825DisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_dp83825DisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/dp83826_driver.c', 'dp83826EnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_dp83826EnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/dp83826_driver.c', 'dp83826DisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_dp83826DisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/dp83848_driver.c', 'dp83848EnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_dp83848EnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/dp83848_driver.c', 'dp83848DisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_dp83848DisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/dp83865_driver.c', 'dp83865EnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_dp83865EnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/dp83865_driver.c', 'dp83865DisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_dp83865DisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/dp83867_driver.c', 'dp83867EnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_dp83867EnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/dp83867_driver.c', 'dp83867DisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_dp83867DisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/dp83869_driver.c', 'dp83869EnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_dp83869EnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/dp83869_driver.c', 'dp83869DisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_dp83869DisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/dp83tc811_driver.c', 'dp83tc811EnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_dp83tc811EnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/dp83tc811_driver.c', 'dp83tc811DisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_dp83tc811DisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/dp83tc812_driver.c', 'dp83tc812EnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_dp83tc812EnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/dp83tc812_driver.c', 'dp83tc812DisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_dp83tc812DisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/dp83td510_driver.c', 'dp83td510EnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_dp83td510EnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/dp83td510_driver.c', 'dp83td510DisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_dp83td510DisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/dp83tg720_driver.c', 'dp83tg720EnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_dp83tg720EnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/dp83tg720_driver.c', 'dp83tg720DisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_dp83tg720DisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/ksz8031_driver.c', 'ksz8031EnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_ksz8031EnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/ksz8031_driver.c', 'ksz8031DisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_ksz8031DisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/ksz8041_driver.c', 'ksz8041EnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_ksz8041EnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/ksz8041_driver.c', 'ksz8041DisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_ksz8041DisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/ksz8051_driver.c', 'ksz8051EnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_ksz8051EnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/ksz8051_driver.c', 'ksz8051DisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_ksz8051DisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/ksz8061_driver.c', 'ksz8061EnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_ksz8061EnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/ksz8061_driver.c', 'ksz8061DisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_ksz8061DisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/ksz8081_driver.c', 'ksz8081EnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_ksz8081EnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/ksz8081_driver.c', 'ksz8081DisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_ksz8081DisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/ksz8091_driver.c', 'ksz8091EnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_ksz8091EnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/ksz8091_driver.c', 'ksz8091DisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_ksz8091DisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/ksz8721_driver.c', 'ksz8721EnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_ksz8721EnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/ksz8721_driver.c', 'ksz8721DisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_ksz8721DisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/ksz9031_driver.c', 'ksz9031EnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_ksz9031EnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/ksz9031_driver.c', 'ksz9031DisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_ksz9031DisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/ksz9131_driver.c', 'ksz9131EnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_ksz9131EnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/ksz9131_driver.c', 'ksz9131DisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_ksz9131DisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/lan8670_driver.c', 'lan8670EnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_lan8670EnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/lan8670_driver.c', 'lan8670DisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_lan8670DisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/lan8671_driver.c', 'lan8671EnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_lan8671EnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/lan8671_driver.c', 'lan8671DisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_lan8671DisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/lan8672_driver.c', 'lan8672EnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_lan8672EnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/lan8672_driver.c', 'lan8672DisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_lan8672DisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/lan8700_driver.c', 'lan8700EnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_lan8700EnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/lan8700_driver.c', 'lan8700DisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_lan8700DisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/lan8710_driver.c', 'lan8710EnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_lan8710EnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/lan8710_driver.c', 'lan8710DisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_lan8710DisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/lan8720_driver.c', 'lan8720EnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_lan8720EnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/lan8720_driver.c', 'lan8720DisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_lan8720DisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/lan8740_driver.c', 'lan8740EnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_lan8740EnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/lan8740_driver.c', 'lan8740DisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_lan8740DisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/lan8741_driver.c', 'lan8741EnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_lan8741EnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/lan8741_driver.c', 'lan8741DisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_lan8741DisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/lan8742_driver.c', 'lan8742EnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_lan8742EnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/lan8742_driver.c', 'lan8742DisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_lan8742DisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/lan8770_driver.c', 'lan8770EnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_lan8770EnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/lan8770_driver.c', 'lan8770DisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_lan8770DisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/lan8830_driver.c', 'lan8830EnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_lan8830EnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/lan8830_driver.c', 'lan8830DisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_lan8830DisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/lan8831_driver.c', 'lan8831EnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_lan8831EnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/lan8831_driver.c', 'lan8831DisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_lan8831DisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/lan8840_driver.c', 'lan8840EnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_lan8840EnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/lan8840_driver.c', 'lan8840DisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_lan8840DisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/lan8841_driver.c', 'lan8841EnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_lan8841EnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/lan8841_driver.c', 'lan8841DisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_lan8841DisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/ncn26000_driver.c', 'ncn26000EnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_ncn26000EnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/ncn26000_driver.c', 'ncn26000DisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_ncn26000DisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/rtl8201_driver.c', 'rtl8201EnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_rtl8201EnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/rtl8201_driver.c', 'rtl8201DisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_rtl8201DisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/rtl8211e_driver.c', 'rtl8211eEnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_rtl8211eEnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/rtl8211e_driver.c', 'rtl8211eDisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_rtl8211eDisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/rtl8211f_driver.c', 'rtl8211fEnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_rtl8211fEnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/rtl8211f_driver.c', 'rtl8211fDisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_rtl8211fDisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/tja1100_driver.c', 'tja1100EnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_tja1100EnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/tja1100_driver.c', 'tja1100DisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_tja1100DisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/tja1101_driver.c', 'tja1101EnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_tja1101EnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/tja1101_driver.c', 'tja1101DisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_tja1101DisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/tja1102_driver.c', 'tja1102EnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_tja1102EnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/tja1102_driver.c', 'tja1102DisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_tja1102DisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/tja1103_driver.c', 'tja1103EnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_tja1103EnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/phy/tja1103_driver.c', 'tja1103DisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_tja1103DisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/switch/adin2111_driver.c', 'adin2111EnableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_adin2111EnableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('drivers/switch/adin2111_driver.c', 'adin2111DisableIrq')] = {'path': 'proof/frama-c/codebase/contexts/shared_irq_adin2111DisableIrq.c', 'units': ['proof/frama-c/models/ext_int_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; null or actual proof-only ExtIntDriver descriptor, so both dispatch branches remain reachable. Callback effects explicitly assumed device-only; hardware implementation, other layouts and concurrency excluded.'}
EVA_CONTEXTS[('core/socket.c', 'socketBind')] = {'path': 'proof/frama-c/codebase/contexts/shared_socket_bind.c', 'units': [], 'lib_entry': False, 'coverage': 'Separate initialized socket and input; arbitrary initialized address representations, all uint16 ports, socket types 0..6. Includes null-argument errors and exact self-copy or disjoint input. Other heap layouts and type values excluded.'}


EVA_CONTEXTS[('mqtt_sn/mqtt_sn_message.c', 'mqttSnFormatWillTopic')] = {
    'path': 'proof/frama-c/codebase/contexts/mqtt_willtopic.c',
    'units': [], 'lib_entry': False,
    'coverage': 'Separate local message and topic storage; initially uninitialized output, all flag bytes, arbitrary initialized topic bytes with a final NUL. Covers topic lengths 0..MQTT_SN_MAX_MSG_SIZE-sizeof(MqttSnWillTopic)-sizeof(MqttSnExtHeader), including both header formats. Other heaps and empty-topic aliases are excluded.'}


# Explicit MMIO access models in the concrete PHY backend experiments.
EVA_EXTRA_UNITS[('drivers/mac/stm32f4xx_eth_driver.c', 'stm32f4xxEthReadPhyReg')] = ['proof/frama-c/models/mmio32_eva.c']
EVA_EXTRA_UNITS[('drivers/mac/at32f4xx_eth_driver.c', 'at32f4xxEthReadPhyReg')] = ['proof/frama-c/models/mmio32_eva.c']

# Union/bitfield MQTT contexts.
EVA_CONTEXTS.update({('mqtt_sn/mqtt_sn_message.c', 'mqttSnFormatConnect'): {'path': 'proof/frama-c/codebase/contexts/union_mqttSnFormatConnect.c', 'units': [], 'lib_entry': False, 'coverage': 'Separate local arrays; arbitrary initialized input bytes and flag values, initialized message bounds, uninitialized outputs. Feature profile and finite storage recorded; arbitrary heaps and aliases excluded.'}, ('mqtt_sn/mqtt_sn_message.c', 'mqttSnFormatWillTopicUpd'): {'path': 'proof/frama-c/codebase/contexts/union_mqttSnFormatWillTopicUpd.c', 'units': [], 'lib_entry': False, 'coverage': 'Separate local arrays; arbitrary initialized input bytes and flag values, initialized message bounds, uninitialized outputs. Feature profile and finite storage recorded; arbitrary heaps and aliases excluded.'}, ('mqtt_sn/mqtt_sn_message.c', 'mqttSnFormatSubscribe'): {'path': 'proof/frama-c/codebase/contexts/union_mqttSnFormatSubscribe.c', 'units': [], 'lib_entry': False, 'coverage': 'Separate local arrays; arbitrary initialized input bytes and flag values, initialized message bounds, uninitialized outputs. Feature profile and finite storage recorded; arbitrary heaps and aliases excluded.'}, ('mqtt_sn/mqtt_sn_message.c', 'mqttSnFormatUnsubscribe'): {'path': 'proof/frama-c/codebase/contexts/union_mqttSnFormatUnsubscribe.c', 'units': [], 'lib_entry': False, 'coverage': 'Separate local arrays; arbitrary initialized input bytes and flag values, initialized message bounds, uninitialized outputs. Feature profile and finite storage recorded; arbitrary heaps and aliases excluded.'}, ('mqtt_sn/mqtt_sn_message.c', 'mqttSnFormatPublish'): {'path': 'proof/frama-c/codebase/contexts/union_mqttSnFormatPublish.c', 'units': [], 'lib_entry': False, 'coverage': 'Separate local arrays; arbitrary initialized input bytes and flag values, initialized message bounds, uninitialized outputs. Feature profile and finite storage recorded; arbitrary heaps and aliases excluded.'}, ('mqtt_sn/mqtt_sn_message.c', 'mqttSnParsePublish'): {'path': 'proof/frama-c/codebase/contexts/union_mqttSnParsePublish.c', 'units': [], 'lib_entry': False, 'coverage': 'One message with arbitrary initialized bytes, position zero and every message length 0..MQTT_SN_MAX_MSG_SIZE; separate initially uninitialized outputs. Nonzero positions, other allocations and aliases excluded.'}, ('mqtt_sn/mqtt_sn_message.c', 'mqttSnParseSubAck'): {'path': 'proof/frama-c/codebase/contexts/union_mqttSnParseSubAck.c', 'units': [], 'lib_entry': False, 'coverage': 'One message with arbitrary initialized bytes, position zero and every message length 0..MQTT_SN_MAX_MSG_SIZE; separate initially uninitialized outputs. Nonzero positions, other allocations and aliases excluded.'}, ('mqtt_sn/mqtt_sn_client.c', 'mqttSnClientSetWillMessage'): {'path': 'proof/frama-c/codebase/contexts/union_mqttSnClientSetWillMessage.c', 'units': [], 'lib_entry': False, 'coverage': 'Separate local arrays; arbitrary initialized input bytes and flag values, initialized message bounds, uninitialized outputs. Feature profile and finite storage recorded; arbitrary heaps and aliases excluded.'}})

def add_arguments(parser):
    parser.add_argument('--string-model', choices=['standard', 'local-no-non-escaping'],
                        default='local-no-non-escaping')
    parser.add_argument('--eva-before-wp', action=argparse.BooleanOptionalAction, default=True)
    parser.add_argument('--prover-jobs', type=int, default=1)
    parser.add_argument('--eva-timeout', type=int, default=10,
                        help='wall-clock seconds per Eva entry context')
    parser.add_argument('--context-wp-timeout', type=int, default=15,
                        help='wall-clock seconds for an additional context-scoped WP attempt')
    parser.add_argument('--context-wp-strategy', choices=['SMT', 'Memory'],
                        help='optional built-in strategy for the combined attempt; default is the prover portfolio')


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
    # Declaration qualifiers/macros can precede void (notably __weak_func).
    # Match the return type at the end of the prefix so void * still returns
    # a value. Keep qualifiers in the wrapper's declaration unchanged.
    returns_void = re.search(r'\bvoid\s*$', head) is not None
    statement = call + ';' if returns_void else 'return ' + call + ';'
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


def eva_context_precision_options(context):
    """Frama-C 33 context-local partitions; retain all input and return cases."""
    if not context:
        return []
    options = []
    splits = context.get('split_return', {})
    if not isinstance(splits, dict):
        raise ValueError('split_return must map function names to return splits')
    for function, mode in sorted(splits.items()):
        if not isinstance(function, str) or not re.fullmatch(r'[A-Za-z_]\w*', function):
            raise ValueError('Invalid split-return function name')
        if not isinstance(mode, str) or not re.fullmatch(r'full|auto|-?\d+', mode):
            raise ValueError('Invalid split-return mode')
        options += ['-eva-split-return-function', function + ':' + mode]
    if 'partition_history' in context:
        history = context['partition_history']
        if type(history) is not int or history < 0:
            raise ValueError('partition_history must be a nonnegative integer')
        options += ['-eva-partition-history', str(history)]
    if 'interprocedural_history' in context:
        if type(context['interprocedural_history']) is not bool:
            raise ValueError('interprocedural_history must be boolean')
        options += ['-eva-interprocedural-history' if context['interprocedural_history']
                    else '-eva-no-interprocedural-history']
    return options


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
        additions = [unit for unit in result['extra_units'] if unit not in base]
        # All C units must be parsed before a project-transforming phase.
        insertion = base.index('-volatile') if '-volatile' in base else len(base)
        base[insertion:insertion] = additions
        targets = command[command.index('-rte-initialized') + 1]
        eva = base + ['-main', entry,
                      '-lib-entry' if not context or context.get('lib_entry', True) else '-no-lib-entry',
                      '-then', '-warn-invalid-pointer',
                      '-rte', '-rte-select', name, '-rte-initialized', targets,
                      '-then', '-no-rte', '-eva', '-eva-precision', '4',
                      '-eva-no-skip-stdlib-specs', '-eva-no-remove-redundant-alarms',
                      '-eva-context-depth', '1', '-eva-context-width', '1',
                      *eva_context_precision_options(context),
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
    # A timeout can occur during serialization, after the CSV has been exported.
    # Keep that partial file for diagnosis, but never offer it as a WP input.
    if result['status'] != 'completed' and (folder / 'eva.sav').exists():
        (folder / 'eva.sav').replace(folder / 'eva-incomplete.sav')
        result['incomplete_snapshot'] = 'eva-incomplete.sav'
    (folder / 'result.json').write_text(json.dumps(result, indent=2) + '\n')
    return result


def scan_log(path, warnings=(), name=None, chunk_size=65536):
    """Find warning strings and the first target end state with bounded memory.

    Eva may print hundreds of MB of abstract states. Keep only a chunk, enough
    overlap to recognize split markers, and the short prefix after the first
    end-state heading. Never truncate the saved log or ignore its late warnings.
    """
    if chunk_size < 1:
        raise ValueError('Log chunk size must be positive')
    marker = f'Values at end of function {name}:' if name is not None else None
    nonreturn = 'NON TERMINATING FUNCTION'
    overlap = max([len(w) for w in warnings] + [len(marker) if marker else 0, 1]) - 1
    tail, prefix, found = '', '', set()
    seen_state = False
    with path.open(errors='replace') as stream:
        while chunk := stream.read(chunk_size):
            window = tail + chunk
            found.update(w for w in warnings if w in window)
            if seen_state:
                # Only consume new text, not the overlap from the last chunk.
                if len(prefix) < len(nonreturn):
                    rest = chunk if prefix else chunk.lstrip()
                    prefix += rest[:len(nonreturn) - len(prefix)]
            elif marker is not None and (index := window.find(marker)) >= 0:
                seen_state = True
                prefix = window[index + len(marker):].lstrip()[:len(nonreturn)]
            tail = window[-overlap:] if overlap else ''
    return ([w for w in warnings if w in found],
            seen_state and not prefix.startswith(nonreturn))


def eva_has_return_state(log, name):
    """An end-state heading alone also appears for nonreturning/bottom states."""
    marker = f'Values at end of function {name}:'
    if marker not in log:
        return False
    state = log.split(marker, 1)[1].lstrip()
    return not state.startswith('NON TERMINATING FUNCTION')


def eva_preflight_blockers(result, name, folder):
    """Triage analysis/environment failures before spending time in WP.

    Ordinary Unknown RTE assertions remain eligible for WP: they may only reflect
    Eva imprecision. This is a scheduling gate, never a proof acceptance rule.
    Missing end states need investigation (they can also mean nontermination).
    """
    reasons = []
    if result.get('status') != 'completed':
        reasons.append('eva_status:' + result.get('status', 'missing'))
    for filename in ('eva.sav', 'report.csv', 'proof.log'):
        if not (folder / filename).is_file():
            reasons.append('missing_eva_artifact:' + filename)
    warnings, reachable = (scan_log(folder / 'proof.log', BLOCKING_WARNINGS, name)
                           if (folder / 'proof.log').is_file() else ([], False))
    reasons.extend('eva_warning:' + warning for warning in warnings)
    if result.get('status') == 'completed' and not reachable:
        reasons.append('target_end_state_not_observed')
    return reasons


def context_wp(command, name, folder, args, env, run_process, blockers, check_report):
    """Never promote this additional attempt to a full-contract certificate."""
    result = {'status': 'unavailable', 'scope': 'generated-entry-context',
              'full_contract_certificate': False}
    if not getattr(args, 'eva_before_wp', True):
        result['status'] = 'disabled'
        return result
    eva_record = folder / 'result.json'
    if eva_record.exists():
        saved = json.loads(eva_record.read_text())
        if saved.get('status') != 'completed':
            result['reason'] = 'Eva did not complete successfully: ' + saved.get('status', 'missing')
            return result
    if not (folder / 'eva.sav').exists():
        return result
    out = folder / 'combined'; out.mkdir(exist_ok=True)
    for filename in ('report.json', 'properties.csv', 'result.json'):
        (out / filename).unlink(missing_ok=True)
    wp = command[command.index('-then') + 1:]
    wp = [x for x in wp if x != '-wp-rte']
    i = wp.index('-wp-strategy'); del wp[i:i+2]
    strategy = getattr(args, 'context_wp_strategy', None)
    if getattr(args, 'diagnostic_qed', False):
        strategy = None
    if strategy:
        wp += ['-wp-strategy', strategy]
        result['strategy'] = strategy
    provers = ('qed' if getattr(args, 'diagnostic_qed', False) else
               'tip,alt-ergo,z3,cvc5' if strategy else 'qed,alt-ergo,z3,cvc5')
    for option, value in [('-wp-prover', provers),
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
            _, reachable = scan_log(folder / 'proof.log', name=name)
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


def run_process(cmd, root, env, log, limit, fail_fast=False, *, stop_on_model_warning=True):
    """Bound our own process group; diagnostic continuation does not accept warnings."""
    with log.open('w') as stream:
        launch = (['prlimit', '--as=1610612736', '--', *cmd]
                  if Path(cmd[0]).name == 'frama-c' else cmd)
        proc = subprocess.Popen(launch, cwd=root, env=env, stdout=stream,
                                stderr=subprocess.STDOUT, start_new_session=True)
        deadline = time.monotonic() + limit
        blocked, timed_out = [], False
        try:
            while proc.poll() is None:
                if stop_on_model_warning and (fail_fast or '-wp' in cmd):
                    blocked, _ = scan_log(log, ANALYSIS_BLOCKERS)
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


# Shared blocker follow-up: byte parsers and switch SPI leaf contexts.
EVA_CONTEXTS[('core/ethernet.c', 'macStringToAddr')] = {'path': 'proof/frama-c/codebase/contexts/shared_macStringToAddr.c', 'units': [], 'lib_entry': False, 'coverage': 'Separate initially uninitialized output and 40 initialized input bytes with arbitrary contents and final NUL. Valid, invalid and empty strings reachable; longer strings and aliases excluded.'}
EVA_CONTEXTS[('core/ethernet.c', 'eui64StringToAddr')] = {'path': 'proof/frama-c/codebase/contexts/shared_eui64StringToAddr.c', 'units': [], 'lib_entry': False, 'coverage': 'Separate initially uninitialized output and 40 initialized input bytes with arbitrary contents and final NUL. Valid, invalid and empty strings reachable; longer strings and aliases excluded.'}
EVA_CONTEXTS[('drivers/switch/ksz8563_driver.c', 'ksz8563ReadSwitchReg8')] = {'path': 'proof/frama-c/codebase/contexts/shared_ksz8563ReadSwitchReg8.c', 'units': ['proof/frama-c/models/spi_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'One initialized local interface with null or named assumed SPI descriptor, arbitrary uint16 address and all data values. Transfers can return every byte. Board effects, concurrency and other layouts excluded.'}
EVA_CONTEXTS[('drivers/switch/ksz8563_driver.c', 'ksz8563WriteSwitchReg8')] = {'path': 'proof/frama-c/codebase/contexts/shared_ksz8563WriteSwitchReg8.c', 'units': ['proof/frama-c/models/spi_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'One initialized local interface with null or named assumed SPI descriptor, arbitrary uint16 address and all data values. Transfers can return every byte. Board effects, concurrency and other layouts excluded.'}
EVA_CONTEXTS[('drivers/switch/ksz8563_driver.c', 'ksz8563ReadSwitchReg16')] = {'path': 'proof/frama-c/codebase/contexts/shared_ksz8563ReadSwitchReg16.c', 'units': ['proof/frama-c/models/spi_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'One initialized local interface with null or named assumed SPI descriptor, arbitrary uint16 address and all data values. Transfers can return every byte. Board effects, concurrency and other layouts excluded.'}
EVA_CONTEXTS[('drivers/switch/ksz8563_driver.c', 'ksz8563WriteSwitchReg16')] = {'path': 'proof/frama-c/codebase/contexts/shared_ksz8563WriteSwitchReg16.c', 'units': ['proof/frama-c/models/spi_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'One initialized local interface with null or named assumed SPI descriptor, arbitrary uint16 address and all data values. Transfers can return every byte. Board effects, concurrency and other layouts excluded.'}
EVA_CONTEXTS[('drivers/switch/ksz8563_driver.c', 'ksz8563ReadSwitchReg32')] = {'path': 'proof/frama-c/codebase/contexts/shared_ksz8563ReadSwitchReg32.c', 'units': ['proof/frama-c/models/spi_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'One initialized local interface with null or named assumed SPI descriptor, arbitrary uint16 address and all data values. Transfers can return every byte. Board effects, concurrency and other layouts excluded.'}
EVA_CONTEXTS[('drivers/switch/ksz8563_driver.c', 'ksz8563WriteSwitchReg32')] = {'path': 'proof/frama-c/codebase/contexts/shared_ksz8563WriteSwitchReg32.c', 'units': ['proof/frama-c/models/spi_callbacks_eva.c'], 'lib_entry': False, 'coverage': 'One initialized local interface with null or named assumed SPI descriptor, arbitrary uint16 address and all data values. Transfers can return every byte. Board effects, concurrency and other layouts excluded.'}

# Union/bitfield switch contexts.
EVA_CONTEXTS.update({('drivers/switch/ksz8463_driver.c', 'ksz8463AddStaticFdbEntry'): {'path': 'proof/frama-c/codebase/contexts/union_ksz8463AddStaticFdbEntry.c', 'units': ['proof/frama-c/models/spi_callbacks_eva.c', 'proof/frama-c/models/switch_bus_eva.c'], 'lib_entry': False, 'coverage': 'Separate local initialized interface and entry storage; getter output starts uninitialized. All register bytes/words and both SPI/null choices retained (null SPI returns zero/no-op as in production). Every in-range table index and one out-of-range index; arbitrary initialized input entry bytes. Assumed callbacks preserve ordinary memory; hardware progress, other heaps, aliases, DMA and ISR excluded.'}, ('drivers/switch/ksz8463_driver.c', 'ksz8463GetDynamicFdbEntry'): {'path': 'proof/frama-c/codebase/contexts/union_ksz8463GetDynamicFdbEntry.c', 'units': ['proof/frama-c/models/spi_callbacks_eva.c', 'proof/frama-c/models/switch_bus_eva.c'], 'lib_entry': False, 'coverage': 'Separate local initialized interface and entry storage; getter output starts uninitialized. All register bytes/words and both SPI/null choices retained (null SPI returns zero/no-op as in production). Every in-range table index and one out-of-range index; arbitrary initialized input entry bytes. Assumed callbacks preserve ordinary memory; hardware progress, other heaps, aliases, DMA and ISR excluded.'}, ('drivers/switch/ksz8463_driver.c', 'ksz8463GetStaticFdbEntry'): {'path': 'proof/frama-c/codebase/contexts/union_ksz8463GetStaticFdbEntry.c', 'units': ['proof/frama-c/models/spi_callbacks_eva.c', 'proof/frama-c/models/switch_bus_eva.c'], 'lib_entry': False, 'coverage': 'Separate local initialized interface and entry storage; getter output starts uninitialized. All register bytes/words and both SPI/null choices retained (null SPI returns zero/no-op as in production). Every in-range table index and one out-of-range index; arbitrary initialized input entry bytes. Assumed callbacks preserve ordinary memory; hardware progress, other heaps, aliases, DMA and ISR excluded.'}, ('drivers/switch/ksz8463_driver.c', 'ksz8463ReadSwitchReg'): {'path': 'proof/frama-c/codebase/contexts/union_ksz8463ReadSwitchReg.c', 'units': ['proof/frama-c/models/spi_callbacks_eva.c', 'proof/frama-c/models/switch_bus_eva.c'], 'lib_entry': False, 'coverage': 'Separate local initialized interface and entry storage; getter output starts uninitialized. All register bytes/words and both SPI/null choices retained (null SPI returns zero/no-op as in production). Every in-range table index and one out-of-range index; arbitrary initialized input entry bytes. Assumed callbacks preserve ordinary memory; hardware progress, other heaps, aliases, DMA and ISR excluded.'}, ('drivers/switch/ksz8463_driver.c', 'ksz8463WriteSwitchReg'): {'path': 'proof/frama-c/codebase/contexts/union_ksz8463WriteSwitchReg.c', 'units': ['proof/frama-c/models/spi_callbacks_eva.c', 'proof/frama-c/models/switch_bus_eva.c'], 'lib_entry': False, 'coverage': 'Separate local initialized interface and entry storage; getter output starts uninitialized. All register bytes/words and both SPI/null choices retained (null SPI returns zero/no-op as in production). Every in-range table index and one out-of-range index; arbitrary initialized input entry bytes. Assumed callbacks preserve ordinary memory; hardware progress, other heaps, aliases, DMA and ISR excluded.'}, ('drivers/switch/ksz8775_driver.c', 'ksz8775AddStaticFdbEntry'): {'path': 'proof/frama-c/codebase/contexts/union_ksz8775AddStaticFdbEntry.c', 'units': ['proof/frama-c/models/spi_callbacks_eva.c', 'proof/frama-c/models/switch_bus_eva.c'], 'lib_entry': False, 'coverage': 'Separate local initialized interface and entry storage; getter output starts uninitialized. All register bytes/words and both SPI/null choices retained (null SPI returns zero/no-op as in production). Every in-range table index and one out-of-range index; arbitrary initialized input entry bytes. Assumed callbacks preserve ordinary memory; hardware progress, other heaps, aliases, DMA and ISR excluded.'}, ('drivers/switch/ksz8775_driver.c', 'ksz8775DeleteStaticFdbEntry'): {'path': 'proof/frama-c/codebase/contexts/union_ksz8775DeleteStaticFdbEntry.c', 'units': ['proof/frama-c/models/spi_callbacks_eva.c', 'proof/frama-c/models/switch_bus_eva.c'], 'lib_entry': False, 'coverage': 'Separate local initialized interface and entry storage; getter output starts uninitialized. All register bytes/words and both SPI/null choices retained (null SPI returns zero/no-op as in production). Every in-range table index and one out-of-range index; arbitrary initialized input entry bytes. Assumed callbacks preserve ordinary memory; hardware progress, other heaps, aliases, DMA and ISR excluded.'}, ('drivers/switch/ksz8775_driver.c', 'ksz8775GetDynamicFdbEntry'): {'path': 'proof/frama-c/codebase/contexts/union_ksz8775GetDynamicFdbEntry.c', 'units': ['proof/frama-c/models/spi_callbacks_eva.c', 'proof/frama-c/models/switch_bus_eva.c'], 'lib_entry': False, 'coverage': 'Separate local initialized interface and entry storage; getter output starts uninitialized. All register bytes/words and both SPI/null choices retained (null SPI returns zero/no-op as in production). Every in-range table index and one out-of-range index; arbitrary initialized input entry bytes. Assumed callbacks preserve ordinary memory; hardware progress, other heaps, aliases, DMA and ISR excluded.'}, ('drivers/switch/ksz8775_driver.c', 'ksz8775GetStaticFdbEntry'): {'path': 'proof/frama-c/codebase/contexts/union_ksz8775GetStaticFdbEntry.c', 'units': ['proof/frama-c/models/spi_callbacks_eva.c', 'proof/frama-c/models/switch_bus_eva.c'], 'lib_entry': False, 'coverage': 'Separate local initialized interface and entry storage; getter output starts uninitialized. All register bytes/words and both SPI/null choices retained (null SPI returns zero/no-op as in production). Every in-range table index and one out-of-range index; arbitrary initialized input entry bytes. Assumed callbacks preserve ordinary memory; hardware progress, other heaps, aliases, DMA and ISR excluded.'}, ('drivers/switch/ksz8775_driver.c', 'ksz8775ReadSwitchReg'): {'path': 'proof/frama-c/codebase/contexts/union_ksz8775ReadSwitchReg.c', 'units': ['proof/frama-c/models/spi_callbacks_eva.c', 'proof/frama-c/models/switch_bus_eva.c'], 'lib_entry': False, 'coverage': 'Separate local initialized interface and entry storage; getter output starts uninitialized. All register bytes/words and both SPI/null choices retained (null SPI returns zero/no-op as in production). Every in-range table index and one out-of-range index; arbitrary initialized input entry bytes. Assumed callbacks preserve ordinary memory; hardware progress, other heaps, aliases, DMA and ISR excluded.'}, ('drivers/switch/ksz8775_driver.c', 'ksz8775WriteSwitchReg'): {'path': 'proof/frama-c/codebase/contexts/union_ksz8775WriteSwitchReg.c', 'units': ['proof/frama-c/models/spi_callbacks_eva.c', 'proof/frama-c/models/switch_bus_eva.c'], 'lib_entry': False, 'coverage': 'Separate local initialized interface and entry storage; getter output starts uninitialized. All register bytes/words and both SPI/null choices retained (null SPI returns zero/no-op as in production). Every in-range table index and one out-of-range index; arbitrary initialized input entry bytes. Assumed callbacks preserve ordinary memory; hardware progress, other heaps, aliases, DMA and ISR excluded.'}, ('drivers/switch/ksz8794_driver.c', 'ksz8794AddStaticFdbEntry'): {'path': 'proof/frama-c/codebase/contexts/union_ksz8794AddStaticFdbEntry.c', 'units': ['proof/frama-c/models/spi_callbacks_eva.c', 'proof/frama-c/models/switch_bus_eva.c'], 'lib_entry': False, 'coverage': 'Separate local initialized interface and entry storage; getter output starts uninitialized. All register bytes/words and both SPI/null choices retained (null SPI returns zero/no-op as in production). Every in-range table index and one out-of-range index; arbitrary initialized input entry bytes. Assumed callbacks preserve ordinary memory; hardware progress, other heaps, aliases, DMA and ISR excluded.'}, ('drivers/switch/ksz8794_driver.c', 'ksz8794DeleteStaticFdbEntry'): {'path': 'proof/frama-c/codebase/contexts/union_ksz8794DeleteStaticFdbEntry.c', 'units': ['proof/frama-c/models/spi_callbacks_eva.c', 'proof/frama-c/models/switch_bus_eva.c'], 'lib_entry': False, 'coverage': 'Separate local initialized interface and entry storage; getter output starts uninitialized. All register bytes/words and both SPI/null choices retained (null SPI returns zero/no-op as in production). Every in-range table index and one out-of-range index; arbitrary initialized input entry bytes. Assumed callbacks preserve ordinary memory; hardware progress, other heaps, aliases, DMA and ISR excluded.'}, ('drivers/switch/ksz8794_driver.c', 'ksz8794GetDynamicFdbEntry'): {'path': 'proof/frama-c/codebase/contexts/union_ksz8794GetDynamicFdbEntry.c', 'units': ['proof/frama-c/models/spi_callbacks_eva.c', 'proof/frama-c/models/switch_bus_eva.c'], 'lib_entry': False, 'coverage': 'Separate local initialized interface and entry storage; getter output starts uninitialized. All register bytes/words and both SPI/null choices retained (null SPI returns zero/no-op as in production). Every in-range table index and one out-of-range index; arbitrary initialized input entry bytes. Assumed callbacks preserve ordinary memory; hardware progress, other heaps, aliases, DMA and ISR excluded.'}, ('drivers/switch/ksz8794_driver.c', 'ksz8794GetStaticFdbEntry'): {'path': 'proof/frama-c/codebase/contexts/union_ksz8794GetStaticFdbEntry.c', 'units': ['proof/frama-c/models/spi_callbacks_eva.c', 'proof/frama-c/models/switch_bus_eva.c'], 'lib_entry': False, 'coverage': 'Separate local initialized interface and entry storage; getter output starts uninitialized. All register bytes/words and both SPI/null choices retained (null SPI returns zero/no-op as in production). Every in-range table index and one out-of-range index; arbitrary initialized input entry bytes. Assumed callbacks preserve ordinary memory; hardware progress, other heaps, aliases, DMA and ISR excluded.'}, ('drivers/switch/ksz8794_driver.c', 'ksz8794ReadSwitchReg'): {'path': 'proof/frama-c/codebase/contexts/union_ksz8794ReadSwitchReg.c', 'units': ['proof/frama-c/models/spi_callbacks_eva.c', 'proof/frama-c/models/switch_bus_eva.c'], 'lib_entry': False, 'coverage': 'Separate local initialized interface and entry storage; getter output starts uninitialized. All register bytes/words and both SPI/null choices retained (null SPI returns zero/no-op as in production). Every in-range table index and one out-of-range index; arbitrary initialized input entry bytes. Assumed callbacks preserve ordinary memory; hardware progress, other heaps, aliases, DMA and ISR excluded.'}, ('drivers/switch/ksz8794_driver.c', 'ksz8794WriteSwitchReg'): {'path': 'proof/frama-c/codebase/contexts/union_ksz8794WriteSwitchReg.c', 'units': ['proof/frama-c/models/spi_callbacks_eva.c', 'proof/frama-c/models/switch_bus_eva.c'], 'lib_entry': False, 'coverage': 'Separate local initialized interface and entry storage; getter output starts uninitialized. All register bytes/words and both SPI/null choices retained (null SPI returns zero/no-op as in production). Every in-range table index and one out-of-range index; arbitrary initialized input entry bytes. Assumed callbacks preserve ordinary memory; hardware progress, other heaps, aliases, DMA and ISR excluded.'}, ('drivers/switch/ksz8795_driver.c', 'ksz8795AddStaticFdbEntry'): {'path': 'proof/frama-c/codebase/contexts/union_ksz8795AddStaticFdbEntry.c', 'units': ['proof/frama-c/models/spi_callbacks_eva.c', 'proof/frama-c/models/switch_bus_eva.c'], 'lib_entry': False, 'coverage': 'Separate local initialized interface and entry storage; getter output starts uninitialized. All register bytes/words and both SPI/null choices retained (null SPI returns zero/no-op as in production). Every in-range table index and one out-of-range index; arbitrary initialized input entry bytes. Assumed callbacks preserve ordinary memory; hardware progress, other heaps, aliases, DMA and ISR excluded.'}, ('drivers/switch/ksz8795_driver.c', 'ksz8795DeleteStaticFdbEntry'): {'path': 'proof/frama-c/codebase/contexts/union_ksz8795DeleteStaticFdbEntry.c', 'units': ['proof/frama-c/models/spi_callbacks_eva.c', 'proof/frama-c/models/switch_bus_eva.c'], 'lib_entry': False, 'coverage': 'Separate local initialized interface and entry storage; getter output starts uninitialized. All register bytes/words and both SPI/null choices retained (null SPI returns zero/no-op as in production). Every in-range table index and one out-of-range index; arbitrary initialized input entry bytes. Assumed callbacks preserve ordinary memory; hardware progress, other heaps, aliases, DMA and ISR excluded.'}, ('drivers/switch/ksz8795_driver.c', 'ksz8795GetDynamicFdbEntry'): {'path': 'proof/frama-c/codebase/contexts/union_ksz8795GetDynamicFdbEntry.c', 'units': ['proof/frama-c/models/spi_callbacks_eva.c', 'proof/frama-c/models/switch_bus_eva.c'], 'lib_entry': False, 'coverage': 'Separate local initialized interface and entry storage; getter output starts uninitialized. All register bytes/words and both SPI/null choices retained (null SPI returns zero/no-op as in production). Every in-range table index and one out-of-range index; arbitrary initialized input entry bytes. Assumed callbacks preserve ordinary memory; hardware progress, other heaps, aliases, DMA and ISR excluded.'}, ('drivers/switch/ksz8795_driver.c', 'ksz8795GetStaticFdbEntry'): {'path': 'proof/frama-c/codebase/contexts/union_ksz8795GetStaticFdbEntry.c', 'units': ['proof/frama-c/models/spi_callbacks_eva.c', 'proof/frama-c/models/switch_bus_eva.c'], 'lib_entry': False, 'coverage': 'Separate local initialized interface and entry storage; getter output starts uninitialized. All register bytes/words and both SPI/null choices retained (null SPI returns zero/no-op as in production). Every in-range table index and one out-of-range index; arbitrary initialized input entry bytes. Assumed callbacks preserve ordinary memory; hardware progress, other heaps, aliases, DMA and ISR excluded.'}, ('drivers/switch/ksz8795_driver.c', 'ksz8795ReadSwitchReg'): {'path': 'proof/frama-c/codebase/contexts/union_ksz8795ReadSwitchReg.c', 'units': ['proof/frama-c/models/spi_callbacks_eva.c', 'proof/frama-c/models/switch_bus_eva.c'], 'lib_entry': False, 'coverage': 'Separate local initialized interface and entry storage; getter output starts uninitialized. All register bytes/words and both SPI/null choices retained (null SPI returns zero/no-op as in production). Every in-range table index and one out-of-range index; arbitrary initialized input entry bytes. Assumed callbacks preserve ordinary memory; hardware progress, other heaps, aliases, DMA and ISR excluded.'}, ('drivers/switch/ksz8795_driver.c', 'ksz8795WriteSwitchReg'): {'path': 'proof/frama-c/codebase/contexts/union_ksz8795WriteSwitchReg.c', 'units': ['proof/frama-c/models/spi_callbacks_eva.c', 'proof/frama-c/models/switch_bus_eva.c'], 'lib_entry': False, 'coverage': 'Separate local initialized interface and entry storage; getter output starts uninitialized. All register bytes/words and both SPI/null choices retained (null SPI returns zero/no-op as in production). Every in-range table index and one out-of-range index; arbitrary initialized input entry bytes. Assumed callbacks preserve ordinary memory; hardware progress, other heaps, aliases, DMA and ISR excluded.'}, ('drivers/switch/ksz8863_driver.c', 'ksz8863AddStaticFdbEntry'): {'path': 'proof/frama-c/codebase/contexts/union_ksz8863AddStaticFdbEntry.c', 'units': ['proof/frama-c/models/spi_callbacks_eva.c', 'proof/frama-c/models/switch_bus_eva.c'], 'lib_entry': False, 'coverage': 'Separate local initialized interface and entry storage; getter output starts uninitialized. All register bytes/words and both SPI/null choices retained with both SMI/NIC fallback choices. Every in-range table index and one out-of-range index; arbitrary initialized input entry bytes. Assumed callbacks preserve ordinary memory; hardware progress, other heaps, aliases, DMA and ISR excluded.'}, ('drivers/switch/ksz8863_driver.c', 'ksz8863DeleteStaticFdbEntry'): {'path': 'proof/frama-c/codebase/contexts/union_ksz8863DeleteStaticFdbEntry.c', 'units': ['proof/frama-c/models/spi_callbacks_eva.c', 'proof/frama-c/models/switch_bus_eva.c'], 'lib_entry': False, 'coverage': 'Separate local initialized interface and entry storage; getter output starts uninitialized. All register bytes/words and both SPI/null choices retained with both SMI/NIC fallback choices. Every in-range table index and one out-of-range index; arbitrary initialized input entry bytes. Assumed callbacks preserve ordinary memory; hardware progress, other heaps, aliases, DMA and ISR excluded.'}, ('drivers/switch/ksz8863_driver.c', 'ksz8863GetDynamicFdbEntry'): {'path': 'proof/frama-c/codebase/contexts/union_ksz8863GetDynamicFdbEntry.c', 'units': ['proof/frama-c/models/spi_callbacks_eva.c', 'proof/frama-c/models/switch_bus_eva.c'], 'lib_entry': False, 'coverage': 'Separate local initialized interface and entry storage; getter output starts uninitialized. All register bytes/words and both SPI/null choices retained with both SMI/NIC fallback choices. Every in-range table index and one out-of-range index; arbitrary initialized input entry bytes. Assumed callbacks preserve ordinary memory; hardware progress, other heaps, aliases, DMA and ISR excluded.'}, ('drivers/switch/ksz8863_driver.c', 'ksz8863GetStaticFdbEntry'): {'path': 'proof/frama-c/codebase/contexts/union_ksz8863GetStaticFdbEntry.c', 'units': ['proof/frama-c/models/spi_callbacks_eva.c', 'proof/frama-c/models/switch_bus_eva.c'], 'lib_entry': False, 'coverage': 'Separate local initialized interface and entry storage; getter output starts uninitialized. All register bytes/words and both SPI/null choices retained with both SMI/NIC fallback choices. Every in-range table index and one out-of-range index; arbitrary initialized input entry bytes. Assumed callbacks preserve ordinary memory; hardware progress, other heaps, aliases, DMA and ISR excluded.'}, ('drivers/switch/ksz8863_driver.c', 'ksz8863ReadSwitchReg'): {'path': 'proof/frama-c/codebase/contexts/union_ksz8863ReadSwitchReg.c', 'units': ['proof/frama-c/models/spi_callbacks_eva.c', 'proof/frama-c/models/switch_bus_eva.c'], 'lib_entry': False, 'coverage': 'Separate local initialized interface and entry storage; getter output starts uninitialized. All register bytes/words and both SPI/null choices retained with both SMI/NIC fallback choices. Every in-range table index and one out-of-range index; arbitrary initialized input entry bytes. Assumed callbacks preserve ordinary memory; hardware progress, other heaps, aliases, DMA and ISR excluded.'}, ('drivers/switch/ksz8863_driver.c', 'ksz8863WriteSwitchReg'): {'path': 'proof/frama-c/codebase/contexts/union_ksz8863WriteSwitchReg.c', 'units': ['proof/frama-c/models/spi_callbacks_eva.c', 'proof/frama-c/models/switch_bus_eva.c'], 'lib_entry': False, 'coverage': 'Separate local initialized interface and entry storage; getter output starts uninitialized. All register bytes/words and both SPI/null choices retained with both SMI/NIC fallback choices. Every in-range table index and one out-of-range index; arbitrary initialized input entry bytes. Assumed callbacks preserve ordinary memory; hardware progress, other heaps, aliases, DMA and ISR excluded.'}, ('drivers/switch/ksz8864_driver.c', 'ksz8864AddStaticFdbEntry'): {'path': 'proof/frama-c/codebase/contexts/union_ksz8864AddStaticFdbEntry.c', 'units': ['proof/frama-c/models/spi_callbacks_eva.c', 'proof/frama-c/models/switch_bus_eva.c'], 'lib_entry': False, 'coverage': 'Separate local initialized interface and entry storage; getter output starts uninitialized. All register bytes/words and both SPI/null choices retained with both SMI/NIC fallback choices. Every in-range table index and one out-of-range index; arbitrary initialized input entry bytes. Assumed callbacks preserve ordinary memory; hardware progress, other heaps, aliases, DMA and ISR excluded.'}, ('drivers/switch/ksz8864_driver.c', 'ksz8864DeleteStaticFdbEntry'): {'path': 'proof/frama-c/codebase/contexts/union_ksz8864DeleteStaticFdbEntry.c', 'units': ['proof/frama-c/models/spi_callbacks_eva.c', 'proof/frama-c/models/switch_bus_eva.c'], 'lib_entry': False, 'coverage': 'Separate local initialized interface and entry storage; getter output starts uninitialized. All register bytes/words and both SPI/null choices retained with both SMI/NIC fallback choices. Every in-range table index and one out-of-range index; arbitrary initialized input entry bytes. Assumed callbacks preserve ordinary memory; hardware progress, other heaps, aliases, DMA and ISR excluded.'}, ('drivers/switch/ksz8864_driver.c', 'ksz8864GetDynamicFdbEntry'): {'path': 'proof/frama-c/codebase/contexts/union_ksz8864GetDynamicFdbEntry.c', 'units': ['proof/frama-c/models/spi_callbacks_eva.c', 'proof/frama-c/models/switch_bus_eva.c'], 'lib_entry': False, 'coverage': 'Separate local initialized interface and entry storage; getter output starts uninitialized. All register bytes/words and both SPI/null choices retained with both SMI/NIC fallback choices. Every in-range table index and one out-of-range index; arbitrary initialized input entry bytes. Assumed callbacks preserve ordinary memory; hardware progress, other heaps, aliases, DMA and ISR excluded.'}, ('drivers/switch/ksz8864_driver.c', 'ksz8864GetStaticFdbEntry'): {'path': 'proof/frama-c/codebase/contexts/union_ksz8864GetStaticFdbEntry.c', 'units': ['proof/frama-c/models/spi_callbacks_eva.c', 'proof/frama-c/models/switch_bus_eva.c'], 'lib_entry': False, 'coverage': 'Separate local initialized interface and entry storage; getter output starts uninitialized. All register bytes/words and both SPI/null choices retained with both SMI/NIC fallback choices. Every in-range table index and one out-of-range index; arbitrary initialized input entry bytes. Assumed callbacks preserve ordinary memory; hardware progress, other heaps, aliases, DMA and ISR excluded.'}, ('drivers/switch/ksz8864_driver.c', 'ksz8864ReadSwitchReg'): {'path': 'proof/frama-c/codebase/contexts/union_ksz8864ReadSwitchReg.c', 'units': ['proof/frama-c/models/spi_callbacks_eva.c', 'proof/frama-c/models/switch_bus_eva.c'], 'lib_entry': False, 'coverage': 'Separate local initialized interface and entry storage; getter output starts uninitialized. All register bytes/words and both SPI/null choices retained with both SMI/NIC fallback choices. Every in-range table index and one out-of-range index; arbitrary initialized input entry bytes. Assumed callbacks preserve ordinary memory; hardware progress, other heaps, aliases, DMA and ISR excluded.'}, ('drivers/switch/ksz8864_driver.c', 'ksz8864WriteSwitchReg'): {'path': 'proof/frama-c/codebase/contexts/union_ksz8864WriteSwitchReg.c', 'units': ['proof/frama-c/models/spi_callbacks_eva.c', 'proof/frama-c/models/switch_bus_eva.c'], 'lib_entry': False, 'coverage': 'Separate local initialized interface and entry storage; getter output starts uninitialized. All register bytes/words and both SPI/null choices retained with both SMI/NIC fallback choices. Every in-range table index and one out-of-range index; arbitrary initialized input entry bytes. Assumed callbacks preserve ordinary memory; hardware progress, other heaps, aliases, DMA and ISR excluded.'}, ('drivers/switch/ksz8873_driver.c', 'ksz8873AddStaticFdbEntry'): {'path': 'proof/frama-c/codebase/contexts/union_ksz8873AddStaticFdbEntry.c', 'units': ['proof/frama-c/models/spi_callbacks_eva.c', 'proof/frama-c/models/switch_bus_eva.c'], 'lib_entry': False, 'coverage': 'Separate local initialized interface and entry storage; getter output starts uninitialized. All register bytes/words and both SPI/null choices retained with both SMI/NIC fallback choices. Every in-range table index and one out-of-range index; arbitrary initialized input entry bytes. Assumed callbacks preserve ordinary memory; hardware progress, other heaps, aliases, DMA and ISR excluded.'}, ('drivers/switch/ksz8873_driver.c', 'ksz8873DeleteStaticFdbEntry'): {'path': 'proof/frama-c/codebase/contexts/union_ksz8873DeleteStaticFdbEntry.c', 'units': ['proof/frama-c/models/spi_callbacks_eva.c', 'proof/frama-c/models/switch_bus_eva.c'], 'lib_entry': False, 'coverage': 'Separate local initialized interface and entry storage; getter output starts uninitialized. All register bytes/words and both SPI/null choices retained with both SMI/NIC fallback choices. Every in-range table index and one out-of-range index; arbitrary initialized input entry bytes. Assumed callbacks preserve ordinary memory; hardware progress, other heaps, aliases, DMA and ISR excluded.'}, ('drivers/switch/ksz8873_driver.c', 'ksz8873GetDynamicFdbEntry'): {'path': 'proof/frama-c/codebase/contexts/union_ksz8873GetDynamicFdbEntry.c', 'units': ['proof/frama-c/models/spi_callbacks_eva.c', 'proof/frama-c/models/switch_bus_eva.c'], 'lib_entry': False, 'coverage': 'Separate local initialized interface and entry storage; getter output starts uninitialized. All register bytes/words and both SPI/null choices retained with both SMI/NIC fallback choices. Every in-range table index and one out-of-range index; arbitrary initialized input entry bytes. Assumed callbacks preserve ordinary memory; hardware progress, other heaps, aliases, DMA and ISR excluded.'}, ('drivers/switch/ksz8873_driver.c', 'ksz8873GetStaticFdbEntry'): {'path': 'proof/frama-c/codebase/contexts/union_ksz8873GetStaticFdbEntry.c', 'units': ['proof/frama-c/models/spi_callbacks_eva.c', 'proof/frama-c/models/switch_bus_eva.c'], 'lib_entry': False, 'coverage': 'Separate local initialized interface and entry storage; getter output starts uninitialized. All register bytes/words and both SPI/null choices retained with both SMI/NIC fallback choices. Every in-range table index and one out-of-range index; arbitrary initialized input entry bytes. Assumed callbacks preserve ordinary memory; hardware progress, other heaps, aliases, DMA and ISR excluded.'}, ('drivers/switch/ksz8873_driver.c', 'ksz8873ReadSwitchReg'): {'path': 'proof/frama-c/codebase/contexts/union_ksz8873ReadSwitchReg.c', 'units': ['proof/frama-c/models/spi_callbacks_eva.c', 'proof/frama-c/models/switch_bus_eva.c'], 'lib_entry': False, 'coverage': 'Separate local initialized interface and entry storage; getter output starts uninitialized. All register bytes/words and both SPI/null choices retained with both SMI/NIC fallback choices. Every in-range table index and one out-of-range index; arbitrary initialized input entry bytes. Assumed callbacks preserve ordinary memory; hardware progress, other heaps, aliases, DMA and ISR excluded.'}, ('drivers/switch/ksz8873_driver.c', 'ksz8873WriteSwitchReg'): {'path': 'proof/frama-c/codebase/contexts/union_ksz8873WriteSwitchReg.c', 'units': ['proof/frama-c/models/spi_callbacks_eva.c', 'proof/frama-c/models/switch_bus_eva.c'], 'lib_entry': False, 'coverage': 'Separate local initialized interface and entry storage; getter output starts uninitialized. All register bytes/words and both SPI/null choices retained with both SMI/NIC fallback choices. Every in-range table index and one out-of-range index; arbitrary initialized input entry bytes. Assumed callbacks preserve ordinary memory; hardware progress, other heaps, aliases, DMA and ISR excluded.'}, ('drivers/switch/ksz8895_driver.c', 'ksz8895AddStaticFdbEntry'): {'path': 'proof/frama-c/codebase/contexts/union_ksz8895AddStaticFdbEntry.c', 'units': ['proof/frama-c/models/spi_callbacks_eva.c', 'proof/frama-c/models/switch_bus_eva.c'], 'lib_entry': False, 'coverage': 'Separate local initialized interface and entry storage; getter output starts uninitialized. All register bytes/words and both SPI/null choices retained with both SMI/NIC fallback choices. Every in-range table index and one out-of-range index; arbitrary initialized input entry bytes. Assumed callbacks preserve ordinary memory; hardware progress, other heaps, aliases, DMA and ISR excluded.'}, ('drivers/switch/ksz8895_driver.c', 'ksz8895DeleteStaticFdbEntry'): {'path': 'proof/frama-c/codebase/contexts/union_ksz8895DeleteStaticFdbEntry.c', 'units': ['proof/frama-c/models/spi_callbacks_eva.c', 'proof/frama-c/models/switch_bus_eva.c'], 'lib_entry': False, 'coverage': 'Separate local initialized interface and entry storage; getter output starts uninitialized. All register bytes/words and both SPI/null choices retained with both SMI/NIC fallback choices. Every in-range table index and one out-of-range index; arbitrary initialized input entry bytes. Assumed callbacks preserve ordinary memory; hardware progress, other heaps, aliases, DMA and ISR excluded.'}, ('drivers/switch/ksz8895_driver.c', 'ksz8895GetDynamicFdbEntry'): {'path': 'proof/frama-c/codebase/contexts/union_ksz8895GetDynamicFdbEntry.c', 'units': ['proof/frama-c/models/spi_callbacks_eva.c', 'proof/frama-c/models/switch_bus_eva.c'], 'lib_entry': False, 'coverage': 'Separate local initialized interface and entry storage; getter output starts uninitialized. All register bytes/words and both SPI/null choices retained with both SMI/NIC fallback choices. Every in-range table index and one out-of-range index; arbitrary initialized input entry bytes. Assumed callbacks preserve ordinary memory; hardware progress, other heaps, aliases, DMA and ISR excluded.'}, ('drivers/switch/ksz8895_driver.c', 'ksz8895GetStaticFdbEntry'): {'path': 'proof/frama-c/codebase/contexts/union_ksz8895GetStaticFdbEntry.c', 'units': ['proof/frama-c/models/spi_callbacks_eva.c', 'proof/frama-c/models/switch_bus_eva.c'], 'lib_entry': False, 'coverage': 'Separate local initialized interface and entry storage; getter output starts uninitialized. All register bytes/words and both SPI/null choices retained with both SMI/NIC fallback choices. Every in-range table index and one out-of-range index; arbitrary initialized input entry bytes. Assumed callbacks preserve ordinary memory; hardware progress, other heaps, aliases, DMA and ISR excluded.'}, ('drivers/switch/ksz8895_driver.c', 'ksz8895ReadSwitchReg'): {'path': 'proof/frama-c/codebase/contexts/union_ksz8895ReadSwitchReg.c', 'units': ['proof/frama-c/models/spi_callbacks_eva.c', 'proof/frama-c/models/switch_bus_eva.c'], 'lib_entry': False, 'coverage': 'Separate local initialized interface and entry storage; getter output starts uninitialized. All register bytes/words and both SPI/null choices retained with both SMI/NIC fallback choices. Every in-range table index and one out-of-range index; arbitrary initialized input entry bytes. Assumed callbacks preserve ordinary memory; hardware progress, other heaps, aliases, DMA and ISR excluded.'}, ('drivers/switch/ksz8895_driver.c', 'ksz8895WriteSwitchReg'): {'path': 'proof/frama-c/codebase/contexts/union_ksz8895WriteSwitchReg.c', 'units': ['proof/frama-c/models/spi_callbacks_eva.c', 'proof/frama-c/models/switch_bus_eva.c'], 'lib_entry': False, 'coverage': 'Separate local initialized interface and entry storage; getter output starts uninitialized. All register bytes/words and both SPI/null choices retained with both SMI/NIC fallback choices. Every in-range table index and one out-of-range index; arbitrary initialized input entry bytes. Assumed callbacks preserve ordinary memory; hardware progress, other heaps, aliases, DMA and ISR excluded.'}})

# Union/bitfield packet contexts.
EVA_CONTEXTS.update({('ipv4/ipv4.c', 'ipv4ProcessDatagram'): {'path': 'proof/frama-c/codebase/contexts/union_ipv4ProcessDatagram.c', 'units': ['core/net_mem.c', '../Common/cpu_endian.c'], 'lib_entry': False, 'coverage': 'One initialized chunk with arbitrary packet bytes, length 0..512 and offset zero; separate zero-initialized interface/context with empty caches, arbitrary TTL and pseudo-header fields. Not all contract-allowed heaps, cache states, offsets or packet lengths. Actual callee gaps remain visible.'}, ('netbios/nbns_common.c', 'nbnsProcessMessage'): {'path': 'proof/frama-c/codebase/contexts/union_nbnsProcessMessage.c', 'units': ['core/net_mem.c', '../Common/cpu_endian.c'], 'lib_entry': False, 'coverage': 'One initialized chunk with arbitrary packet bytes, length 0..512 and offset zero; separate zero-initialized interface/context with empty caches, arbitrary TTL and pseudo-header fields. Not all contract-allowed heaps, cache states, offsets or packet lengths. Actual callee gaps remain visible.'}, ('ipv6/ndp.c', 'ndpProcessNeighborAdv'): {'path': 'proof/frama-c/codebase/contexts/union_ndpProcessNeighborAdv.c', 'units': ['core/net_mem.c', '../Common/cpu_endian.c'], 'lib_entry': False, 'coverage': 'One initialized chunk with arbitrary packet bytes, length 0..512 and offset zero; separate zero-initialized interface/context with empty caches, arbitrary TTL and pseudo-header fields. Not all contract-allowed heaps, cache states, offsets or packet lengths. Actual callee gaps remain visible.'}})


# Preserve getter success/output correlations in the reviewed table contexts.
# These are Frama-C 33 precision settings, not restrictions on the entry state.
for _switch in ['ksz8463', 'ksz8775', 'ksz8794', 'ksz8795', 'ksz8863',
                'ksz8864', 'ksz8873', 'ksz8895']:
    for _operation in ['AddStaticFdbEntry', 'DeleteStaticFdbEntry']:
        _key = ('drivers/switch/' + _switch + '_driver.c', _switch + _operation)
        if _key in EVA_CONTEXTS:
            EVA_CONTEXTS[_key].update(
                split_return={_switch + 'GetStaticFdbEntry': '0'},
                partition_history=2, interprocedural_history=True)

EVA_CONTEXTS[('ipv4/ipv4_misc.c', 'ipv4UpdateErrorStats')] = {
    'path': 'proof/frama-c/codebase/contexts/packet_ipv4UpdateErrorStats.c',
    'units': [], 'lib_entry': False,
    'coverage': 'Separate initialized interface/context, all initialized counter bit patterns and all signed int error values; other heaps and aliases excluded.'}

for _parser in ['ndpCheckOptions', 'ndpGetOption']:
    EVA_CONTEXTS[('ipv6/ndp_misc.c', _parser)] = {
        'path': 'proof/frama-c/codebase/contexts/packet_' + _parser + '.c',
        'units': [], 'lib_entry': False,
        'coverage': '512 initialized arbitrary bytes, all lengths 0..512 and (for the getter) all byte-valued option types; larger buffers, other heaps and aliases excluded.'}
EVA_CONTEXTS[('ipv6/ndp.c', 'ndpProcessNeighborAdv')].update(
    units=['core/net_mem.c', '../Common/cpu_endian.c', 'ipv6/ndp_misc.c',
           'ipv6/ndp_cache.c', 'ipv6/ipv6.c', '../Common/os_port_none.c'],
    coverage='One initialized arbitrary packet chunk of length 0..512, zero offset, arbitrary TTL and pseudo-header, separate interface/context; first neighbor cache entry ranges over all states with arbitrary IP/MAC addresses and router flag. Other cache entries, address lists and packet queues are empty. Other heaps, aliases, occupied queues and multiple occupied cache entries excluded.')

# Packet follow-up: analyze the actual router-list and NIC traversal bodies.
EVA_CONTEXTS[('ipv6/ndp.c', 'ndpProcessNeighborAdv')]['units'] = [
    'core/net_mem.c', '../Common/cpu_endian.c', 'ipv6/ndp_misc.c',
    'ipv6/ndp_cache.c', 'ipv6/ipv6_misc.c', 'core/nic.c', '../Common/os_port_none.c']
EVA_CONTEXTS[('ipv6/ndp.c', 'ndpProcessNeighborAdv')]['coverage'] = (
    'One initialized arbitrary packet chunk of length 0..512, zero offset, arbitrary TTL and pseudo-header, '
    'separate interface/context; first neighbor cache entry ranges over all states with arbitrary IP/MAC '
    'addresses and router flag. Every local IPv6 address has an arbitrary address and any enumerated '
    'state, including INVALID. Other neighbor entries and packet queues are empty. Other heaps, aliases, '
    'occupied queues and multiple occupied neighbor entries excluded.')
EVA_CONTEXTS[('ipv6/ndp.c', 'ndpProcessNeighborAdv')].update(
    split_return={'ndpGetOption': '0'}, partition_history=3,
    interprocedural_history=True)
EVA_CONTEXTS[('ipv4/ipv4.c', 'ipv4ProcessDatagram')]['units'] = [
    'core/net_mem.c', '../Common/cpu_endian.c', 'ipv4/icmp.c', 'igmp/igmp_common.c',
    'igmp/igmp_host.c', 'igmp/igmp_host_misc.c', 'core/tcp.c', 'core/tcp_fsm.c',
    'core/tcp_misc.c', 'core/udp.c', 'core/raw_socket.c', 'core/ip.c',
    'core/ethernet.c', 'ipv4/ipv4_misc.c', '../Common/os_port_none.c',
    'core/net_misc.c', 'ipv4/ipv4_multicast.c', 'ipv4/ipv4_frag.c']
EVA_CONTEXTS[('netbios/nbns_common.c', 'nbnsProcessMessage')].update(
    units=['core/net_mem.c', '../Common/cpu_endian.c', 'netbios/nbns_responder.c',
           'netbios/nbns_client.c', 'core/udp.c', 'core/ip.c', 'core/ethernet.c',
           'ipv4/ipv4.c', 'ipv4/ipv4_misc.c', '../Common/os_port_none.c',
           'core/net_misc.c', 'ipv4/ipv4_multicast.c', 'ipv4/ipv4_frag.c'],
    coverage='One initialized arbitrary packet chunk of length 0..512, zero offset; separate initialized '
             'interface/context, empty DNS cache and socket tables, arbitrary TTL and pseudo-header fields. '
             'Hostname is empty or PROOF; first IPv4 address has any enumerated state and arbitrary value '
             'with a /32 mask, other addresses invalid. Actual parser, responder, client and allocation '
             'bodies are included. Other heaps, aliases, hostnames, offsets, lengths and occupied DNS '
             'requests excluded; deeper send/lookup dependencies remain open.')
EVA_CONTEXTS[('ipv6/ipv6_misc.c', 'ipv6RemoveDefaultRouter')] = {
    'path': 'proof/frama-c/codebase/contexts/packet_ipv6RemoveDefaultRouter.c',
    'units': ['ipv6/ndp_cache.c'], 'lib_entry': False,
    'coverage': 'Separate initialized interface and address; every router-list and destination-cache byte arbitrary and initialized. All empty/occupied and permanent/dynamic router choices retained; other heaps and aliasing excluded.'}

EVA_CONTEXTS[('ipv6/ndp_cache.c', 'ndpFindNeighborCacheEntry')] = {
    'path': 'proof/frama-c/codebase/contexts/packet_ndpFindNeighborCacheEntry.c',
    'units': [], 'lib_entry': False,
    'coverage': 'Separate initialized interface and query address; every cache state ranges from NONE through PERMANENT and all IP bytes are arbitrary. Other heaps, input/cache aliases and non-enumerator state values excluded.'}

# Link getter follow-up: all byte-sized port values and all modeled bus branches.
EVA_CONTEXTS[('drivers/switch/ksz8863_driver.c', 'ksz8863GetLinkSpeed')] = {'path': 'proof/frama-c/codebase/contexts/switch_getter_ksz8863GetLinkSpeed.c', 'units': ['proof/frama-c/models/spi_callbacks_eva.c', 'proof/frama-c/models/switch_bus_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; all 256 port values and SPI/SMI/NIC choices. Read callbacks retain every byte/word. Additional null-interface calls exercise port zero and the fixed port-three result on KSZ8864. Existing assumed device-only callback effects; physical backends, other heaps, aliases and concurrency excluded.'}
EVA_CONTEXTS[('drivers/switch/ksz8863_driver.c', 'ksz8863GetDuplexMode')] = {'path': 'proof/frama-c/codebase/contexts/switch_getter_ksz8863GetDuplexMode.c', 'units': ['proof/frama-c/models/spi_callbacks_eva.c', 'proof/frama-c/models/switch_bus_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; all 256 port values and SPI/SMI/NIC choices. Read callbacks retain every byte/word. Additional null-interface calls exercise port zero and the fixed port-three result on KSZ8864. Existing assumed device-only callback effects; physical backends, other heaps, aliases and concurrency excluded.'}
EVA_CONTEXTS[('drivers/switch/ksz8864_driver.c', 'ksz8864GetLinkState')] = {'path': 'proof/frama-c/codebase/contexts/switch_getter_ksz8864GetLinkState.c', 'units': ['proof/frama-c/models/spi_callbacks_eva.c', 'proof/frama-c/models/switch_bus_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; all 256 port values and SPI/SMI/NIC choices. Read callbacks retain every byte/word. Additional null-interface calls exercise port zero and the fixed port-three result on KSZ8864. Existing assumed device-only callback effects; physical backends, other heaps, aliases and concurrency excluded.'}
EVA_CONTEXTS[('drivers/switch/ksz8864_driver.c', 'ksz8864GetLinkSpeed')] = {'path': 'proof/frama-c/codebase/contexts/switch_getter_ksz8864GetLinkSpeed.c', 'units': ['proof/frama-c/models/spi_callbacks_eva.c', 'proof/frama-c/models/switch_bus_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; all 256 port values and SPI/SMI/NIC choices. Read callbacks retain every byte/word. Additional null-interface calls exercise port zero and the fixed port-three result on KSZ8864. Existing assumed device-only callback effects; physical backends, other heaps, aliases and concurrency excluded.'}
EVA_CONTEXTS[('drivers/switch/ksz8864_driver.c', 'ksz8864GetDuplexMode')] = {'path': 'proof/frama-c/codebase/contexts/switch_getter_ksz8864GetDuplexMode.c', 'units': ['proof/frama-c/models/spi_callbacks_eva.c', 'proof/frama-c/models/switch_bus_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; all 256 port values and SPI/SMI/NIC choices. Read callbacks retain every byte/word. Additional null-interface calls exercise port zero and the fixed port-three result on KSZ8864. Existing assumed device-only callback effects; physical backends, other heaps, aliases and concurrency excluded.'}
EVA_CONTEXTS[('drivers/switch/ksz8873_driver.c', 'ksz8873GetLinkSpeed')] = {'path': 'proof/frama-c/codebase/contexts/switch_getter_ksz8873GetLinkSpeed.c', 'units': ['proof/frama-c/models/spi_callbacks_eva.c', 'proof/frama-c/models/switch_bus_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; all 256 port values and SPI/SMI/NIC choices. Read callbacks retain every byte/word. Additional null-interface calls exercise port zero and the fixed port-three result on KSZ8864. Existing assumed device-only callback effects; physical backends, other heaps, aliases and concurrency excluded.'}
EVA_CONTEXTS[('drivers/switch/ksz8895_driver.c', 'ksz8895GetLinkSpeed')] = {'path': 'proof/frama-c/codebase/contexts/switch_getter_ksz8895GetLinkSpeed.c', 'units': ['proof/frama-c/models/spi_callbacks_eva.c', 'proof/frama-c/models/switch_bus_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; all 256 port values and SPI/SMI/NIC choices. Read callbacks retain every byte/word. Additional null-interface calls exercise port zero and the fixed port-three result on KSZ8864. Existing assumed device-only callback effects; physical backends, other heaps, aliases and concurrency excluded.'}
EVA_CONTEXTS[('drivers/switch/ksz8895_driver.c', 'ksz8895GetDuplexMode')] = {'path': 'proof/frama-c/codebase/contexts/switch_getter_ksz8895GetDuplexMode.c', 'units': ['proof/frama-c/models/spi_callbacks_eva.c', 'proof/frama-c/models/switch_bus_eva.c'], 'lib_entry': False, 'coverage': 'Separate initialized interface; all 256 port values and SPI/SMI/NIC choices. Read callbacks retain every byte/word. Additional null-interface calls exercise port zero and the fixed port-three result on KSZ8864. Existing assumed device-only callback effects; physical backends, other heaps, aliases and concurrency excluded.'}

# Descriptor concatenation includes exact self-aliasing and separate metadata.
EVA_CONTEXTS[('core/net_mem.c', 'netBufferConcat')] = {'path': 'proof/frama-c/codebase/contexts/net_buffer_concat.c', 'units': [], 'lib_entry': False, 'coverage': 'Two local four-descriptor buffers; counts 0..4, lengths 0..8, offset 0..33 and request 0..40. Source is the destination itself or separate metadata. Only active address/length fields and read header fields are initialized; payloads, size fields and separate source maximum stay unwritten. Two additional fixed three-chunk calls place a null or one-past pointer in an empty middle chunk. Eva cannot discharge all quantified preconditions for these additional calls. Other capacities, partial metadata overlap and layouts are excluded.'}
