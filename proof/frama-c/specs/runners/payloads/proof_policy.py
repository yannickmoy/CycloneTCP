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


def initialization_filter_options(target):
    """Retain initialization hypotheses only for explicitly selected targets."""
    value = (target or {}).get('filter_init', True)
    if type(value) is not bool:
        raise ValueError('filter_init must be a boolean')
    return [] if value else ['-wp-no-filter-init']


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
    if 'unroll_recursive_calls' in context:
        unroll = context['unroll_recursive_calls']
        if type(unroll) is not int or unroll < 0:
            raise ValueError('unroll_recursive_calls must be a nonnegative integer')
        options += ['-eva-unroll-recursive-calls', str(unroll)]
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

EVA_CONTEXTS[('ipv4/ipv4_misc.c', 'ipv4UpdateErrorStats')] = {'path': 'proof/frama-c/codebase/contexts/ipv4_error_stats_ipv4UpdateErrorStats.c', 'units': [], 'lib_entry': False, 'coverage': 'Enabled IPv4 statistics; ignored negative errors with NULL interface; four recognized errors on separate objects, only selected fields initialized, exact paired increments and uint32 wraparound. Separate full-width and shared-counter union callers retained. The source contract permits separate objects or exact selected-counter overlap; arbitrary mixed-type overlap is excluded.'}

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

# MV88E6060 SMI/NIC branch contexts, with unused interface fields unwritten.
EVA_CONTEXTS[('drivers/switch/mv88e6060_driver.c', 'mv88e6060ReadSmiReg')] = {'path': 'proof/frama-c/codebase/contexts/mv_smi_mv88e6060ReadSmiReg.c', 'units': ['proof/frama-c/models/switch_bus_eva.c'], 'lib_entry': False, 'coverage': 'Only SMI/NIC descriptor fields and PHY base address initialized; all byte-sized addresses/ports and all 16-bit write data. Both SMI and NIC fallback branches; PHY wrappers additionally get null-interface invalid-port calls. Read callback returns any 16-bit value. Device-only callback contracts are external assumptions; concrete hardware, ISR/DMA/concurrency and other callback targets excluded.'}
EVA_CONTEXTS[('drivers/switch/mv88e6060_driver.c', 'mv88e6060ReadPhyReg')] = {'path': 'proof/frama-c/codebase/contexts/mv_smi_mv88e6060ReadPhyReg.c', 'units': ['proof/frama-c/models/switch_bus_eva.c'], 'lib_entry': False, 'coverage': 'Only SMI/NIC descriptor fields and PHY base address initialized; all byte-sized addresses/ports and all 16-bit write data. Both SMI and NIC fallback branches; PHY wrappers additionally get null-interface invalid-port calls. Read callback returns any 16-bit value. Device-only callback contracts are external assumptions; concrete hardware, ISR/DMA/concurrency and other callback targets excluded.'}
EVA_CONTEXTS[('drivers/switch/mv88e6060_driver.c', 'mv88e6060WriteSmiReg')] = {'path': 'proof/frama-c/codebase/contexts/mv_smi_mv88e6060WriteSmiReg.c', 'units': ['proof/frama-c/models/switch_bus_eva.c'], 'lib_entry': False, 'coverage': 'Only SMI/NIC descriptor fields and PHY base address initialized; all byte-sized addresses/ports and all 16-bit write data. Both SMI and NIC fallback branches; PHY wrappers additionally get null-interface invalid-port calls. Read callback returns any 16-bit value. Device-only callback contracts are external assumptions; concrete hardware, ISR/DMA/concurrency and other callback targets excluded.'}
EVA_CONTEXTS[('drivers/switch/mv88e6060_driver.c', 'mv88e6060WritePhyReg')] = {'path': 'proof/frama-c/codebase/contexts/mv_smi_mv88e6060WritePhyReg.c', 'units': ['proof/frama-c/models/switch_bus_eva.c'], 'lib_entry': False, 'coverage': 'Only SMI/NIC descriptor fields and PHY base address initialized; all byte-sized addresses/ports and all 16-bit write data. Both SMI and NIC fallback branches; PHY wrappers additionally get null-interface invalid-port calls. Read callback returns any 16-bit value. Device-only callback contracts are external assumptions; concrete hardware, ISR/DMA/concurrency and other callback targets excluded.'}

# SNMPv1/v2c/v3 metadata helpers with unread payload storage left unwritten.
EVA_CONTEXTS[('snmp/snmp_agent_message.c', 'snmpInitMessage')] = {'path': 'proof/frama-c/codebase/contexts/snmp_message_snmpInitMessage.c', 'units': [], 'lib_entry': False, 'coverage': 'Entire automatic message initially uninitialized; only initializer-written metadata becomes initialized. SNMPv1/v2c/v3 enabled together; payload and bufferLen non-initialization assertions check preserved storage.'}
EVA_CONTEXTS[('snmp/snmp_agent_message.c', 'snmpComputeMessageOverhead')] = {'path': 'proof/frama-c/codebase/contexts/snmp_message_snmpComputeMessageOverhead.c', 'units': [], 'lib_entry': False, 'coverage': 'Only version and active-version length fields initialized; every int32 version and size_t length value retained, including capacity failures and unsigned wrap. All pointers, payloads and unrelated fields start unwritten. SNMPv1/v2c/v3 enabled together; payload and bufferLen non-initialization assertions check preserved storage.'}

EVA_CONTEXTS[('snmp/snmp_agent_message.c', 'snmpEncodeUnsignedInt32')] = {'path': 'proof/frama-c/codebase/contexts/snmp_message_snmpEncodeUnsignedInt32.c', 'units': ['../Common/cpu_endian.c'], 'lib_entry': False, 'coverage': 'All uint32_t values, initially unwritten separate 5-byte destination and length object; null destination, null length and both-null cases. Partial output/length overlap is not exercised by this context; independent contract does not exclude it.'}

EVA_CONTEXTS[('snmp/snmp_agent_message.c', 'snmpEncodeUnsignedInt64')] = {'path': 'proof/frama-c/codebase/contexts/snmp_message_snmpEncodeUnsignedInt64.c', 'units': ['../Common/cpu_endian.c'], 'lib_entry': False, 'coverage': 'All uint64_t values, initially unwritten separate 9-byte destination and length object; null destination, null length and both-null cases. Partial output/length overlap is not exercised by this context; independent contract does not exclude it.'}

EVA_CONTEXTS[('snmp/snmp_agent_message.c', 'snmpEncodeUnsignedInt32')].update({'units': ['../Common/cpu_endian.c', 'proof/frama-c/helpers/word_byte_initialization.c'], 'coverage': 'All uint32_t values; initially unwritten separate 5-byte destination and length object. Null-output paths include non-dereferenceable one-past companions. A second call uses a 3-word union and destination offsets 0..sizeof(size_t), covering overlapping byte/length outputs on x86_64. Other allocation layouts remain outside this context.'})

EVA_CONTEXTS[('snmp/snmp_agent_message.c', 'snmpEncodeUnsignedInt64')].update({'units': ['../Common/cpu_endian.c'], 'coverage': 'All uint64_t values; initially unwritten separate 9-byte destination and length object. Null-output paths include non-dereferenceable one-past companions. A second call uses a 3-word union and destination offsets 0..sizeof(size_t), covering overlapping byte/length outputs on x86_64. Other allocation layouts remain outside this context.'})

EVA_CONTEXTS[('snmp/snmp_agent_message.c', 'snmpInitResponse')] = {'path': 'proof/frama-c/codebase/contexts/snmp_message_snmpInitResponse.c', 'units': [], 'lib_entry': False, 'coverage': 'Only directly read context/request fields and the v1 response enterprise length initialized. All int32 scalar values, byte flags and size_t lengths retained, including invalid versions and wrap. Copied pointer fields can be null, in-bounds or one-past an unwritten array; pointee payloads remain uninitialized. Other context fields and response payload/bufferLen stay unwritten. All SNMP versions enabled; real overhead helper body.'}

EVA_CONTEXTS[('snmp/snmp_agent_misc.c', 'snmpTranslateStatusCode')] = {'path': 'proof/frama-c/codebase/contexts/snmp_misc_snmpTranslateStatusCode.c', 'units': [], 'lib_entry': False, 'coverage': 'Automatic message with only version initialized; all int32 versions, all 32-bit status representations and uint_t indices. MIB-II SNMP counters enabled, all uint32 counter values including wrap. Other message fields unwritten; distinct message and global MIB allocation blocks. Recognized statuses and intervening unknown-status intervals use separate call sites without dropping values. Concurrency and other layouts excluded.'}

EVA_CONTEXTS[('snmp/snmp_agent_message.c', 'snmpEncodeInt32')] = {'path': 'proof/frama-c/codebase/contexts/snmp_message_snmpEncodeInt32.c', 'units': ['../Common/cpu_endian.c', 'proof/frama-c/helpers/word_byte_initialization.c'], 'lib_entry': False, 'coverage': 'All signed int32 values; initially unwritten separate 4-byte destination and length. Null cases include one-past companions; a 3-word union includes destination/length overlap at offsets 0..sizeof(size_t). Other layouts excluded.'}

EVA_CONTEXTS[('snmp/snmp_agent.c', 'snmpAgentGetEngineBoots')] = {'path': 'proof/frama-c/codebase/contexts/snmp_agent_snmpAgentGetEngineBoots.c', 'units': ['../Common/os_port_none.c'], 'lib_entry': False, 'coverage': 'SNMPv3 enabled, actual no-RTOS mutex bodies. Only engineBoots initialized, all int32 values. Separate, exact-self and another context-field output; every null combination and one-past companions on early-error paths. Other fields including mutex/payload remain unwritten. Other RTOS implementations, concurrency and other heap layouts excluded.'}

EVA_CONTEXTS[('snmp/snmp_agent.c', 'snmpAgentSetEngineBoots')] = {'path': 'proof/frama-c/codebase/contexts/snmp_agent_snmpAgentSetEngineBoots.c', 'units': ['../Common/os_port_none.c'], 'lib_entry': False, 'coverage': 'SNMPv3 and actual no-RTOS mutex/clock bodies, host clock branches disabled, identity tick conversion. Initially unwritten context; all int32 boot counts and uint32 ticks. Negative/nonnegative calls separated; null context for all values and one-past context on negative error path. Mutex/payload remain unwritten. Asynchronous ticks, other RTOS backends and other heap layouts excluded.'}

EVA_CONTEXTS[('snmp/snmp_agent_misc.c', 'snmpCreateCommunityEntry')] = {'path': 'proof/frama-c/codebase/contexts/snmp_slot_snmpCreateCommunityEntry.c', 'units': [], 'lib_entry': False, 'coverage': 'Only table status fields initialized, every uint32 status representation retained. Actual 3-slot profile; arbitrary occupancy plus full table, last reusable slot, unused-over-not-ready priority and first-unused controls. Null context also exercised. Other row fields and payload remain unwritten; other heaps and concurrency excluded.'}

EVA_CONTEXTS[('snmp/snmp_agent_usm.c', 'snmpCreateUserEntry')] = {'path': 'proof/frama-c/codebase/contexts/snmp_slot_snmpCreateUserEntry.c', 'units': [], 'lib_entry': False, 'coverage': 'Only table status fields initialized, every uint32 status representation retained. Actual 8-slot profile; arbitrary occupancy plus full table, last reusable slot, unused-over-not-ready priority and first-unused controls. Null context also exercised. Other row fields and payload remain unwritten; other heaps and concurrency excluded.'}

EVA_CONTEXTS[('snmp/snmp_agent_vacm.c', 'snmpCreateGroupEntry')] = {'path': 'proof/frama-c/codebase/contexts/snmp_slot_snmpCreateGroupEntry.c', 'units': [], 'lib_entry': False, 'coverage': 'Only table status fields initialized, every uint32 status representation retained. Actual 8-slot profile; arbitrary occupancy plus full table, last reusable slot, unused-over-not-ready priority and first-unused controls. Null context is invalid for this implementation. Other row fields and payload remain unwritten; other heaps and concurrency excluded.'}

EVA_CONTEXTS[('snmp/snmp_agent_vacm.c', 'snmpCreateAccessEntry')] = {'path': 'proof/frama-c/codebase/contexts/snmp_slot_snmpCreateAccessEntry.c', 'units': [], 'lib_entry': False, 'coverage': 'Only table status fields initialized, every uint32 status representation retained. Actual 8-slot profile; arbitrary occupancy plus full table, last reusable slot, unused-over-not-ready priority and first-unused controls. Null context is invalid for this implementation. Other row fields and payload remain unwritten; other heaps and concurrency excluded.'}

EVA_CONTEXTS[('snmp/snmp_agent_vacm.c', 'snmpCreateViewEntry')] = {'path': 'proof/frama-c/codebase/contexts/snmp_slot_snmpCreateViewEntry.c', 'units': [], 'lib_entry': False, 'coverage': 'Only table status fields initialized, every uint32 status representation retained. Actual 8-slot profile; arbitrary occupancy plus full table, last reusable slot, unused-over-not-ready priority and first-unused controls. Null context is invalid for this implementation. Other row fields and payload remain unwritten; other heaps and concurrency excluded.'}

EVA_CONTEXTS[('lldp/lldp_misc.c', 'lldpDecrementTimer')] = {'path': 'proof/frama-c/codebase/contexts/misc_lldpDecrementTimer.c', 'units': [], 'lib_entry': False, 'coverage': 'All uint_t values plus explicit 0, 1 and UINT_MAX cases in initialized local storage; null and uninitialized pointees violate the entry contract. Other heaps are covered only by the independent contract.'}

EVA_CONTEXTS[('modbus/modbus_client_misc.c', 'modbusClientGetRequestPdu')] = {'path': 'proof/frama-c/codebase/contexts/misc_modbusClientGetRequestPdu.c', 'units': [], 'lib_entry': False, 'coverage': 'Entire automatic ModbusClientContext initially unwritten; returned pointer has the 7-byte header offset and a valid 253-byte payload region. Payload and length remain unwritten. Other layouts are covered only by the independent contract.'}

EVA_CONTEXTS[('mqtt/mqtt_client_misc.c', 'mqttClientChangeState')] = {'path': 'proof/frama-c/codebase/contexts/field_mqttClientChangeState.c', 'units': [], 'lib_entry': False, 'coverage': 'Unwritten context, all unsigned 32-bit enum representations, explicit disconnected and UINT_MAX states; payload/socket remain unwritten. Other allocations covered only by independent contract.'}

EVA_CONTEXTS[('lldp/lldp_misc.c', 'lldpDeleteNeighborEntry')] = {'path': 'proof/frama-c/codebase/contexts/field_lldpDeleteNeighborEntry.c', 'units': [], 'lib_entry': False, 'coverage': 'Initially unwritten neighbor, then arbitrary uint fields and size_t length with arbitrary index/timestamp preserved. Other allocations covered only by independent contract.'}

EVA_CONTEXTS[('lldp/lldp_mgmt.c', 'lldpMgmtGetMsgTxHold')] = {'path': 'proof/frama-c/codebase/contexts/lldp_get_lldpMgmtGetMsgTxHold.c', 'units': [], 'lib_entry': False, 'coverage': 'All source-field values with only that field initialized; separate output, self alias, output alias to another context field; null combinations and one-past companions on early errors. Payload/socket untouched. Other heaps covered only by independent contract.'}

EVA_CONTEXTS[('lldp/lldp_mgmt.c', 'lldpMgmtGetReinitDelay')] = {'path': 'proof/frama-c/codebase/contexts/lldp_get_lldpMgmtGetReinitDelay.c', 'units': [], 'lib_entry': False, 'coverage': 'All source-field values with only that field initialized; separate output, self alias, output alias to another context field; null combinations and one-past companions on early errors. Payload/socket untouched. Other heaps covered only by independent contract.'}

EVA_CONTEXTS[('lldp/lldp_mgmt.c', 'lldpMgmtGetTxDelay')] = {'path': 'proof/frama-c/codebase/contexts/lldp_get_lldpMgmtGetTxDelay.c', 'units': [], 'lib_entry': False, 'coverage': 'All source-field values with only that field initialized; separate output, self alias, output alias to another context field; null combinations and one-past companions on early errors. Payload/socket untouched. Other heaps covered only by independent contract.'}

EVA_CONTEXTS[('lldp/lldp_mgmt.c', 'lldpMgmtGetNotificationInterval')] = {'path': 'proof/frama-c/codebase/contexts/lldp_get_lldpMgmtGetNotificationInterval.c', 'units': [], 'lib_entry': False, 'coverage': 'All source-field values with only that field initialized; separate output, self alias, output alias to another context field; null combinations and one-past companions on early errors. Payload/socket untouched. Other heaps covered only by independent contract.'}

EVA_CONTEXTS[('lldp/lldp_mgmt.c', 'lldpMgmtGetStatsRemTablesLastChangeTime')] = {'path': 'proof/frama-c/codebase/contexts/lldp_get_lldpMgmtGetStatsRemTablesLastChangeTime.c', 'units': [], 'lib_entry': False, 'coverage': 'All source-field values with only that field initialized; separate output, self alias, output alias to another context field; null combinations and one-past companions on early errors. Payload/socket untouched. Other heaps covered only by independent contract.'}

EVA_CONTEXTS[('lldp/lldp_mgmt.c', 'lldpMgmtGetStatsRemTablesInserts')] = {'path': 'proof/frama-c/codebase/contexts/lldp_get_lldpMgmtGetStatsRemTablesInserts.c', 'units': [], 'lib_entry': False, 'coverage': 'All source-field values with only that field initialized; separate output, self alias, output alias to another context field; null combinations and one-past companions on early errors. Payload/socket untouched. Other heaps covered only by independent contract.'}

EVA_CONTEXTS[('lldp/lldp_mgmt.c', 'lldpMgmtGetStatsRemTablesDeletes')] = {'path': 'proof/frama-c/codebase/contexts/lldp_get_lldpMgmtGetStatsRemTablesDeletes.c', 'units': [], 'lib_entry': False, 'coverage': 'All source-field values with only that field initialized; separate output, self alias, output alias to another context field; null combinations and one-past companions on early errors. Payload/socket untouched. Other heaps covered only by independent contract.'}

EVA_CONTEXTS[('lldp/lldp_mgmt.c', 'lldpMgmtGetStatsRemTablesDrops')] = {'path': 'proof/frama-c/codebase/contexts/lldp_get_lldpMgmtGetStatsRemTablesDrops.c', 'units': [], 'lib_entry': False, 'coverage': 'All source-field values with only that field initialized; separate output, self alias, output alias to another context field; null combinations and one-past companions on early errors. Payload/socket untouched. Other heaps covered only by independent contract.'}

EVA_CONTEXTS[('lldp/lldp_mgmt.c', 'lldpMgmtGetStatsRemTablesAgeouts')] = {'path': 'proof/frama-c/codebase/contexts/lldp_get_lldpMgmtGetStatsRemTablesAgeouts.c', 'units': [], 'lib_entry': False, 'coverage': 'All source-field values with only that field initialized; separate output, self alias, output alias to another context field; null combinations and one-past companions on early errors. Payload/socket untouched. Other heaps covered only by independent contract.'}

EVA_CONTEXTS[('lldp/lldp_misc.c', 'lldpCreateNeighborEntry')] = {'path': 'proof/frama-c/codebase/contexts/lldp_neighbor_selector.c', 'units': [], 'lib_entry': False, 'coverage': 'Empty count with unwritten/null/one-past table pointer; three readable rows with arbitrary size_t lengths, full table, last and first vacancy. Only lengths initialized; payload, TTL and unrelated context fields stay unwritten. Independent contract covers arbitrary valid table lengths, not only three rows.'}

EVA_CONTEXTS[('lldp/lldp_mgmt.c', 'lldpMgmtSetReinitDelay')] = {'path': 'proof/frama-c/codebase/contexts/lldp_set_lldpMgmtSetReinitDelay.c', 'units': [], 'lib_entry': False, 'coverage': 'All unsigned input values and all bool_t int representations with initially unwritten context; null and one-past error/validation companions, lower/upper valid endpoints, invalid boundaries, zero and negative commit flags, untouched payload/socket. Other heaps covered only by independent contract.'}

EVA_CONTEXTS[('lldp/lldp_mgmt.c', 'lldpMgmtSetTxDelay')] = {'path': 'proof/frama-c/codebase/contexts/lldp_set_lldpMgmtSetTxDelay.c', 'units': [], 'lib_entry': False, 'coverage': 'All unsigned input values and all bool_t int representations with initially unwritten context; null and one-past error/validation companions, lower/upper valid endpoints, invalid boundaries, zero and negative commit flags, untouched payload/socket. Other heaps covered only by independent contract.'}

EVA_CONTEXTS[('lldp/lldp_mgmt.c', 'lldpMgmtSetNotificationInterval')] = {'path': 'proof/frama-c/codebase/contexts/lldp_set_lldpMgmtSetNotificationInterval.c', 'units': [], 'lib_entry': False, 'coverage': 'All unsigned input values and all bool_t int representations with initially unwritten context; null and one-past error/validation companions, lower/upper valid endpoints, invalid boundaries, zero and negative commit flags, untouched payload/socket. Other heaps covered only by independent contract.'}

EVA_CONTEXTS[('lldp/lldp_misc.c', 'lldpSomethingChangedLocal')] = {'path': 'proof/frama-c/codebase/contexts/lldp_change_flags.c', 'units': [], 'lib_entry': False, 'coverage': 'Empty count with unwritten/null/one-past table pointer; three initially unwritten flags then every bool_t representation. Count/table pointer stable; payload, port context and unrelated context fields untouched. Explicit table/control-field separation. Independent contract covers arbitrary valid unsigned table lengths.'}

EVA_CONTEXTS[('lldp/lldp_mgmt.c', 'lldpMgmtSetMsgTxInterval')] = {'path': 'proof/frama-c/codebase/contexts/lldp_notify_lldpMgmtSetMsgTxInterval.c', 'units': ['lldp/lldp_misc.c'], 'lib_entry': False, 'coverage': 'Actual local-change callee. All unsigned inputs and bool_t representations, separated per range and commit sign. Three ports with unwritten flags; empty context with unwritten table pointer; null and one-past error/validation paths; valid endpoints and preservation controls. Explicit table/control/updated-field separation. Other counts and heaps covered by independent contracts.'}

EVA_CONTEXTS[('lldp/lldp_mgmt.c', 'lldpMgmtSetMsgTxHold')] = {'path': 'proof/frama-c/codebase/contexts/lldp_notify_lldpMgmtSetMsgTxHold.c', 'units': ['lldp/lldp_misc.c'], 'lib_entry': False, 'coverage': 'Actual local-change callee. All unsigned inputs and bool_t representations, separated per range and commit sign. Three ports with unwritten flags; empty context with unwritten table pointer; null and one-past error/validation paths; valid endpoints and preservation controls. Explicit table/control/updated-field separation. Other counts and heaps covered by independent contracts.'}

EVA_CONTEXTS[('igmp/igmp_snooping_misc.c', 'igmpSnoopingGetFloodPorts')] = {'path': 'proof/frama-c/codebase/contexts/igmp_flood_ports.c', 'units': [], 'lib_entry': False, 'coverage': 'All uint count and ingress-port values; only numPorts initialized. Boundaries 0/31/32/UINT_MAX, ingress 0/1/32/33 and untouched table/group pointers. Other heaps covered by independent contract.'}

EVA_CONTEXTS[('igmp/igmp_host_misc.c', 'igmpHostMatchGroup')] = {'path': 'proof/frama-c/codebase/contexts/igmp_host_match.c', 'units': [], 'lib_entry': False, 'coverage': 'All enum state representations and IPv4 address bit patterns; nonmember and wildcard cases with unwritten stored address, explicit matching/different addresses, unrelated flag/timer untouched. Other heaps covered by independent contract.'}

EVA_CONTEXTS[('igmp/igmp_host_misc.c', 'igmpHostFindSrcAddr')] = {'path': 'proof/frama-c/codebase/contexts/igmp_source_lookup.c', 'units': [], 'lib_entry': False, 'coverage': 'Four-source enabled profile: every count 0..capacity and every address bit pattern. Empty prefix leaves addresses unwritten, absent/last/first-duplicate cases, retransmit counter untouched. Other allocations covered by independent contract; other capacities excluded from this checkpoint.'}

EVA_CONTEXTS[('lldp/lldp_mgmt.c', 'lldpMgmtGetAdminStatus')] = {'path': 'proof/frama-c/codebase/contexts/lldp_port_get_lldpMgmtGetAdminStatus.c', 'units': [], 'lib_entry': False, 'coverage': 'Two-port context with arbitrary source-field values and all unsigned indices partitioned into zero/valid/high cases. Separate, self and other-row output aliases; uint32 getters additionally alias the context count. Null/one-past error companions, empty table with unwritten pointer, unchanged payload/port context. Only selected-row field initialization required by independent contract; other table sizes/heaps covered only independently.'}

EVA_CONTEXTS[('lldp/lldp_mgmt.c', 'lldpMgmtGetMibBasicTlvsTxEnable')] = {'path': 'proof/frama-c/codebase/contexts/lldp_port_get_lldpMgmtGetMibBasicTlvsTxEnable.c', 'units': [], 'lib_entry': False, 'coverage': 'Two-port context with arbitrary source-field values and all unsigned indices partitioned into zero/valid/high cases. Separate, self and other-row output aliases; uint32 getters additionally alias the context count. Null/one-past error companions, empty table with unwritten pointer, unchanged payload/port context. Only selected-row field initialization required by independent contract; other table sizes/heaps covered only independently.'}

EVA_CONTEXTS[('lldp/lldp_mgmt.c', 'lldpMgmtGetStatsFramesOutTotal')] = {'path': 'proof/frama-c/codebase/contexts/lldp_port_get_lldpMgmtGetStatsFramesOutTotal.c', 'units': [], 'lib_entry': False, 'coverage': 'Two-port context with arbitrary source-field values and all unsigned indices partitioned into zero/valid/high cases. Separate, self and other-row output aliases; uint32 getters additionally alias the context count. Null/one-past error companions, empty table with unwritten pointer, unchanged payload/port context. Only selected-row field initialization required by independent contract; other table sizes/heaps covered only independently.'}

EVA_CONTEXTS[('lldp/lldp_mgmt.c', 'lldpMgmtGetStatsFramesDiscardedTotal')] = {'path': 'proof/frama-c/codebase/contexts/lldp_port_get_lldpMgmtGetStatsFramesDiscardedTotal.c', 'units': [], 'lib_entry': False, 'coverage': 'Two-port context with arbitrary source-field values and all unsigned indices partitioned into zero/valid/high cases. Separate, self and other-row output aliases; uint32 getters additionally alias the context count. Null/one-past error companions, empty table with unwritten pointer, unchanged payload/port context. Only selected-row field initialization required by independent contract; other table sizes/heaps covered only independently.'}

EVA_CONTEXTS[('lldp/lldp_mgmt.c', 'lldpMgmtGetStatsFramesInErrorsTotal')] = {'path': 'proof/frama-c/codebase/contexts/lldp_port_get_lldpMgmtGetStatsFramesInErrorsTotal.c', 'units': [], 'lib_entry': False, 'coverage': 'Two-port context with arbitrary source-field values and all unsigned indices partitioned into zero/valid/high cases. Separate, self and other-row output aliases; uint32 getters additionally alias the context count. Null/one-past error companions, empty table with unwritten pointer, unchanged payload/port context. Only selected-row field initialization required by independent contract; other table sizes/heaps covered only independently.'}

EVA_CONTEXTS[('lldp/lldp_mgmt.c', 'lldpMgmtGetStatsFramesInTotal')] = {'path': 'proof/frama-c/codebase/contexts/lldp_port_get_lldpMgmtGetStatsFramesInTotal.c', 'units': [], 'lib_entry': False, 'coverage': 'Two-port context with arbitrary source-field values and all unsigned indices partitioned into zero/valid/high cases. Separate, self and other-row output aliases; uint32 getters additionally alias the context count. Null/one-past error companions, empty table with unwritten pointer, unchanged payload/port context. Only selected-row field initialization required by independent contract; other table sizes/heaps covered only independently.'}

EVA_CONTEXTS[('lldp/lldp_mgmt.c', 'lldpMgmtGetStatsTLVsDiscardedTotal')] = {'path': 'proof/frama-c/codebase/contexts/lldp_port_get_lldpMgmtGetStatsTLVsDiscardedTotal.c', 'units': [], 'lib_entry': False, 'coverage': 'Two-port context with arbitrary source-field values and all unsigned indices partitioned into zero/valid/high cases. Separate, self and other-row output aliases; uint32 getters additionally alias the context count. Null/one-past error companions, empty table with unwritten pointer, unchanged payload/port context. Only selected-row field initialization required by independent contract; other table sizes/heaps covered only independently.'}

EVA_CONTEXTS[('lldp/lldp_mgmt.c', 'lldpMgmtGetStatsTLVsUnrecognizedTotal')] = {'path': 'proof/frama-c/codebase/contexts/lldp_port_get_lldpMgmtGetStatsTLVsUnrecognizedTotal.c', 'units': [], 'lib_entry': False, 'coverage': 'Two-port context with arbitrary source-field values and all unsigned indices partitioned into zero/valid/high cases. Separate, self and other-row output aliases; uint32 getters additionally alias the context count. Null/one-past error companions, empty table with unwritten pointer, unchanged payload/port context. Only selected-row field initialization required by independent contract; other table sizes/heaps covered only independently.'}

EVA_CONTEXTS[('lldp/lldp_mgmt.c', 'lldpMgmtGetStatsAgeoutsTotal')] = {'path': 'proof/frama-c/codebase/contexts/lldp_port_get_lldpMgmtGetStatsAgeoutsTotal.c', 'units': [], 'lib_entry': False, 'coverage': 'Two-port context with arbitrary source-field values and all unsigned indices partitioned into zero/valid/high cases. Separate, self and other-row output aliases; uint32 getters additionally alias the context count. Null/one-past error companions, empty table with unwritten pointer, unchanged payload/port context. Only selected-row field initialization required by independent contract; other table sizes/heaps covered only independently.'}

EVA_CONTEXTS[('lldp/lldp_mgmt.c', 'lldpMgmtGetNotificationEnable')] = {'path': 'proof/frama-c/codebase/contexts/lldp_notification_get.c', 'units': [], 'lib_entry': False, 'coverage': 'All unsigned indices and bool_t field representations; selected indices partitioned. Separate/self/other-row/running-field output aliases. Null outputs only on no-dereference error paths; valid selected ports require writable output. Null context returns WRITE_FAILED as implemented; empty pointer and unrelated fields remain unwritten. Other tables/heaps covered independently.'}

EVA_CONTEXTS[('lldp/lldp_mgmt.c', 'lldpMgmtSetNotificationEnable')] = {'path': 'proof/frama-c/codebase/contexts/lldp_notification_set.c', 'units': [], 'lib_entry': False, 'coverage': 'All unsigned indices, all bool_t values/commit flags, initially unwritten old fields. Indices and commit signs partitioned; exact INT_MIN/INT_MAX stores, validation preserves fields, zero/high/null error paths and one-past zero-index context. Empty table pointer and unrelated fields remain unwritten. Readable table required on valid-index validation because pointer is computed before commit test.'}

EVA_CONTEXTS[('lldp/lldp_mgmt.c', 'lldpMgmtSetAdminStatus')] = {'path': 'proof/frama-c/codebase/contexts/lldp_port_set_lldpMgmtSetAdminStatus.c', 'units': ['lldp/lldp_misc.c'], 'lib_entry': False, 'coverage': 'Actual local-change helper; all unsigned indices, enum/byte values, signed commit values. Two-row contexts partition index/validity/commit; unwritten old fields, null/zero/high/invalid-status paths and validation preservation. Table separated only from context count/pointer. Independent proof covers arbitrary count.'}

EVA_CONTEXTS[('lldp/lldp_mgmt.c', 'lldpMgmtSetBasicTlvFilter')] = {'path': 'proof/frama-c/codebase/contexts/lldp_port_set_lldpMgmtSetBasicTlvFilter.c', 'units': ['lldp/lldp_misc.c'], 'lib_entry': False, 'coverage': 'Actual local-change helper; all unsigned indices, enum/byte values, signed commit values. Two-row contexts partition index/validity/commit; unwritten old fields, null/zero/high/invalid-status paths and validation preservation. Table separated only from context count/pointer. Independent proof covers arbitrary count.'}

EVA_CONTEXTS[('ipv4/ipv4_multicast.c', 'ipv4FindSrcAddr')] = {'path': 'proof/frama-c/codebase/contexts/ipv4_source_lookup.c', 'units': [], 'lib_entry': False, 'coverage': 'Actual body, initialized fields only. Lookup: four-source profile, every count/address with separate count call sites; empty unwritten entries, absent/last/first duplicate and count preservation. Delete: unwritten old address and arbitrary address/anySourceRefCount, exact zero and anySourceRefCount preservation.'}

EVA_CONTEXTS[('ipv4/ipv4_multicast.c', 'ipv4DeleteMulticastFilterEntry')] = {'path': 'proof/frama-c/codebase/contexts/ipv4_filter_delete.c', 'units': [], 'lib_entry': False, 'coverage': 'Actual body, initialized fields only. Lookup: four-source profile, every count/address with separate count call sites; empty unwritten entries, absent/last/first duplicate and count preservation. Delete: unwritten old address and arbitrary address/anySourceRefCount, exact zero and anySourceRefCount preservation.'}

EVA_CONTEXTS[('ipv4/ipv4_multicast.c', 'ipv4AddSrcAddr')] = {'path': 'proof/frama-c/codebase/contexts/ipv4_source_add.c', 'units': [], 'lib_entry': False, 'coverage': 'Capacity four: every count 0..4, prefixes 1..n, arbitrary requested address partitioned into each duplicate and absent. Actual verified lookup callee, unwritten inactive tail, duplicate/full/append and prefix preservation controls. Arbitrary existing arrays and other heaps belong to independent contract, not this bounded context.'}

EVA_CONTEXTS[('ipv4/ipv4_multicast.c', 'ipv4RemoveSrcAddr')] = {'path': 'proof/frama-c/codebase/contexts/ipv4_source_remove.c', 'units': [], 'lib_entry': False, 'coverage': 'Capacity four, every count and removal position on fixed ascending prefixes, all absent addresses via zero/high ranges, unwritten inactive tail, duplicate-first control. Arbitrary arrays remain covered by independent contract, not this bounded context.'}

EVA_CONTEXTS[('ipv4/ipv4_multicast.c', 'ipv4CompareSrcAddrLists')] = {'path': 'proof/frama-c/codebase/contexts/ipv4_source_compare.c', 'units': [], 'lib_entry': False, 'coverage': 'Capacity four, every pair of counts 0..4, arbitrary initialized equal-count prefixes, unwritten addresses when counts differ; UINT_MAX unequal count, empty, self-alias, reorder and duplicate asymmetry/cardinality controls. Actual verified lookup callee; exact implemented one-way inclusion, not general set equality.'}

EVA_CONTEXTS[('ipv4/ipv4_multicast.c', 'ipv4CompareSrcAddrLists')]['units'] = ['proof/frama-c/codebase/strategies/ipv4_source_membership.c']

EVA_CONTEXTS[('ipv4/ipv4_multicast.c', 'ipv4FindMulticastFilterEntry')] = {'path': 'proof/frama-c/codebase/contexts/ipv4_filter_lookup.c', 'units': [], 'lib_entry': False, 'coverage': 'Four-entry table, arbitrary addresses/search values, absent/final/first duplicate and zero-address cases; only address fields initialized, count/source/context metadata untouched. Independent contract promises readable returned storage, no writes.'}

EVA_CONTEXTS[('ipv4/ipv4_multicast.c', 'ipv4CreateMulticastFilterEntry')] = {'path': 'proof/frama-c/codebase/contexts/ipv4_filter_create.c', 'units': [], 'lib_entry': False, 'coverage': 'Four-entry table, each vacancy position and full case, every requested address value including zero; initially unwritten metadata and source arrays. Exact selected initialization, other-row address/metadata and context controls. Independent contract covers arbitrary existing address patterns; broad column frames permit the five updated fields only.'}

EVA_CONTEXTS[('ipv4/ipv4_multicast.c', 'ipv4MapMulticastAddrToMac')] = {'path': 'proof/frama-c/codebase/contexts/ipv4_mac.c', 'units': [], 'lib_entry': False, 'coverage': 'All uint32 address patterns partitioned into multicast and both invalid ranges, initially unwritten output, null output and non-dereferenceable one-past output for invalid addresses; low/high boundary mappings. x86_64 little-endian configuration.'}

EVA_CONTEXTS[('ipv4/ipv4_multicast.c', 'ipv4MapMulticastAddrToMac')]['coverage'] = 'Every uint32 address via 256 first-byte call sites and arbitrary upper 24 bits, plus null output for all addresses. All 240 invalid first bytes use one-past output; all 16 valid first bytes use writable storage. Little-endian x86_64 context.'

EVA_CONTEXTS[('ipv6/ipv6_multicast.c', 'ipv6MapMulticastAddrToMac')] = {'path': 'proof/frama-c/codebase/contexts/ipv6_mac.c', 'units': [], 'lib_entry': False, 'coverage': 'Every first-byte class and arbitrary four-byte suffix, unwritten irrelevant bytes and output, null/one-past output on invalid class; same-base and offset-12 overlap controls. No input/output separation required for safety and initialization; exact old-suffix mapping conditional on unmodified source bytes.'}

EVA_CONTEXTS[('igmp/igmp_common.c', 'igmpDecodeFloatingPointValue')] = {'path': 'proof/frama-c/codebase/contexts/decode_igmpDecodeFloatingPointValue.c', 'units': [], 'lib_entry': False, 'coverage': 'Every 8-bit code, including codes with the top bit clear; zero, lower-half maximum, upper-half minimum and maximum controls. Actual helper always decodes floating representation, ignoring the highest bit; no linear-code threshold is enforced inside it.'}

EVA_CONTEXTS[('mld/mld_common.c', 'mldDecodeFloatingPointValue8')] = {'path': 'proof/frama-c/codebase/contexts/decode_mldDecodeFloatingPointValue8.c', 'units': [], 'lib_entry': False, 'coverage': 'Every 8-bit code, including codes with the top bit clear; zero, lower-half maximum, upper-half minimum and maximum controls. Actual helper always decodes floating representation, ignoring the highest bit; no linear-code threshold is enforced inside it.'}

EVA_CONTEXTS[('mld/mld_common.c', 'mldDecodeFloatingPointValue16')] = {'path': 'proof/frama-c/codebase/contexts/decode_mldDecodeFloatingPointValue16.c', 'units': [], 'lib_entry': False, 'coverage': 'Every 16-bit code, including codes with the top bit clear; zero, lower-half maximum, upper-half minimum and maximum controls. Actual helper always decodes floating representation, ignoring the highest bit; no linear-code threshold is enforced inside it.'}

EVA_CONTEXTS[('ipv6/ipv6_misc.c', 'ipv6GetMulticastAddrScope')] = {'path': 'proof/frama-c/codebase/contexts/ipv6_multicast_scope.c', 'units': [], 'lib_entry': False, 'coverage': 'All 256 scope/flag bytes, only byte 1 initialized; reserved low/high flag patterns, global and zero controls. First and final address bytes remain unwritten; the helper does not validate multicast class.'}

EVA_CONTEXTS[('igmp/igmp_common.c', 'igmpDecodeFloatingPointValue')]["units"] = ['proof/frama-c/codebase/strategies/multicast_decode.c']

EVA_CONTEXTS[('mld/mld_common.c', 'mldDecodeFloatingPointValue8')]["units"] = ['proof/frama-c/codebase/strategies/multicast_decode.c']

EVA_CONTEXTS[('mld/mld_common.c', 'mldDecodeFloatingPointValue16')]["units"] = ['proof/frama-c/codebase/strategies/multicast_decode.c']

EVA_CONTEXTS[('igmp/igmp_host_misc.c', 'igmpHostFindGroup')] = {'path': 'proof/frama-c/codebase/contexts/selector_igmpHostFindGroup.c', 'units': [], 'lib_entry': False, 'coverage': 'Fixed four-entry host table. All state/address representations in arbitrary-data calls; inactive addresses unwritten, exact zero address, last and first duplicate controls.  Readable returned storage only; no writes/callees/separation.'}

EVA_CONTEXTS[('igmp/igmp_router_misc.c', 'igmpRouterFindGroup')] = {'path': 'proof/frama-c/codebase/contexts/selector_igmpRouterFindGroup.c', 'units': [], 'lib_entry': False, 'coverage': 'Arbitrary uint group count in independent contract; context counts 0,1,2,3 with zero allowing an unwritten, null or one-past group pointer. All state/address representations in arbitrary-data calls; inactive addresses unwritten, exact zero address, last and first duplicate controls.  Readable returned storage only; no writes/callees/separation.'}

EVA_CONTEXTS[('igmp/igmp_snooping_misc.c', 'igmpSnoopingFindGroup')] = {'path': 'proof/frama-c/codebase/contexts/selector_igmpSnoopingFindGroup.c', 'units': [], 'lib_entry': False, 'coverage': 'Arbitrary uint group count in independent contract; context counts 0,1,2,3 with zero allowing an unwritten, null or one-past group pointer. All state/address representations/port values in arbitrary-data calls; inactive addresses unwritten, exact zero address, last and first duplicate controls. Unwritten ports for nonmatching addresses and explicit port mismatch. Readable returned storage only; no writes/callees/separation.'}

EVA_CONTEXTS[('igmp/igmp_host_misc.c', 'igmpHostGetGroupRetransmitStatus')] = {'path': 'proof/frama-c/codebase/contexts/retransmit_igmpHostGetGroupRetransmitStatus.c', 'units': [], 'lib_entry': False, 'coverage': 'All unsigned counter/count values, no source-capacity bound needed because no source element is read. Positive retransmit skips unwritten allow/block; positive allow skips unwritten block; positive block and all zero controls. Unrelated group fields and source arrays remain unwritten. No writes or callees.'}

EVA_CONTEXTS[('mld/mld_node_misc.c', 'mldNodeGetGroupRetransmitStatus')] = {'path': 'proof/frama-c/codebase/contexts/retransmit_mldNodeGetGroupRetransmitStatus.c', 'units': [], 'lib_entry': False, 'coverage': 'All unsigned counter/count values, no source-capacity bound needed because no source element is read. Positive retransmit skips unwritten allow/block; positive allow skips unwritten block; positive block and all zero controls. Unrelated group fields and source arrays remain unwritten. No writes or callees.'}

EVA_CONTEXTS[('igmp/igmp_host_misc.c', 'igmpHostGetRetransmitStatus')] = {'path': 'proof/frama-c/codebase/contexts/retransmit_scan_igmpHostGetRetransmitStatus.c', 'units': [], 'lib_entry': False, 'coverage': 'Arbitrary state representations and unsigned counters/counts in every configured row. Special inactive counters unwritten, first and last active branches, ALLOW/BLOCK short-circuit controls and no retransmission. Actual group helper bodies; no source-array reads, writes or separation.'}

EVA_CONTEXTS[('mld/mld_node_misc.c', 'mldNodeGetRetransmitStatus')] = {'path': 'proof/frama-c/codebase/contexts/retransmit_scan_mldNodeGetRetransmitStatus.c', 'units': [], 'lib_entry': False, 'coverage': 'Arbitrary state representations and unsigned counters/counts in every configured row. Special inactive counters unwritten, first and last active branches, ALLOW/BLOCK short-circuit controls and no retransmission. Actual group helper bodies; no source-array reads, writes or separation.'}

EVA_CONTEXTS[('igmp/igmp_host_misc.c', 'igmpHostAddSrcAddr')] = {'path': 'proof/frama-c/codebase/contexts/igmp_source_add.c', 'units': [], 'lib_entry': False, 'coverage': 'Capacity four, every count 0..4, addresses 1..n and all requested addresses partitioned into individual duplicates, absent zero and absent high range. Existing retransmission counters deliberately unwritten, preserved on duplicates and for old prefix on append. Actual lookup body, appended counter/addr and untouched tail controls. Arbitrary preexisting address arrays belong to independent contract.'}

EVA_CONTEXTS[('igmp/igmp_host_misc.c', 'igmpHostRemoveSrcAddr')] = {'path': 'proof/frama-c/codebase/contexts/igmp_source_remove.c', 'units': [], 'lib_entry': False, 'coverage': 'Capacity four, every count and removal position on ascending address prefixes with distinct counters, all absent addresses via zero/high ranges, unwritten inactive tail, duplicate-first control with paired counters. Active records fully initialized. Arbitrary arrays remain covered by independent contract.'}

EVA_CONTEXTS[('igmp/igmp_host_misc.c', 'igmpHostDecGroupRetransmitCounters')] = {'path': 'proof/frama-c/codebase/contexts/igmp_source_decrement.c', 'units': [], 'lib_entry': False, 'coverage': 'Arbitrary positive group counter with list metadata unwritten. Zero group counter, both lists at each count 0..4, fixed distinct addresses and counters 0,1,2,UINT_MAX; expected removals/decrements and untouched tail. Duplicate-address control follows actual first-match removal behavior. Independent contract covers arbitrary valid list values; no exact filtering claim for duplicate lists.'}

EVA_CONTEXTS[('mld/mld_node_misc.c', 'mldNodeFindSrcAddr')] = {'path': 'proof/frama-c/codebase/contexts/mld_source_lookup.c', 'units': [], 'lib_entry': False, 'coverage': 'Capacity four, zero count with NULL/one-past search pointer and unwritten array; arbitrary initialized address bytes at full count; every count/position on distinct byte patterns, aliases to last row, all-255 duplicate and first-byte mismatch. Counters/inactive tail unwritten. Uses existing memcmp specification/builtin, not a separately verified libc implementation.'}

EVA_CONTEXTS[('igmp/igmp_host_misc.c', 'igmpHostDeleteGroup')] = {'path': 'proof/frama-c/codebase/contexts/delete_igmpHostDeleteGroup.c', 'units': [], 'lib_entry': False, 'coverage': 'Default proof profile leaves IGMP_TRACE_LEVEL undefined, so debug arguments are omitted. Unwritten entire group and arbitrary prior state; exact inactive state and initialization, unrelated address/counter/flag/timer/filter count still unwritten. Explicit trace configurations excluded, no changes to executable C or logging defines.'}

EVA_CONTEXTS[('mld/mld_node_misc.c', 'mldNodeDeleteGroup')] = {'path': 'proof/frama-c/codebase/contexts/delete_mldNodeDeleteGroup.c', 'units': [], 'lib_entry': False, 'coverage': 'Default proof profile leaves MLD_TRACE_LEVEL undefined, so debug arguments are omitted. Unwritten entire group and arbitrary prior state; exact inactive state and initialization, unrelated address/counter/flag/timer/filter count still unwritten. Explicit trace configurations excluded, no changes to executable C or logging defines.'}

EVA_CONTEXTS[('igmp/igmp_host_misc.c', 'igmpHostFlushUnusedGroups')] = {'path': 'proof/frama-c/codebase/contexts/group_flush_igmpHostFlushUnusedGroups.c', 'units': [], 'lib_entry': False, 'coverage': 'Nine alternative cases retain arbitrary states/counters/modes/counts, all inactive rows, each short-circuit branch and first/last deletion, with no source-count capacity restriction. Skipped fields, addresses and source arrays remain unwritten. Actual group-status and deletion bodies; subsystem trace macro undefined as in native profile; explicitly defined tracing excluded. Supplemental replay validates MLD union controls in Eva and omits only those two already-Valid assertions from an executable-identical Typed WP view.'}

EVA_CONTEXTS[('mld/mld_node_misc.c', 'mldNodeFlushUnusedGroups')] = {'path': 'proof/frama-c/codebase/contexts/group_flush_mldNodeFlushUnusedGroups.c', 'units': [], 'lib_entry': False, 'coverage': 'Nine alternative cases retain arbitrary states/counters/modes/counts, all inactive rows, each short-circuit branch and first/last deletion, with no source-count capacity restriction. Skipped fields, addresses and source arrays remain unwritten. Actual group-status and deletion bodies; subsystem trace macro undefined as in native profile; explicitly defined tracing excluded. Supplemental replay validates MLD union controls in Eva and omits only those two already-Valid assertions from an executable-identical Typed WP view.'}

EVA_CONTEXTS[('igmp/igmp_host_misc.c', 'igmpHostChangeCompatibilityMode')] = {'path': 'proof/frama-c/codebase/contexts/compatibility_igmpHostChangeCompatibilityMode.c', 'units': ['core/net_misc.c'], 'lib_entry': False, 'coverage': 'Five alternative cases with arbitrary mode/state/filter-mode/count representations; old counters, timer flags and source arrays may be unwritten. All inactive, EXCLUDE with unwritten count, nonempty INCLUDE and simultaneous first/last empty INCLUDE removal. Actual netStopTimer and flush/group helper bodies. Existing undefined trace macro profile only; no source count capacity restriction. Supplemental WP retains the actual timer body in an isolated unit to exclude unrelated ancillary constant initializers; the original Eva run retains the full core unit. Two MLD union controls remain validated by Eva.'}

EVA_CONTEXTS[('mld/mld_node_misc.c', 'mldNodeChangeCompatibilityMode')] = {'path': 'proof/frama-c/codebase/contexts/compatibility_mldNodeChangeCompatibilityMode.c', 'units': ['core/net_misc.c'], 'lib_entry': False, 'coverage': 'Five alternative cases with arbitrary mode/state/filter-mode/count representations; old counters, timer flags and source arrays may be unwritten. All inactive, EXCLUDE with unwritten count, nonempty INCLUDE and simultaneous first/last empty INCLUDE removal. Actual netStopTimer and flush/group helper bodies. Existing undefined trace macro profile only; no source count capacity restriction. Supplemental WP retains the actual timer body in an isolated unit to exclude unrelated ancillary constant initializers; the original Eva run retains the full core unit. Two MLD union controls remain validated by Eva.'}

EVA_CONTEXTS[('mibs/snmp_mib_impl.c', 'snmpMibLoad')] = {'path': 'proof/frama-c/codebase/contexts/mib_binding_snmpMibLoad.c', 'units': ['mibs/snmp_mib_module.c'], 'lib_entry': False, 'coverage': 'Actual MIB global definition and module objects linked. NULL, unwritten context storage, aligned one-past context pointer and self-reference into the MIB base; pointee contents never read. Load stores the supplied pointer; unload ignores its argument and clears the slot. Unrelated metadata arbitrary and preserved where present. Compile-time alignment control for the self-reference case; no separation requirement.'}

EVA_CONTEXTS[('mibs/snmp_mib_impl.c', 'snmpMibUnload')] = {'path': 'proof/frama-c/codebase/contexts/mib_binding_snmpMibUnload.c', 'units': ['mibs/snmp_mib_module.c'], 'lib_entry': False, 'coverage': 'Actual MIB global definition and module objects linked. NULL, unwritten context storage, aligned one-past context pointer and self-reference into the MIB base; pointee contents never read. Load stores the supplied pointer; unload ignores its argument and clears the slot. Unrelated metadata arbitrary and preserved where present. Compile-time alignment control for the self-reference case; no separation requirement.'}

EVA_CONTEXTS[('mibs/snmp_usm_mib_impl.c', 'snmpUsmMibLoad')] = {'path': 'proof/frama-c/codebase/contexts/mib_binding_snmpUsmMibLoad.c', 'units': ['mibs/snmp_usm_mib_module.c'], 'lib_entry': False, 'coverage': 'Actual MIB global definition and module objects linked. NULL, unwritten context storage, aligned one-past context pointer and self-reference into the MIB base; pointee contents never read. Load stores the supplied pointer; unload ignores its argument and clears the slot. Unrelated metadata arbitrary and preserved where present. Compile-time alignment control for the self-reference case; no separation requirement.'}

EVA_CONTEXTS[('mibs/snmp_usm_mib_impl.c', 'snmpUsmMibUnload')] = {'path': 'proof/frama-c/codebase/contexts/mib_binding_snmpUsmMibUnload.c', 'units': ['mibs/snmp_usm_mib_module.c'], 'lib_entry': False, 'coverage': 'Actual MIB global definition and module objects linked. NULL, unwritten context storage, aligned one-past context pointer and self-reference into the MIB base; pointee contents never read. Load stores the supplied pointer; unload ignores its argument and clears the slot. Unrelated metadata arbitrary and preserved where present. Compile-time alignment control for the self-reference case; no separation requirement.'}

EVA_CONTEXTS[('mibs/snmp_vacm_mib_impl.c', 'snmpVacmMibLoad')] = {'path': 'proof/frama-c/codebase/contexts/mib_binding_snmpVacmMibLoad.c', 'units': ['mibs/snmp_vacm_mib_module.c'], 'lib_entry': False, 'coverage': 'Actual MIB global definition and module objects linked. NULL, unwritten context storage, aligned one-past context pointer and self-reference into the MIB base; pointee contents never read. Load stores the supplied pointer; unload ignores its argument and clears the slot. Unrelated metadata arbitrary and preserved where present. Compile-time alignment control for the self-reference case; no separation requirement.'}

EVA_CONTEXTS[('mibs/snmp_vacm_mib_impl.c', 'snmpVacmMibUnload')] = {'path': 'proof/frama-c/codebase/contexts/mib_binding_snmpVacmMibUnload.c', 'units': ['mibs/snmp_vacm_mib_module.c'], 'lib_entry': False, 'coverage': 'Actual MIB global definition and module objects linked. NULL, unwritten context storage, aligned one-past context pointer and self-reference into the MIB base; pointee contents never read. Load stores the supplied pointer; unload ignores its argument and clears the slot. Unrelated metadata arbitrary and preserved where present. Compile-time alignment control for the self-reference case; no separation requirement.'}

EVA_CONTEXTS[('mibs/snmp_community_mib_impl.c', 'snmpCommunityMibLoad')] = {'path': 'proof/frama-c/codebase/contexts/mib_binding_snmpCommunityMibLoad.c', 'units': ['mibs/snmp_community_mib_module.c'], 'lib_entry': False, 'coverage': 'Actual MIB global definition and module objects linked. NULL, unwritten context storage, aligned one-past context pointer and self-reference into the MIB base; pointee contents never read. Load stores the supplied pointer; unload ignores its argument and clears the slot. Unrelated metadata arbitrary and preserved where present. Compile-time alignment control for the self-reference case; no separation requirement.'}

EVA_CONTEXTS[('mibs/snmp_community_mib_impl.c', 'snmpCommunityMibUnload')] = {'path': 'proof/frama-c/codebase/contexts/mib_binding_snmpCommunityMibUnload.c', 'units': ['mibs/snmp_community_mib_module.c'], 'lib_entry': False, 'coverage': 'Actual MIB global definition and module objects linked. NULL, unwritten context storage, aligned one-past context pointer and self-reference into the MIB base; pointee contents never read. Load stores the supplied pointer; unload ignores its argument and clears the slot. Unrelated metadata arbitrary and preserved where present. Compile-time alignment control for the self-reference case; no separation requirement.'}

EVA_CONTEXTS[('mibs/snmp_framework_mib_impl.c', 'snmpFrameworkMibLoad')] = {'path': 'proof/frama-c/codebase/contexts/mib_binding_snmpFrameworkMibLoad.c', 'units': ['mibs/snmp_framework_mib_module.c'], 'lib_entry': False, 'coverage': 'Actual MIB global definition and module objects linked. NULL, unwritten context storage, aligned one-past context pointer and self-reference into the MIB base; pointee contents never read. Load stores the supplied pointer; unload ignores its argument and clears the slot. Unrelated metadata arbitrary and preserved where present. Compile-time alignment control for the self-reference case; no separation requirement.'}

EVA_CONTEXTS[('mibs/snmp_framework_mib_impl.c', 'snmpFrameworkMibUnload')] = {'path': 'proof/frama-c/codebase/contexts/mib_binding_snmpFrameworkMibUnload.c', 'units': ['mibs/snmp_framework_mib_module.c'], 'lib_entry': False, 'coverage': 'Actual MIB global definition and module objects linked. NULL, unwritten context storage, aligned one-past context pointer and self-reference into the MIB base; pointee contents never read. Load stores the supplied pointer; unload ignores its argument and clears the slot. Unrelated metadata arbitrary and preserved where present. Compile-time alignment control for the self-reference case; no separation requirement.'}

EVA_CONTEXTS[('coap/coap_client_misc.c', 'coapClientGenerateMessageId')] = {'path': 'proof/frama-c/codebase/contexts/coap_message_id.c', 'units': ['../Common/cpu_endian.c'], 'lib_entry': False, 'coverage': 'Actual byte-swap helper; arbitrary 16-bit identifier, zero and wraparound, exact overlap of identifier fields; unrelated context/header fields unwritten. No separation requirement; exact independent outputs conditional on separation.'}

EVA_CONTEXTS[('ipv6/ipv6_multicast.c', 'ipv6DeleteMulticastFilterEntry')] = {'path': 'proof/frama-c/codebase/contexts/ipv6_filter_delete.c', 'units': ['ipv6/ipv6.c'], 'lib_entry': False, 'coverage': 'Actual unspecified-address global definition. Completely unwritten entry, or arbitrary address bytes and reference count; unrelated metadata and source bytes unwritten. Exact zero-address and preservation controls; no separation requirement.'}

EVA_CONTEXTS[('modbus/modbus_client.c', 'modbusClientSetTimeout')] = {'path': 'proof/frama-c/codebase/contexts/modbus_fields_modbusClientSetTimeout.c', 'units': [], 'lib_entry': False, 'coverage': 'NULL context, arbitrary scalar values and endpoints, or NULL/live/unwritten/one-past interface pointers. Target field initially unwritten; arbitrary transaction ID preserved and payload unwritten. No callees or pointee/separation requirements.'}

EVA_CONTEXTS[('modbus/modbus_client.c', 'modbusClientSetUnitId')] = {'path': 'proof/frama-c/codebase/contexts/modbus_fields_modbusClientSetUnitId.c', 'units': [], 'lib_entry': False, 'coverage': 'NULL context, arbitrary scalar values and endpoints, or NULL/live/unwritten/one-past interface pointers. Target field initially unwritten; arbitrary transaction ID preserved and payload unwritten. No callees or pointee/separation requirements.'}

EVA_CONTEXTS[('modbus/modbus_client.c', 'modbusClientBindToInterface')] = {'path': 'proof/frama-c/codebase/contexts/modbus_fields_modbusClientBindToInterface.c', 'units': [], 'lib_entry': False, 'coverage': 'NULL context, arbitrary scalar values and endpoints, or NULL/live/unwritten/one-past interface pointers. Target field initially unwritten; arbitrary transaction ID preserved and payload unwritten. No callees or pointee/separation requirements.'}

EVA_CONTEXTS[('ipv4/ipv4.c', 'ipv4SetSubnetMaskEx')] = {'path': 'proof/frama-c/codebase/contexts/ipv4_setter_ipv4SetSubnetMaskEx.c', 'units': ['core/net.c', '../Common/os_port_none.c'], 'lib_entry': False, 'coverage': 'Actual core locks and no-RTOS mutex bodies. NULL and one-past interface early errors, arbitrary uint index and address/mask, every valid slot, multicast rejection where implemented, zero/all-ones success. Only network pointer and identification initialized; target field, mutex and unrelated metadata may be unwritten. No separation requirement.'}

EVA_CONTEXTS[('ipv4/ipv4.c', 'ipv4SetDefaultGatewayEx')] = {'path': 'proof/frama-c/codebase/contexts/ipv4_setter_ipv4SetDefaultGatewayEx.c', 'units': ['core/net.c', '../Common/os_port_none.c'], 'lib_entry': False, 'coverage': 'Actual core locks and no-RTOS mutex bodies. NULL and one-past interface early errors, arbitrary uint index and address/mask, every valid slot, multicast rejection where implemented, zero/all-ones success. Only network pointer and identification initialized; target field, mutex and unrelated metadata may be unwritten. No separation requirement.'}

EVA_CONTEXTS[('ipv4/ipv4.c', 'ipv4SetDnsServer')] = {'path': 'proof/frama-c/codebase/contexts/ipv4_setter_ipv4SetDnsServer.c', 'units': ['core/net.c', '../Common/os_port_none.c'], 'lib_entry': False, 'coverage': 'Actual core locks and no-RTOS mutex bodies. NULL and one-past interface early errors, arbitrary uint index and address/mask, every valid slot, multicast rejection where implemented, zero/all-ones success. Only network pointer and identification initialized; target field, mutex and unrelated metadata may be unwritten. No separation requirement.'}

EVA_CONTEXTS[('core/net.c', 'netSetInterfaceId')] = {'path': 'proof/frama-c/codebase/contexts/net_field_setter_netSetInterfaceId.c', 'units': ['../Common/os_port_none.c'], 'lib_entry': False, 'coverage': 'Actual core locks and no-RTOS mutex bodies. NULL interface; all uint32 IDs and endpoints, or NULL/live/unwritten/one-past driver pointers and one-past interface with NULL driver. Old target field, driver contents and mutex may be unwritten; arbitrary link-speed marker and name byte preserved. No pointee validity/initialization or separation requirements.'}

EVA_CONTEXTS[('core/net.c', 'netSetDriver')] = {'path': 'proof/frama-c/codebase/contexts/net_field_setter_netSetDriver.c', 'units': ['../Common/os_port_none.c'], 'lib_entry': False, 'coverage': 'Actual core locks and no-RTOS mutex bodies. NULL interface; all uint32 IDs and endpoints, or NULL/live/unwritten/one-past driver pointers and one-past interface with NULL driver. Old target field, driver contents and mutex may be unwritten; arbitrary link-speed marker and name byte preserved. No pointee validity/initialization or separation requirements.'}

EVA_CONTEXTS[('core/net.c', 'netSetSpiDriver')] = {'path': 'proof/frama-c/codebase/contexts/net_field_setter_netSetSpiDriver.c', 'units': ['../Common/os_port_none.c'], 'lib_entry': False, 'coverage': 'Actual core locks and no-RTOS mutex bodies. NULL interface; all uint32 IDs and endpoints, or NULL/live/unwritten/one-past driver pointers and one-past interface with NULL driver. Old target field, driver contents and mutex may be unwritten; arbitrary link-speed marker and name byte preserved. No pointee validity/initialization or separation requirements.'}

EVA_CONTEXTS[('core/net.c', 'netSetUartDriver')] = {'path': 'proof/frama-c/codebase/contexts/net_field_setter_netSetUartDriver.c', 'units': ['../Common/os_port_none.c'], 'lib_entry': False, 'coverage': 'Actual core locks and no-RTOS mutex bodies. NULL interface; all uint32 IDs and endpoints, or NULL/live/unwritten/one-past driver pointers and one-past interface with NULL driver. Old target field, driver contents and mutex may be unwritten; arbitrary link-speed marker and name byte preserved. No pointee validity/initialization or separation requirements.'}

EVA_CONTEXTS[('core/net.c', 'netSetExtIntDriver')] = {'path': 'proof/frama-c/codebase/contexts/net_field_setter_netSetExtIntDriver.c', 'units': ['../Common/os_port_none.c'], 'lib_entry': False, 'coverage': 'Actual core locks and no-RTOS mutex bodies. NULL interface; all uint32 IDs and endpoints, or NULL/live/unwritten/one-past driver pointers and one-past interface with NULL driver. Old target field, driver contents and mutex may be unwritten; arbitrary link-speed marker and name byte preserved. No pointee validity/initialization or separation requirements.'}

EVA_CONTEXTS[('ipv4/ipv4.c', 'ipv4GetHostAddrEx')] = {'path': 'proof/frama-c/codebase/contexts/ipv4_getter_ipv4GetHostAddrEx.c', 'units': ['core/net.c', '../Common/os_port_none.c'], 'lib_entry': False, 'coverage': 'Actual core locks and no-RTOS mutex bodies. NULL interface with one-past output, one-past interface with NULL output or invalid index; arbitrary indices and values; selected slot only initialized, host address read only in VALID state over full unsigned state range. Separate, self-alias and cross-field output, arbitrary identification preserved. Output separated only from network-context pointer on successful path.'}

EVA_CONTEXTS[('ipv4/ipv4.c', 'ipv4GetSubnetMaskEx')] = {'path': 'proof/frama-c/codebase/contexts/ipv4_getter_ipv4GetSubnetMaskEx.c', 'units': ['core/net.c', '../Common/os_port_none.c'], 'lib_entry': False, 'coverage': 'Actual core locks and no-RTOS mutex bodies. NULL interface with one-past output, one-past interface with NULL output or invalid index; arbitrary indices and values; selected slot only initialized, host address read only in VALID state over full unsigned state range. Separate, self-alias and cross-field output, arbitrary identification preserved. Output separated only from network-context pointer on successful path.'}

EVA_CONTEXTS[('ipv4/ipv4.c', 'ipv4GetDefaultGatewayEx')] = {'path': 'proof/frama-c/codebase/contexts/ipv4_getter_ipv4GetDefaultGatewayEx.c', 'units': ['core/net.c', '../Common/os_port_none.c'], 'lib_entry': False, 'coverage': 'Actual core locks and no-RTOS mutex bodies. NULL interface with one-past output, one-past interface with NULL output or invalid index; arbitrary indices and values; selected slot only initialized, host address read only in VALID state over full unsigned state range. Separate, self-alias and cross-field output, arbitrary identification preserved. Output separated only from network-context pointer on successful path.'}

EVA_CONTEXTS[('ipv4/ipv4.c', 'ipv4GetDnsServer')] = {'path': 'proof/frama-c/codebase/contexts/ipv4_getter_ipv4GetDnsServer.c', 'units': ['core/net.c', '../Common/os_port_none.c'], 'lib_entry': False, 'coverage': 'Actual core locks and no-RTOS mutex bodies. NULL interface with one-past output, one-past interface with NULL output or invalid index; arbitrary indices and values; selected slot only initialized, host address read only in VALID state over full unsigned state range. Separate, self-alias and cross-field output, arbitrary identification preserved. Output separated only from network-context pointer on successful path.'}

EVA_CONTEXTS[('core/net.c', 'netGetLinkState')] = {'path': 'proof/frama-c/codebase/contexts/net_status_getter_netGetLinkState.c', 'units': ['../Common/os_port_none.c'], 'lib_entry': False, 'coverage': 'Actual core locks and no-RTOS mutex bodies. NULL returns documented default. Full int bool_t values or full unsigned 32-bit speed/duplex state, endpoints and arbitrary interface-ID preservation. Only selected field, network pointer and ID initialized; name and mutex may be unwritten. No separation requirement.'}

EVA_CONTEXTS[('core/net.c', 'netGetLinkSpeed')] = {'path': 'proof/frama-c/codebase/contexts/net_status_getter_netGetLinkSpeed.c', 'units': ['../Common/os_port_none.c'], 'lib_entry': False, 'coverage': 'Actual core locks and no-RTOS mutex bodies. NULL returns documented default. Full int bool_t values or full unsigned 32-bit speed/duplex state, endpoints and arbitrary interface-ID preservation. Only selected field, network pointer and ID initialized; name and mutex may be unwritten. No separation requirement.'}

EVA_CONTEXTS[('core/net.c', 'netGetDuplexMode')] = {'path': 'proof/frama-c/codebase/contexts/net_status_getter_netGetDuplexMode.c', 'units': ['../Common/os_port_none.c'], 'lib_entry': False, 'coverage': 'Actual core locks and no-RTOS mutex bodies. NULL returns documented default. Full int bool_t values or full unsigned 32-bit speed/duplex state, endpoints and arbitrary interface-ID preservation. Only selected field, network pointer and ID initialized; name and mutex may be unwritten. No separation requirement.'}

EVA_CONTEXTS[('core/net.c', 'netSetVlanId')] = {'path': 'proof/frama-c/codebase/contexts/net_feature_setter_netSetVlanId.c', 'units': ['../Common/os_port_none.c'], 'lib_entry': False, 'coverage': 'Feature-enabled real setter body and actual no-RTOS locks. NULL/one-past early errors where supported, arbitrary parameter values, exact reserved-VID/PHY-range rejection, endpoints and preservation after rejected writes. Parent permits NULL, self, live unwritten and one-past pointers. Unwritten destination, name and mutex; arbitrary link-speed metadata preserved. Separate disabled branch controls do not certify another feature profile without replay.'}

EVA_CONTEXTS[('core/net.c', 'netSetVmanId')] = {'path': 'proof/frama-c/codebase/contexts/net_feature_setter_netSetVmanId.c', 'units': ['../Common/os_port_none.c'], 'lib_entry': False, 'coverage': 'Feature-enabled real setter body and actual no-RTOS locks. NULL/one-past early errors where supported, arbitrary parameter values, exact reserved-VID/PHY-range rejection, endpoints and preservation after rejected writes. Parent permits NULL, self, live unwritten and one-past pointers. Unwritten destination, name and mutex; arbitrary link-speed metadata preserved. Separate disabled branch controls do not certify another feature profile without replay.'}

EVA_CONTEXTS[('core/net.c', 'netSetPhyAddr')] = {'path': 'proof/frama-c/codebase/contexts/net_feature_setter_netSetPhyAddr.c', 'units': ['../Common/os_port_none.c'], 'lib_entry': False, 'coverage': 'Feature-enabled real setter body and actual no-RTOS locks. NULL/one-past early errors where supported, arbitrary parameter values, exact reserved-VID/PHY-range rejection, endpoints and preservation after rejected writes. Parent permits NULL, self, live unwritten and one-past pointers. Unwritten destination, name and mutex; arbitrary link-speed metadata preserved. Separate disabled branch controls do not certify another feature profile without replay.'}

EVA_CONTEXTS[('core/net.c', 'netSetSwitchPort')] = {'path': 'proof/frama-c/codebase/contexts/net_feature_setter_netSetSwitchPort.c', 'units': ['../Common/os_port_none.c'], 'lib_entry': False, 'coverage': 'Feature-enabled real setter body and actual no-RTOS locks. NULL/one-past early errors where supported, arbitrary parameter values, exact reserved-VID/PHY-range rejection, endpoints and preservation after rejected writes. Parent permits NULL, self, live unwritten and one-past pointers. Unwritten destination, name and mutex; arbitrary link-speed metadata preserved. Separate disabled branch controls do not certify another feature profile without replay.'}

EVA_CONTEXTS[('core/net.c', 'netEnablePromiscuousMode')] = {'path': 'proof/frama-c/codebase/contexts/net_feature_setter_netEnablePromiscuousMode.c', 'units': ['../Common/os_port_none.c'], 'lib_entry': False, 'coverage': 'Feature-enabled real setter body and actual no-RTOS locks. NULL/one-past early errors where supported, arbitrary parameter values, exact reserved-VID/PHY-range rejection, endpoints and preservation after rejected writes. Parent permits NULL, self, live unwritten and one-past pointers. Unwritten destination, name and mutex; arbitrary link-speed metadata preserved. Separate disabled branch controls do not certify another feature profile without replay.'}

EVA_CONTEXTS[('core/net.c', 'netSetParentInterface')] = {'path': 'proof/frama-c/codebase/contexts/net_feature_setter_netSetParentInterface.c', 'units': ['../Common/os_port_none.c'], 'lib_entry': False, 'coverage': 'Feature-enabled real setter body and actual no-RTOS locks. NULL/one-past early errors where supported, arbitrary parameter values, exact reserved-VID/PHY-range rejection, endpoints and preservation after rejected writes. Parent permits NULL, self, live unwritten and one-past pointers. Unwritten destination, name and mutex; arbitrary link-speed metadata preserved. Separate disabled branch controls do not certify another feature profile without replay.'}

EVA_CONTEXTS[('core/net.c', 'netSetPhyDriver')] = {'path': 'proof/frama-c/codebase/contexts/net_eth_driver_netSetPhyDriver.c', 'units': ['../Common/os_port_none.c'], 'lib_entry': False, 'coverage': 'ETH-enabled actual setters, core locks and no-RTOS mutex bodies. NULL interface and NULL/live/unwritten/one-past driver pointers and one-past interface with NULL driver. Old target field, driver contents and mutex may be unwritten; arbitrary link-speed marker and name byte preserved. No pointee validity/initialization or separation requirements.'}

EVA_CONTEXTS[('core/net.c', 'netSetSwitchDriver')] = {'path': 'proof/frama-c/codebase/contexts/net_eth_driver_netSetSwitchDriver.c', 'units': ['../Common/os_port_none.c'], 'lib_entry': False, 'coverage': 'ETH-enabled actual setters, core locks and no-RTOS mutex bodies. NULL interface and NULL/live/unwritten/one-past driver pointers and one-past interface with NULL driver. Old target field, driver contents and mutex may be unwritten; arbitrary link-speed marker and name byte preserved. No pointee validity/initialization or separation requirements.'}

EVA_CONTEXTS[('core/net.c', 'netSetSmiDriver')] = {'path': 'proof/frama-c/codebase/contexts/net_eth_driver_netSetSmiDriver.c', 'units': ['../Common/os_port_none.c'], 'lib_entry': False, 'coverage': 'ETH-enabled actual setters, core locks and no-RTOS mutex bodies. NULL interface and NULL/live/unwritten/one-past driver pointers and one-past interface with NULL driver. Old target field, driver contents and mutex may be unwritten; arbitrary link-speed marker and name byte preserved. No pointee validity/initialization or separation requirements.'}

EVA_CONTEXTS[('mqtt/mqtt_client.c', 'mqttClientSetVersion')] = {'path': 'proof/frama-c/codebase/contexts/mqtt_fields_mqttClientSetVersion.c', 'units': [], 'lib_entry': False, 'coverage': 'NULL context, arbitrary full-width unsigned scalar/enum values (including unnamed enum values) and endpoints, or NULL/live/unwritten/one-past interface pointers. Target field initially unwritten; arbitrary packet ID preserved, buffer and callback unwritten. No callees, pointee or separation requirements.'}

EVA_CONTEXTS[('mqtt/mqtt_client.c', 'mqttClientSetTransportProtocol')] = {'path': 'proof/frama-c/codebase/contexts/mqtt_fields_mqttClientSetTransportProtocol.c', 'units': [], 'lib_entry': False, 'coverage': 'NULL context, arbitrary full-width unsigned scalar/enum values (including unnamed enum values) and endpoints, or NULL/live/unwritten/one-past interface pointers. Target field initially unwritten; arbitrary packet ID preserved, buffer and callback unwritten. No callees, pointee or separation requirements.'}

EVA_CONTEXTS[('mqtt/mqtt_client.c', 'mqttClientSetTimeout')] = {'path': 'proof/frama-c/codebase/contexts/mqtt_fields_mqttClientSetTimeout.c', 'units': [], 'lib_entry': False, 'coverage': 'NULL context, arbitrary full-width unsigned scalar/enum values (including unnamed enum values) and endpoints, or NULL/live/unwritten/one-past interface pointers. Target field initially unwritten; arbitrary packet ID preserved, buffer and callback unwritten. No callees, pointee or separation requirements.'}

EVA_CONTEXTS[('mqtt/mqtt_client.c', 'mqttClientSetKeepAlive')] = {'path': 'proof/frama-c/codebase/contexts/mqtt_fields_mqttClientSetKeepAlive.c', 'units': [], 'lib_entry': False, 'coverage': 'NULL context, arbitrary full-width unsigned scalar/enum values (including unnamed enum values) and endpoints, or NULL/live/unwritten/one-past interface pointers. Target field initially unwritten; arbitrary packet ID preserved, buffer and callback unwritten. No callees, pointee or separation requirements.'}

EVA_CONTEXTS[('mqtt/mqtt_client.c', 'mqttClientBindToInterface')] = {'path': 'proof/frama-c/codebase/contexts/mqtt_fields_mqttClientBindToInterface.c', 'units': [], 'lib_entry': False, 'coverage': 'NULL context, arbitrary full-width unsigned scalar/enum values (including unnamed enum values) and endpoints, or NULL/live/unwritten/one-past interface pointers. Target field initially unwritten; arbitrary packet ID preserved, buffer and callback unwritten. No callees, pointee or separation requirements.'}

EVA_CONTEXTS[('mqtt/mqtt_client.c', 'mqttClientSetPacketId')] = {'path': 'proof/frama-c/codebase/contexts/mqtt_packet_id.c', 'units': [], 'lib_entry': False, 'coverage': 'Actual packet-ID update, not the desired next-ID guarantee. NULL context; one-past context with zero request; unwritten destination allowed on error; all old uint16 IDs and nonzero requested IDs. Old IDs 0/1 produce UINT16_MAX irrespective of request. Metadata and unwritten buffer/callback preserved. Native setter plus actual SUBSCRIBE formatter demonstrates next-ID mismatch separately.'}

EVA_CONTEXTS[('coap/coap_client_observe.c', 'coapClientCheckSequenceNumber')] = {'path': 'proof/frama-c/codebase/contexts/coap_sequence.c', 'units': [], 'lib_entry': False, 'coverage': 'Full unsigned 32-bit states, serials and timestamps. Non-observe states leave sequence/time fields unwritten; observe initializes only those two fields. Exact comparison and boolean result, 24-bit half-range boundaries, serial wrap, timestamp deadline and 32-bit wrap/half-range controls. Metadata and unwritten context/callback preserved; no callees.'}

EVA_CONTEXTS[('modbus/modbus_server_misc.c', 'modbusServerTranslateExceptionCode')] = {'path': 'proof/frama-c/codebase/contexts/modbus_exception.c', 'units': [], 'lib_entry': False, 'coverage': 'All unsigned 32-bit error_t values, including unnamed values; four distinguished statuses, NO_ERROR, another named status and UINT32_MAX. Exact five-way exception mapping and result set. No pointers, arithmetic, memory effects or callees.'}

EVA_CONTEXTS[('mqtt/mqtt_client.c', 'mqttClientRegisterTlsInitCallback')] = {'path': 'proof/frama-c/codebase/contexts/callback_store_mqttClientRegisterTlsInitCallback.c', 'units': [], 'lib_entry': False, 'coverage': 'NULL context; exact target NULL-callback behavior; live callback choice and replacement. MQTT TLS additionally permits one-past context plus NULL callback as an early error. Destination may be unwritten; arbitrary ID metadata and unwritten buffer preserved. Callback symbols have matching declarations and are never called; no assumptions about callback effects or implementation.'}

EVA_CONTEXTS[('mqtt/mqtt_client.c', 'mqttClientRegisterPublishCallback')] = {'path': 'proof/frama-c/codebase/contexts/callback_store_mqttClientRegisterPublishCallback.c', 'units': [], 'lib_entry': False, 'coverage': 'NULL context; exact target NULL-callback behavior; live callback choice and replacement. MQTT TLS additionally permits one-past context plus NULL callback as an early error. Destination may be unwritten; arbitrary ID metadata and unwritten buffer preserved. Callback symbols have matching declarations and are never called; no assumptions about callback effects or implementation.'}

EVA_CONTEXTS[('modbus/modbus_client.c', 'modbusClientRegisterTlsInitCallback')] = {'path': 'proof/frama-c/codebase/contexts/callback_store_modbusClientRegisterTlsInitCallback.c', 'units': [], 'lib_entry': False, 'coverage': 'NULL context; exact target NULL-callback behavior; live callback choice and replacement. MQTT TLS additionally permits one-past context plus NULL callback as an early error. Destination may be unwritten; arbitrary ID metadata and unwritten buffer preserved. Callback symbols have matching declarations and are never called; no assumptions about callback effects or implementation.'}

EVA_CONTEXTS[('coap/coap_client.c', 'coapClientRegisterDtlsInitCallback')] = {'path': 'proof/frama-c/codebase/contexts/coap_callback.c', 'units': ['../Common/os_port_none.c'], 'lib_entry': False, 'coverage': 'Actual pinned no-RTOS mutex bodies. NULL context or callback errors, including one-past context with NULL callback; selected compatible callback and replacement. Callback destination, mutex, response buffer and network-context pointer may be unwritten. Arbitrary MID preserved. Registered callbacks are not invoked.'}

EVA_CONTEXTS[('coap/coap_client_request.c', 'coapClientSetRequestTimeout')] = {'path': 'proof/frama-c/codebase/contexts/coap_request_coapClientSetRequestTimeout.c', 'units': ['../Common/os_port_none.c'], 'lib_entry': False, 'coverage': 'Actual no-RTOS mutex helpers. Standalone and parent-embedded request alias cases, arbitrary unsigned 32-bit timeout/state values, exact response selection, NULL setter/deleter paths, old selected field may be unwritten. Parent/MID metadata and unwritten response buffer/length/mutex preserved. No request/context separation requirement; getter requires initialized state and parent pointer, not initialized response contents.'}

EVA_CONTEXTS[('coap/coap_client_request.c', 'coapClientDeleteRequest')] = {'path': 'proof/frama-c/codebase/contexts/coap_request_coapClientDeleteRequest.c', 'units': ['../Common/os_port_none.c'], 'lib_entry': False, 'coverage': 'Actual no-RTOS mutex helpers. Standalone and parent-embedded request alias cases, arbitrary unsigned 32-bit timeout/state values, exact response selection, NULL setter/deleter paths, old selected field may be unwritten. Parent/MID metadata and unwritten response buffer/length/mutex preserved. No request/context separation requirement; getter requires initialized state and parent pointer, not initialized response contents.'}

EVA_CONTEXTS[('coap/coap_client_request.c', 'coapClientGetResponseMessage')] = {'path': 'proof/frama-c/codebase/contexts/coap_request_coapClientGetResponseMessage.c', 'units': ['../Common/os_port_none.c'], 'lib_entry': False, 'coverage': 'Actual no-RTOS mutex helpers. Standalone and parent-embedded request alias cases, arbitrary unsigned 32-bit timeout/state values, exact response selection, NULL setter/deleter paths, old selected field may be unwritten. Parent/MID metadata and unwritten response buffer/length/mutex preserved. No request/context separation requirement; getter requires initialized state and parent pointer, not initialized response contents.'}

EVA_CONTEXTS[('coap/coap_client_request.c', 'coapClientGetRequestMessage')] = {'path': 'proof/frama-c/codebase/contexts/coap_request_message.c', 'units': ['../Common/os_port_none.c', 'coap/coap_client_misc.c'], 'lib_entry': False, 'coverage': 'All unsigned request states, NULL/live compatible callback, unwritten param/message/timeout, embedded request with busy callback unwritten and accessible callback present. Actual state-change body called at INIT; its other paths remain outside getter proof.'}

EVA_CONTEXTS[('coap/coap_client_block.c', 'coapClientSetTxBlockSize')] = {'path': 'proof/frama-c/codebase/contexts/coap_blocks_coapClientSetTxBlockSize.c', 'units': ['../Common/os_port_none.c'], 'lib_entry': False, 'coverage': 'Full unsigned block-size domain and exact enum selection/clamp. NULL, known powers, zero/unsupported/max values, embedded requests, unwritten old target, opposite direction/state/parent metadata preservation. Actual compiled max-block helper and pinned no-RTOS locks.'}

EVA_CONTEXTS[('coap/coap_client_block.c', 'coapClientSetRxBlockSize')] = {'path': 'proof/frama-c/codebase/contexts/coap_blocks_coapClientSetRxBlockSize.c', 'units': ['../Common/os_port_none.c'], 'lib_entry': False, 'coverage': 'Full unsigned block-size domain and exact enum selection/clamp. NULL, known powers, zero/unsupported/max values, embedded requests, unwritten old target, opposite direction/state/parent metadata preservation. Actual compiled max-block helper and pinned no-RTOS locks.'}

EVA_CONTEXTS[('core/tcp.c', 'tcpSetInitialRto')] = {'path': 'proof/frama-c/codebase/contexts/tcp_initial_rto.c', 'units': ['core/net.c', '../Common/os_port_none.c'], 'lib_entry': False, 'coverage': 'Full positive unsigned RTO range, exact MIN-then-MAX result, NULL and zero with one-past/unwritten interface, threshold endpoints, selected field unwritten initially, metadata preserved, actual netLock/netUnlock and no-RTOS mutex helpers.'}

EVA_CONTEXTS[('http/http_client.c', 'httpClientRegisterTlsInitCallback')] = {'path': 'proof/frama-c/codebase/contexts/client_field_httpClientRegisterTlsInitCallback.c', 'units': [], 'lib_entry': False, 'coverage': 'Full scalar domains, nullable contexts, exact status/timeout/version behavior. Callback addresses are compatible declarations only and never invoked; HTTP opaque parameters include NULL/live/one-past/self storage. Target fields may start unwritten, timestamp preserved and buffer/network pointer unwritten.'}

EVA_CONTEXTS[('http/http_client.c', 'httpClientSetVersion')] = {'path': 'proof/frama-c/codebase/contexts/client_field_httpClientSetVersion.c', 'units': [], 'lib_entry': False, 'coverage': 'Full scalar domains, nullable contexts, exact status/timeout/version behavior. Callback addresses are compatible declarations only and never invoked; HTTP opaque parameters include NULL/live/one-past/self storage. Target fields may start unwritten, timestamp preserved and buffer/network pointer unwritten.'}

EVA_CONTEXTS[('http/http_client.c', 'httpClientSetTimeout')] = {'path': 'proof/frama-c/codebase/contexts/client_field_httpClientSetTimeout.c', 'units': [], 'lib_entry': False, 'coverage': 'Full scalar domains, nullable contexts, exact status/timeout/version behavior. Callback addresses are compatible declarations only and never invoked; HTTP opaque parameters include NULL/live/one-past/self storage. Target fields may start unwritten, timestamp preserved and buffer/network pointer unwritten.'}

EVA_CONTEXTS[('http/http_client.c', 'httpClientGetStatus')] = {'path': 'proof/frama-c/codebase/contexts/client_field_httpClientGetStatus.c', 'units': [], 'lib_entry': False, 'coverage': 'Full scalar domains, nullable contexts, exact status/timeout/version behavior. Callback addresses are compatible declarations only and never invoked; HTTP opaque parameters include NULL/live/one-past/self storage. Target fields may start unwritten, timestamp preserved and buffer/network pointer unwritten.'}

EVA_CONTEXTS[('ftp/ftp_client.c', 'ftpClientRegisterTlsInitCallback')] = {'path': 'proof/frama-c/codebase/contexts/client_field_ftpClientRegisterTlsInitCallback.c', 'units': [], 'lib_entry': False, 'coverage': 'Full scalar domains, nullable contexts, exact status/timeout/version behavior. Callback addresses are compatible declarations only and never invoked; HTTP opaque parameters include NULL/live/one-past/self storage. Target fields may start unwritten, timestamp preserved and buffer/network pointer unwritten.'}

EVA_CONTEXTS[('ftp/ftp_client.c', 'ftpClientSetTimeout')] = {'path': 'proof/frama-c/codebase/contexts/client_field_ftpClientSetTimeout.c', 'units': [], 'lib_entry': False, 'coverage': 'Full scalar domains, nullable contexts, exact status/timeout/version behavior. Callback addresses are compatible declarations only and never invoked; HTTP opaque parameters include NULL/live/one-past/self storage. Target fields may start unwritten, timestamp preserved and buffer/network pointer unwritten.'}

EVA_CONTEXTS[('ftp/ftp_client.c', 'ftpClientGetReplyCode')] = {'path': 'proof/frama-c/codebase/contexts/client_field_ftpClientGetReplyCode.c', 'units': [], 'lib_entry': False, 'coverage': 'Full scalar domains, nullable contexts, exact status/timeout/version behavior. Callback addresses are compatible declarations only and never invoked; HTTP opaque parameters include NULL/live/one-past/self storage. Target fields may start unwritten, timestamp preserved and buffer/network pointer unwritten.'}

EVA_CONTEXTS[('mdns/mdns_responder.c', 'mdnsResponderGetDefaultSettings')] = {'path': 'proof/frama-c/codebase/contexts/mdns_control_mdnsResponderGetDefaultSettings.c', 'units': [], 'lib_entry': False, 'coverage': 'Default fields, adjacent guards and old settings overwrite, or full state/bool domains and selective initialization with actual no-RTOS locks. Start/stop use the existing profile below INFO trace level; no logging implementation is assumed.'}

EVA_CONTEXTS[('mdns/mdns_responder.c', 'mdnsResponderStart')] = {'path': 'proof/frama-c/codebase/contexts/mdns_control_mdnsResponderStart.c', 'units': ['core/net.c', '../Common/os_port_none.c'], 'lib_entry': False, 'coverage': 'Default fields, adjacent guards and old settings overwrite, or full state/bool domains and selective initialization with actual no-RTOS locks. Start/stop use the existing profile below INFO trace level; no logging implementation is assumed.'}

EVA_CONTEXTS[('mdns/mdns_responder.c', 'mdnsResponderStop')] = {'path': 'proof/frama-c/codebase/contexts/mdns_control_mdnsResponderStop.c', 'units': ['core/net.c', '../Common/os_port_none.c'], 'lib_entry': False, 'coverage': 'Default fields, adjacent guards and old settings overwrite, or full state/bool domains and selective initialization with actual no-RTOS locks. Start/stop use the existing profile below INFO trace level; no logging implementation is assumed.'}

EVA_CONTEXTS[('mdns/mdns_responder.c', 'mdnsResponderGetState')] = {'path': 'proof/frama-c/codebase/contexts/mdns_control_mdnsResponderGetState.c', 'units': ['core/net.c', '../Common/os_port_none.c'], 'lib_entry': False, 'coverage': 'Default fields, adjacent guards and old settings overwrite, or full state/bool domains and selective initialization with actual no-RTOS locks. Start/stop use the existing profile below INFO trace level; no logging implementation is assumed.'}

EVA_CONTEXTS[('coap/coap_option.c', 'coapGetOptionParameters')] = {'path': 'proof/frama-c/codebase/contexts/coap_option_lookup.c', 'units': [], 'lib_entry': False, 'coverage': 'All uint16 option numbers; exact first-match/absence specification, initialized returned number and readable storage. Nineteen separate known-entry calls plus zero/65535 misses. Actual immutable option table, source constant initialization enabled.'}

EVA_CONTEXTS[('coap/coap_debug.c', 'coapGetParamName')] = {'path': 'proof/frama-c/codebase/contexts/coap_param_name.c', 'units': [], 'lib_entry': False, 'coverage': 'Bounded actual callers only: full uint_t value domain, duplicate byte values with the skipped duplicate name unwritten, NULL/live/one-past returned name pointers, and empty NULL/one-past/unwritten tables. Global termination for large size_t counts remains explicitly open.'}

EVA_CONTEXTS[('dhcp/dhcp_client.c', 'dhcpClientGetDefaultSettings')] = {'path': 'proof/frama-c/codebase/contexts/dhcp_defaults_dhcpClientGetDefaultSettings.c', 'units': [], 'lib_entry': False, 'coverage': 'Exact default fields and DNS array, initially unwritten and arbitrary old fields with nonnull callbacks and one-past interface; surrounding guards preserved. State getter covers all uint32 states with actual no-RTOS locks and unrelated fields unwritten.'}

EVA_CONTEXTS[('dhcp/dhcp_server.c', 'dhcpServerGetDefaultSettings')] = {'path': 'proof/frama-c/codebase/contexts/dhcp_defaults_dhcpServerGetDefaultSettings.c', 'units': [], 'lib_entry': False, 'coverage': 'Exact default fields and DNS array, initially unwritten and arbitrary old fields with nonnull callbacks and one-past interface; surrounding guards preserved. State getter covers all uint32 states with actual no-RTOS locks and unrelated fields unwritten.'}

EVA_CONTEXTS[('dhcp/dhcp_client.c', 'dhcpClientGetState')] = {'path': 'proof/frama-c/codebase/contexts/dhcp_defaults_dhcpClientGetState.c', 'units': ['core/net.c', '../Common/os_port_none.c'], 'lib_entry': False, 'coverage': 'Exact default fields and DNS array, initially unwritten and arbitrary old fields with nonnull callbacks and one-past interface; surrounding guards preserved. State getter covers all uint32 states with actual no-RTOS locks and unrelated fields unwritten.'}

EVA_CONTEXTS[('dhcp/dhcp_server_misc.c', 'dhcpServerFindBindingByIpAddr')] = {'path': 'proof/frama-c/codebase/contexts/dhcp_binding_lookup.c', 'units': [], 'lib_entry': False, 'coverage': 'Full uint32 address and binding-state domains, all-unused table with addresses unwritten, last match, duplicate precedence, unnamed nonzero state, and miss. Inactive address, MAC, timestamp, network parent and callback remain unwritten.'}

EVA_CONTEXTS[('core/nic.c', 'nicGetSwitchPort')] = {'path': 'proof/frama-c/codebase/contexts/nic_identifier_nicGetSwitchPort.c', 'units': [], 'lib_entry': False, 'coverage': 'Enabled three-node closed pool with arbitrary in-pool/null parents, full identifier values, arbitrary initial node, cycles and self-links; explicit inherited/terminal cases; zero count with root outside any pool and parent/pool pointer unwritten. Only network pointer, count, parent and selected scalar fields initialized.'}

EVA_CONTEXTS[('core/nic.c', 'nicGetVlanId')] = {'path': 'proof/frama-c/codebase/contexts/nic_identifier_nicGetVlanId.c', 'units': [], 'lib_entry': False, 'coverage': 'Enabled three-node closed pool with arbitrary in-pool/null parents, full identifier values, arbitrary initial node, cycles and self-links; explicit inherited/terminal cases; zero count with root outside any pool and parent/pool pointer unwritten. Only network pointer, count, parent and selected scalar fields initialized.'}

EVA_CONTEXTS[('core/nic.c', 'nicGetVmanId')] = {'path': 'proof/frama-c/codebase/contexts/nic_identifier_nicGetVmanId.c', 'units': [], 'lib_entry': False, 'coverage': 'Enabled three-node closed pool with arbitrary in-pool/null parents, full identifier values, arbitrary initial node, cycles and self-links; explicit inherited/terminal cases; zero count with root outside any pool and parent/pool pointer unwritten. Only network pointer, count, parent and selected scalar fields initialized.'}

EVA_CONTEXTS[('core/nic.c', 'nicIsParentInterface')] = {'path': 'proof/frama-c/codebase/contexts/nic_parent.c', 'units': [], 'lib_entry': False, 'coverage': 'Three-node closed pools with arbitrary parents and every initial node; NULL/in-pool/one-past comparison target, unrelated unwritten target, explicit chains/cycles/self-links, and zero count with root outside any pool and unwritten parent/pool pointer. Zero-count self comparison returns FALSE in enabled code.'}

EVA_CONTEXTS[('dhcp/dhcp_server_misc.c', 'dhcpServerIsIpAddrInPool')] = {'path': 'proof/frama-c/codebase/contexts/dhcp_pool.c', 'units': ['../Common/cpu_endian.c'], 'lib_entry': False, 'coverage': 'Full uint32 addresses/states, valid/inactive host entries, equal and differing host addresses, arbitrary range tests, inverted range with one-past interface, below-minimum with unwritten maximum, and above-maximum with NULL interface.'}

EVA_CONTEXTS[('dhcp/dhcp_server_misc.c', 'dhcpServerGetNextIpAddr')] = {'path': 'proof/frama-c/codebase/contexts/dhcp_next.c', 'units': ['../Common/cpu_endian.c'], 'lib_entry': False, 'coverage': 'Arbitrary initial IPv4 address in a full unused pool, occupied/host-address skips, bounded exhaustion and wrap, inverted range, and output aliases with next-address, lower bound, binding address and host address. Inactive addresses and unrelated server fields unwritten.'}

EVA_CONTEXTS[('http/http_common.c', 'httpEncodeHexString')] = {'path': 'proof/frama-c/codebase/contexts/http_hex.c', 'units': [], 'lib_entry': False, 'coverage': 'Every length zero through four at separate call sites, arbitrary input bytes, disjoint and in-place layouts, frame canaries, NULL/one-past empty inputs, unwritten unused storage, and an observed left-overlap result distinct from original-input encoding.'}

EVA_CONTEXTS[('mqtt/mqtt_client_misc.c', 'mqttSerializeByte')] = {'path': 'proof/frama-c/codebase/contexts/mqtt_scalar_mqttSerializeByte.c', 'units': [], 'lib_entry': False, 'coverage': 'Full scalar values and positions zero through five, constant buffer lengths 0/1/2/4, unwritten outputs, frame controls, NULL and one-past failure inputs, and the maximum nonwrapping position. Byte decode includes output in the input array.'}

EVA_CONTEXTS[('mqtt/mqtt_client_misc.c', 'mqttSerializeShort')] = {'path': 'proof/frama-c/codebase/contexts/mqtt_scalar_mqttSerializeShort.c', 'units': [], 'lib_entry': False, 'coverage': 'Full scalar values and positions zero through five, constant buffer lengths 0/1/2/4, unwritten outputs, frame controls, NULL and one-past failure inputs, and the maximum nonwrapping position. Byte decode includes output in the input array.'}

EVA_CONTEXTS[('mqtt/mqtt_client_misc.c', 'mqttDeserializeByte')] = {'path': 'proof/frama-c/codebase/contexts/mqtt_scalar_mqttDeserializeByte.c', 'units': [], 'lib_entry': False, 'coverage': 'Full scalar values and positions zero through five, constant buffer lengths 0/1/2/4, unwritten outputs, frame controls, NULL and one-past failure inputs, and the maximum nonwrapping position. Byte decode includes output in the input array.'}

EVA_CONTEXTS[('mqtt/mqtt_client_misc.c', 'mqttDeserializeShort')] = {'path': 'proof/frama-c/codebase/contexts/mqtt_scalar_mqttDeserializeShort.c', 'units': [], 'lib_entry': False, 'coverage': 'Full scalar values and positions zero through five, constant buffer lengths 0/1/2/4, unwritten outputs, frame controls, NULL and one-past failure inputs, and the maximum nonwrapping position. Byte decode includes output in the input array.'}

EVA_CONTEXTS[('ppp/lcp.c', 'lcpInitRestartCount')] = {'path': 'proof/frama-c/codebase/contexts/ppp_restart_lcpInitRestartCount.c', 'units': [], 'lib_entry': False, 'coverage': 'Full unsigned 32-bit values; initially unwritten context, exact counter initialization, unrelated unwritten fields, repeated zero/maximum/arbitrary stores and adjacent guards. Existing tracing below INFO only.'}

EVA_CONTEXTS[('ppp/ipcp.c', 'ipcpInitRestartCount')] = {'path': 'proof/frama-c/codebase/contexts/ppp_restart_ipcpInitRestartCount.c', 'units': [], 'lib_entry': False, 'coverage': 'Full unsigned 32-bit values; initially unwritten context, exact counter initialization, unrelated unwritten fields, repeated zero/maximum/arbitrary stores and adjacent guards. Existing tracing below INFO only.'}

EVA_CONTEXTS[('ppp/ipv6cp.c', 'ipv6cpInitRestartCount')] = {'path': 'proof/frama-c/codebase/contexts/ppp_restart_ipv6cpInitRestartCount.c', 'units': [], 'lib_entry': False, 'coverage': 'Full unsigned 32-bit values; initially unwritten context, exact counter initialization, unrelated unwritten fields, repeated zero/maximum/arbitrary stores and adjacent guards. Existing tracing below INFO only.'}

EVA_CONTEXTS[('ppp/ppp.c', 'pppGetDefaultSettings')] = {'path': 'proof/frama-c/codebase/contexts/ppp_settings_pppGetDefaultSettings.c', 'units': [], 'lib_entry': False, 'coverage': 'Default fields from unwritten or arbitrary old settings including nonnull callbacks and one-past interface; timeout NULL/unconfigured early errors and full uint32 stores with actual no-RTOS locks, unrelated fields unwritten and frame controls.'}

EVA_CONTEXTS[('ppp/ppp.c', 'pppSetTimeout')] = {'path': 'proof/frama-c/codebase/contexts/ppp_settings_pppSetTimeout.c', 'units': ['core/net.c', '../Common/os_port_none.c'], 'lib_entry': False, 'coverage': 'Default fields from unwritten or arbitrary old settings including nonnull callbacks and one-past interface; timeout NULL/unconfigured early errors and full uint32 stores with actual no-RTOS locks, unrelated fields unwritten and frame controls.'}

EVA_CONTEXTS[('ppp/ppp.c', 'pppCalcFcs')] = {'path': 'proof/frama-c/codebase/contexts/ppp_fcs.c', 'units': [], 'lib_entry': False, 'coverage': 'Arbitrary four-byte contents at constant prefix lengths 0..4, exact recursively defined table fold, preserved input bytes, NULL/one-past zero length, and 123456789 check vector.'}

EVA_CONTEXTS[('ppp/ppp.c', 'pppCalcFcsEx')] = {'path': 'proof/frama-c/codebase/contexts/ppp_fcs_chunks.c', 'units': [], 'lib_entry': False, 'coverage': 'Allocated genuine flexible-array buffer under the standard malloc/free model; empty length with maximum count and unwritten metadata, empty count with maximum offset/length, empty chunks, selected initialized slices with unwritten prefixes, and oversized tail/beyond-end requests. No descriptor-layout cast.'}

EVA_CONTEXTS[('core/net_mem.c', 'netBufferGetLength')] = {'path': 'proof/frama-c/codebase/contexts/buffer_length.c', 'units': [], 'lib_entry': False, 'coverage': 'Genuine allocated flexible-array metadata under standard malloc/free model; counts zero through four, arbitrary full uint16 lengths, exact sums and frame checks, all payload addresses/sizes and maxChunkCount unwritten, repeated maximum lengths. x86_64 size_t/uint_t widths checked.'}

EVA_CONTEXTS[('coap/coap_message.c', 'coapGetCode')] = {'path': 'proof/frama-c/codebase/contexts/coap_code_coapGetCode.c', 'units': [], 'lib_entry': False, 'coverage': 'All code bytes and full size_t lengths, NULL guards and one-past ignored pointers where supported, malformed lengths 0..3 with unwritten code byte/output, exact success and output initialization, untouched header bytes/position and guards. Actual coapGetCode body included for wrappers.'}

EVA_CONTEXTS[('coap/coap_client_request.c', 'coapClientGetMethodCode')] = {'path': 'proof/frama-c/codebase/contexts/coap_code_coapClientGetMethodCode.c', 'units': ['coap/coap_message.c'], 'lib_entry': False, 'coverage': 'All code bytes and full size_t lengths, NULL guards and one-past ignored pointers where supported, malformed lengths 0..3 with unwritten code byte/output, exact success and output initialization, untouched header bytes/position and guards. Actual coapGetCode body included for wrappers.'}

EVA_CONTEXTS[('coap/coap_client_request.c', 'coapClientGetResponseCode')] = {'path': 'proof/frama-c/codebase/contexts/coap_code_coapClientGetResponseCode.c', 'units': ['coap/coap_message.c'], 'lib_entry': False, 'coverage': 'All code bytes and full size_t lengths, NULL guards and one-past ignored pointers where supported, malformed lengths 0..3 with unwritten code byte/output, exact success and output initialization, untouched header bytes/position and guards. Actual coapGetCode body included for wrappers.'}

EVA_CONTEXTS[('coap/coap_server_request.c', 'coapServerGetMethodCode')] = {'path': 'proof/frama-c/codebase/contexts/coap_code_coapServerGetMethodCode.c', 'units': ['coap/coap_message.c'], 'lib_entry': False, 'coverage': 'All code bytes and full size_t lengths, NULL guards and one-past ignored pointers where supported, malformed lengths 0..3 with unwritten code byte/output, exact success and output initialization, untouched header bytes/position and guards. Actual coapGetCode body included for wrappers.'}

EVA_CONTEXTS[('mqtt/mqtt_client_misc.c', 'mqttDeserializeString')] = {'path': 'proof/frama-c/codebase/contexts/mqtt_string_mqttDeserializeString.c', 'units': [], 'lib_entry': False, 'coverage': 'Arbitrary complete 16-bit prefixes; constant positions zero through two and capacities 0/1/2/3/4/8; only prefix bytes initialized; distinct unwritten metadata outputs; NULL/one-past early failures, full-length payload rejection and empty string returning one-past.'}

EVA_CONTEXTS[('igmp/igmp_debug.c', 'igmpGetParamName')] = {'path': 'proof/frama-c/codebase/contexts/multicast_name_igmpGetParamName.c', 'units': [], 'lib_entry': False, 'coverage': 'Full unsigned lookup value domain, first duplicate with skipped name unwritten, NULL/live/one-past names, empty NULL/one-past/unwritten tables, and UINT32_MAX key match. Conditional termination only; no upper bound added to input count.'}

EVA_CONTEXTS[('mld/mld_debug.c', 'mldGetParamName')] = {'path': 'proof/frama-c/codebase/contexts/multicast_name_mldGetParamName.c', 'units': [], 'lib_entry': False, 'coverage': 'Full unsigned lookup value domain, first duplicate with skipped name unwritten, NULL/live/one-past names, empty NULL/one-past/unwritten tables, and UINT32_MAX key match. Conditional termination only; no upper bound added to input count.'}

EVA_CONTEXTS[('mqtt_sn/mqtt_sn_debug.c', 'mqttSnGetMessageName')] = {'path': 'proof/frama-c/codebase/contexts/mqtt_sn_label_mqttSnGetMessageName.c', 'units': [], 'lib_entry': False, 'coverage': 'Every defined table index, exact text and selected pointer, initialized/readable NUL-terminated storage, all remaining uint16 values via nondeterministic input, and UINT16_MAX fallback.'}

EVA_CONTEXTS[('mqtt_sn/mqtt_sn_debug.c', 'mqttSnGetReturnCodeDesc')] = {'path': 'proof/frama-c/codebase/contexts/mqtt_sn_label_mqttSnGetReturnCodeDesc.c', 'units': [], 'lib_entry': False, 'coverage': 'Every defined table index, exact text and selected pointer, initialized/readable NUL-terminated storage, all remaining uint16 values via nondeterministic input, and UINT16_MAX fallback.'}

EVA_CONTEXTS[('mqtt_sn/mqtt_sn_client.c', 'mqttSnClientRegisterDtlsInitCallback')] = {'path': 'proof/frama-c/codebase/contexts/more_callback_mqttSnClientRegisterDtlsInitCallback.c', 'units': [], 'lib_entry': False, 'coverage': 'NULL object/callback, one-past object plus NULL callback, unwritten destination, two compatible callback symbols, exact store/replacement, rejected update preserves old pointer, arbitrary full-width timeout preserved and socket unwritten. Callback declarations are never invoked; no callback-effect assumptions.'}

EVA_CONTEXTS[('smtp/smtp_client.c', 'smtpClientRegisterTlsInitCallback')] = {'path': 'proof/frama-c/codebase/contexts/more_callback_smtpClientRegisterTlsInitCallback.c', 'units': [], 'lib_entry': False, 'coverage': 'NULL object/callback, one-past object plus NULL callback, unwritten destination, two compatible callback symbols, exact store/replacement, rejected update preserves old pointer, arbitrary full-width timeout preserved and socket unwritten. Callback declarations are never invoked; no callback-effect assumptions.'}

EVA_CONTEXTS[('web_socket/web_socket.c', 'webSocketRegisterTlsInitCallback')] = {'path': 'proof/frama-c/codebase/contexts/more_callback_webSocketRegisterTlsInitCallback.c', 'units': [], 'lib_entry': False, 'coverage': 'NULL object/callback, one-past object plus NULL callback, unwritten destination, two compatible callback symbols, exact store/replacement, rejected update preserves old pointer, arbitrary full-width timeout preserved and socket unwritten. Callback declarations are never invoked; no callback-effect assumptions.'}

EVA_CONTEXTS[('http/http_common.c', 'httpCheckCharset')] = {'path': 'proof/frama-c/codebase/contexts/http_charset.c', 'units': [], 'lib_entry': False, 'coverage': 'Four independently arbitrary signed-char bytes, full uint32 mask at constant lengths zero through four, empty NULL/one-past/unwritten storage, zero/OCTET masks, complete input frame, observed NUL-as-TCHAR and space-as-VCHAR behavior. Six libc specifications remain external assumptions.'}

EVA_CONTEXTS[('dns/dns_common.c', 'dnsParseName')] = {'path': 'proof/frama-c/codebase/contexts/dns_parse.c', 'units': [], 'lib_entry': False, 'coverage': 'Four arbitrary initialized post-header bytes, header unwritten, full size_t position and uint_t recursion level. Empty/null/one-past, root, one label, truncated pointer, self-compression cycle, compressed root and reserved tag. Recursive analysis and byte/packed-header casts require explicit review.'}

EVA_CONTEXTS[('dns/dns_common.c', 'dnsParseName')].update(unroll_recursive_calls=5)

EVA_CONTEXTS[('dhcpv6/dhcpv6_client.c', 'dhcpv6ClientGetDefaultSettings')] = {'path': 'proof/frama-c/codebase/contexts/dhcpv6_settings_dhcpv6ClientGetDefaultSettings.c', 'units': [], 'lib_entry': False, 'coverage': 'Default fields from unwritten settings and replacement of one-past interface/extreme scalar values. State getter covers the full uint32 enum representation, named states and unchanged unrelated fields with actual no-RTOS locks; mutex and other fields may be unwritten.'}

EVA_CONTEXTS[('dhcpv6/dhcpv6_client.c', 'dhcpv6ClientGetState')] = {'path': 'proof/frama-c/codebase/contexts/dhcpv6_settings_dhcpv6ClientGetState.c', 'units': ['core/net.c', '../Common/os_port_none.c'], 'lib_entry': False, 'coverage': 'Default fields from unwritten settings and replacement of one-past interface/extreme scalar values. State getter covers the full uint32 enum representation, named states and unchanged unrelated fields with actual no-RTOS locks; mutex and other fields may be unwritten.'}

EVA_CONTEXTS[('dns_sd/dns_sd_responder.c', 'dnsSdResponderGetDefaultSettings')] = {'path': 'proof/frama-c/codebase/contexts/service_defaults_dnsSdResponderGetDefaultSettings.c', 'units': [], 'lib_entry': False, 'coverage': 'Every assigned field initially unwritten; exact defaults and initialization; repeated defaults after one-past interface and changed scalars; arbitrary neighboring sentinels and interface pointee preserved. NAT private-interface storage remains unwritten at zero count.'}

EVA_CONTEXTS[('igmp/igmp_router.c', 'igmpRouterGetDefaultSettings')] = {'path': 'proof/frama-c/codebase/contexts/service_defaults_igmpRouterGetDefaultSettings.c', 'units': [], 'lib_entry': False, 'coverage': 'Every assigned field initially unwritten; exact defaults and initialization; repeated defaults after one-past interface and changed scalars; arbitrary neighboring sentinels and interface pointee preserved. NAT private-interface storage remains unwritten at zero count.'}

EVA_CONTEXTS[('igmp/igmp_snooping.c', 'igmpSnoopingGetDefaultSettings')] = {'path': 'proof/frama-c/codebase/contexts/service_defaults_igmpSnoopingGetDefaultSettings.c', 'units': [], 'lib_entry': False, 'coverage': 'Every assigned field initially unwritten; exact defaults and initialization; repeated defaults after one-past interface and changed scalars; arbitrary neighboring sentinels and interface pointee preserved. NAT private-interface storage remains unwritten at zero count.'}

EVA_CONTEXTS[('nat/nat.c', 'natGetDefaultSettings')] = {'path': 'proof/frama-c/codebase/contexts/service_defaults_natGetDefaultSettings.c', 'units': [], 'lib_entry': False, 'coverage': 'Every assigned field initially unwritten; exact defaults and initialization; repeated defaults after one-past interface and changed scalars; arbitrary neighboring sentinels and interface pointee preserved. NAT private-interface storage remains unwritten at zero count.'}

EVA_CONTEXTS[('ipv6/slaac.c', 'slaacGetDefaultSettings')] = {'path': 'proof/frama-c/codebase/contexts/ipv6_defaults_slaacGetDefaultSettings.c', 'units': [], 'lib_entry': False, 'coverage': 'Every assigned field initially unwritten; exact defaults and initialization; repeated defaults after one-past interface and changed scalars; arbitrary neighboring sentinels and interface pointee preserved. NAT private-interface storage remains unwritten at zero count.'}

EVA_CONTEXTS[('ipv6/ndp_router_adv.c', 'ndpRouterAdvGetDefaultSettings')] = {'path': 'proof/frama-c/codebase/contexts/ipv6_defaults_ndpRouterAdvGetDefaultSettings.c', 'units': [], 'lib_entry': False, 'coverage': 'Every assigned field initially unwritten; exact defaults and initialization; repeated defaults after one-past interface and changed scalars; arbitrary neighboring sentinels and interface pointee preserved. NAT private-interface storage remains unwritten at zero count.'}

EVA_CONTEXTS[('echo/echo_server.c', 'echoServerGetDefaultSettings')] = {'path': 'proof/frama-c/codebase/contexts/task_defaults_echoServerGetDefaultSettings.c', 'units': ['../Common/os_port_none.c'], 'lib_entry': False, 'coverage': 'Every assigned field initially unwritten; exact defaults and initialization; repeated defaults after one-past interface and changed scalars; arbitrary neighboring sentinels and interface pointee preserved. Actual no-RTOS default task object supplied; stack size and priority overwritten with service constants.'}

EVA_CONTEXTS[('lldp/lldp.c', 'lldpGetDefaultSettings')] = {'path': 'proof/frama-c/codebase/contexts/task_defaults_lldpGetDefaultSettings.c', 'units': ['../Common/os_port_none.c'], 'lib_entry': False, 'coverage': 'Every assigned field initially unwritten; exact defaults and initialization; repeated defaults after one-past interface and changed scalars; arbitrary neighboring sentinels and interface pointee preserved. Actual no-RTOS default task object supplied; stack size and priority overwritten with service constants.'}

EVA_CONTEXTS[('tftp/tftp_server.c', 'tftpServerGetDefaultSettings')] = {'path': 'proof/frama-c/codebase/contexts/task_defaults_tftpServerGetDefaultSettings.c', 'units': ['../Common/os_port_none.c'], 'lib_entry': False, 'coverage': 'Every assigned field initially unwritten; exact defaults and initialization; repeated defaults after one-past interface and changed scalars; arbitrary neighboring sentinels and interface pointee preserved. Actual no-RTOS default task object supplied; stack size and priority overwritten with service constants.'}

EVA_CONTEXTS[('core/udp.c','udpIsPortInUse')] = {'path': 'proof/frama-c/codebase/contexts/udp_port.c', 'units': [], 'lib_entry': False, 'coverage': 'Full uint16 empty-table and matching-port queries. Empty-table calls preserve unwritten port fields; subsequent active-entry cases initialize all ports to avoid quantified-initialization reachability loss. Matches at all 16 socket and 20 callback indices; misses use stored port 53/query 54. Earlier symbolic misses and partially initialized active-table probes are retained as unresolved diagnostics. Compatible callback stored but never called; preserved sentinels and unrelated unwritten metadata. Default table capacities checked explicitly.'}

EVA_CONTEXTS[('dhcp/dhcp_client_misc.c','dhcpClientResetConfig')] = {'path': 'proof/frama-c/codebase/contexts/dhcp_reset.c', 'units': [], 'lib_entry': False, 'coverage': 'Automatic DNS with unwritten old fields, all configured address indices, arbitrary uint32 sentinels/DNS and nonzero signed-int manual flags; manual DNS values and unwritten DNS slots preserved; unrelated context/interface/address fields unwritten. Two DNS slots explicitly checked.'}

EVA_CONTEXTS[('core/ethernet.c', 'ethAttachLlcRxCallback')] = {'path': 'proof/frama-c/codebase/contexts/llc_callback_ethAttachLlcRxCallback.c', 'units': [], 'lib_entry': True, 'coverage': 'Library entry, with no global startup-state assumption; selected functions do not read globals. Enabled LLC branch; NULL-interface rejection, initially unwritten callback/opaque parameter fields, compatible callbacks and one-past opaque data pointer, NULL callback/parameter allowed on attach, repeated clearing on detach, arbitrary sentinels and interface ID preserved, driver and opaque pointee unwritten. No callback invoked.'}

EVA_CONTEXTS[('core/ethernet.c', 'ethDetachLlcRxCallback')] = {'path': 'proof/frama-c/codebase/contexts/llc_callback_ethDetachLlcRxCallback.c', 'units': [], 'lib_entry': True, 'coverage': 'Library entry, with no global startup-state assumption; selected functions do not read globals. Enabled LLC branch; NULL-interface rejection, initially unwritten callback/opaque parameter fields, compatible callbacks and one-past opaque data pointer, NULL callback/parameter allowed on attach, repeated clearing on detach, arbitrary sentinels and interface ID preserved, driver and opaque pointee unwritten. No callback invoked.'}

EVA_CONTEXTS[('core/net_mem.c', 'netBufferAppend')] = {'path': 'proof/frama-c/codebase/contexts/buffer_append.c', 'units': [], 'lib_entry': True, 'coverage': 'Full/inverted/zero capacity needs no descriptors; two genuine malloc-backed descriptors, initially unwritten, full size_t length, 65536 truncation, NULL and one-past source, unchanged earlier descriptor and capacity, no opaque data read. Allocator model warnings remain subject to review.'}

EVA_CONTEXTS[('modbus/modbus_server.c', 'modbusServerGetDefaultSettings')] = {'path': 'proof/frama-c/codebase/contexts/server_defaults_modbusServerGetDefaultSettings.c', 'units': ['../Common/os_port_none.c'], 'lib_entry': False, 'coverage': 'Every assigned field initially unwritten; exact defaults and initialization; repeated defaults after one-past interface and changed scalars; arbitrary neighboring sentinels and interface pointee preserved. Actual no-RTOS default task object supplied; stack size and priority overwritten with service constants.'}

EVA_CONTEXTS[('snmp/snmp_agent.c', 'snmpAgentGetDefaultSettings')] = {'path': 'proof/frama-c/codebase/contexts/server_defaults_snmpAgentGetDefaultSettings.c', 'units': ['../Common/os_port_none.c'], 'lib_entry': False, 'coverage': 'Every assigned field initially unwritten; exact defaults and initialization; repeated defaults after one-past interface and changed scalars; arbitrary neighboring sentinels and interface pointee preserved. Actual no-RTOS default task object supplied; stack size and priority overwritten with service constants.'}

EVA_CONTEXTS[('core/tcp_misc.c', 'tcpComputeWindowScaleFactor')] = {'path': 'proof/frama-c/codebase/contexts/tcp_scale.c', 'units': [], 'lib_entry': True, 'coverage': 'Enabled window scaling, full size_t capacity converted to uint32, exact fitting/minimal shift, 32-bit maximum and truncation at 2^32, scaling thresholds, unwritten output and unrelated socket type, arbitrary sentinels. No helpers.'}

EVA_CONTEXTS[('modbus/modbus_server_misc.c', 'modbusServerGetResponsePdu')] = {'path': 'proof/frama-c/codebase/contexts/response_pdu.c', 'units': [], 'lib_entry': True, 'coverage': 'Initially unwritten connection object; exact 7-byte header offset and readable/writable 253-byte payload; repeat after arbitrary first/last byte writes; header, middle payload, request, length and context stay unwritten; arbitrary enclosing sentinels.'}

EVA_CONTEXTS[('mqtt_sn/mqtt_sn_client.c', 'mqttSnClientSetTransportProtocol')] = {'path': 'proof/frama-c/codebase/contexts/mqtt_sn_fields_mqttSnClientSetTransportProtocol.c', 'units': [], 'lib_entry': True, 'coverage': 'NULL/error guards, initially unwritten fields, full unsigned enum/time values, compatible callbacks including NULL, opaque live/one-past pointers, predefined-topic size edge cases, getter exact self-alias; arbitrary sentinels and msgId preserved, socket and identifier unwritten. No helpers or pointee reads.'}

EVA_CONTEXTS[('mqtt_sn/mqtt_sn_client.c', 'mqttSnClientRegisterPublishCallback')] = {'path': 'proof/frama-c/codebase/contexts/mqtt_sn_fields_mqttSnClientRegisterPublishCallback.c', 'units': [], 'lib_entry': True, 'coverage': 'NULL/error guards, initially unwritten fields, full unsigned enum/time values, compatible callbacks including NULL, opaque live/one-past pointers, predefined-topic size edge cases, getter exact self-alias; arbitrary sentinels and msgId preserved, socket and identifier unwritten. No helpers or pointee reads.'}

EVA_CONTEXTS[('mqtt_sn/mqtt_sn_client.c', 'mqttSnClientSetPredefinedTopics')] = {'path': 'proof/frama-c/codebase/contexts/mqtt_sn_fields_mqttSnClientSetPredefinedTopics.c', 'units': [], 'lib_entry': True, 'coverage': 'NULL/error guards, initially unwritten fields, full unsigned enum/time values, compatible callbacks including NULL, opaque live/one-past pointers, predefined-topic size edge cases, getter exact self-alias; arbitrary sentinels and msgId preserved, socket and identifier unwritten. No helpers or pointee reads.'}

EVA_CONTEXTS[('mqtt_sn/mqtt_sn_client.c', 'mqttSnClientSetTimeout')] = {'path': 'proof/frama-c/codebase/contexts/mqtt_sn_fields_mqttSnClientSetTimeout.c', 'units': [], 'lib_entry': True, 'coverage': 'NULL/error guards, initially unwritten fields, full unsigned enum/time values, compatible callbacks including NULL, opaque live/one-past pointers, predefined-topic size edge cases, getter exact self-alias; arbitrary sentinels and msgId preserved, socket and identifier unwritten. No helpers or pointee reads.'}

EVA_CONTEXTS[('mqtt_sn/mqtt_sn_client.c', 'mqttSnClientSetKeepAlive')] = {'path': 'proof/frama-c/codebase/contexts/mqtt_sn_fields_mqttSnClientSetKeepAlive.c', 'units': [], 'lib_entry': True, 'coverage': 'NULL/error guards, initially unwritten fields, full unsigned enum/time values, compatible callbacks including NULL, opaque live/one-past pointers, predefined-topic size edge cases, getter exact self-alias; arbitrary sentinels and msgId preserved, socket and identifier unwritten. No helpers or pointee reads.'}

EVA_CONTEXTS[('mqtt_sn/mqtt_sn_client.c', 'mqttSnClientBindToInterface')] = {'path': 'proof/frama-c/codebase/contexts/mqtt_sn_fields_mqttSnClientBindToInterface.c', 'units': [], 'lib_entry': True, 'coverage': 'NULL/error guards, initially unwritten fields, full unsigned enum/time values, compatible callbacks including NULL, opaque live/one-past pointers, predefined-topic size edge cases, getter exact self-alias; arbitrary sentinels and msgId preserved, socket and identifier unwritten. No helpers or pointee reads.'}

EVA_CONTEXTS[('mqtt_sn/mqtt_sn_client.c', 'mqttSnClientGetReturnCode')] = {'path': 'proof/frama-c/codebase/contexts/mqtt_sn_fields_mqttSnClientGetReturnCode.c', 'units': [], 'lib_entry': True, 'coverage': 'NULL/error guards, initially unwritten fields, full unsigned enum/time values, compatible callbacks including NULL, opaque live/one-past pointers, predefined-topic size edge cases, getter exact self-alias; arbitrary sentinels and msgId preserved, socket and identifier unwritten. No helpers or pointee reads.'}

EVA_CONTEXTS[('lldp/lldp_procedures.c', 'lldpTxInitializeLLDP')] = {'path': 'proof/frama-c/codebase/contexts/lldp_tx_init.c', 'units': [], 'lib_entry': True, 'coverage': 'Enabled transmit initializer; initially unwritten flag, full signed bool_t value and repeated clearing; arbitrary port index and enclosing uint32 sentinels preserved; context/state/enabled fields unwritten.'}

EVA_CONTEXTS[('lldp/lldp_rx_fsm.c', 'lldpInitRxFsm')] = {'path': 'proof/frama-c/codebase/contexts/lldp_fsm_init_lldpInitRxFsm.c', 'units': [], 'lib_entry': True, 'coverage': 'Actual initial-state paths with full uint32 previous state, inactive NULL/one-past context, active arbitrary nonzero signed enable and unwritten busy flag, repeated initialization, preserved sentinels/index/numPorts. LLDP debug output excluded explicitly.'}

EVA_CONTEXTS[('lldp/lldp_tx_fsm.c', 'lldpInitTxFsm')] = {'path': 'proof/frama-c/codebase/contexts/lldp_fsm_init_lldpInitTxFsm.c', 'units': ['lldp/lldp_procedures.c'], 'lib_entry': True, 'coverage': 'Actual initial-state paths with full uint32 previous state, inactive NULL/one-past context, active arbitrary nonzero signed enable and unwritten busy flag, repeated initialization, preserved sentinels/index/numPorts. LLDP debug output excluded explicitly.'}

EVA_CONTEXTS[('dns/dns_common.c', 'dnsEncodeName')] = {'path': 'proof/frama-c/codebase/contexts/dns_encode.c', 'units': [], 'lib_entry': True, 'coverage': 'NULL-output measurement and encoding into separate initially unwritten bytes; empty/single-dot/single-label/two-label/trailing-dot/adjacent-dot inputs, 63/64-byte label boundary, initialization and partial oversized-label writes, source and surrounding markers preserved. Bounded caller checks only.'}

EVA_CONTEXTS[('http/http_server_misc.c', 'httpConvertArrayToHexString')] = {'path': 'proof/frama-c/codebase/contexts/http_hex_encode.c', 'units': [], 'lib_entry': True, 'coverage': 'Empty NULL and one-past input, full-domain 32 arbitrary octets, boundary nibbles, exact hexadecimal output and terminator, source and surrounding markers preserved. Separate buffers.'}

EVA_CONTEXTS[('ipv4/ipv4.c', 'ipv4GetHostAddr')] = {'path': 'proof/frama-c/codebase/contexts/ipv4_first_getter_ipv4GetHostAddr.c', 'units': ['core/net.c', '../Common/os_port_none.c'], 'lib_entry': True, 'coverage': 'Actual index-zero wrapper, indexed getter, core locks and no-RTOS mutex bodies. NULL-error paths permit one-past unused pointers; arbitrary uint32 data and host state; only selected fields initialized, self and cross-field output aliases, preserved metadata and unwritten unrelated fields. No RTOS/concurrency claim.'}

EVA_CONTEXTS[('ipv4/ipv4.c', 'ipv4GetSubnetMask')] = {'path': 'proof/frama-c/codebase/contexts/ipv4_first_getter_ipv4GetSubnetMask.c', 'units': ['core/net.c', '../Common/os_port_none.c'], 'lib_entry': True, 'coverage': 'Actual index-zero wrapper, indexed getter, core locks and no-RTOS mutex bodies. NULL-error paths permit one-past unused pointers; arbitrary uint32 data and host state; only selected fields initialized, self and cross-field output aliases, preserved metadata and unwritten unrelated fields. No RTOS/concurrency claim.'}

EVA_CONTEXTS[('ipv4/ipv4.c', 'ipv4GetDefaultGateway')] = {'path': 'proof/frama-c/codebase/contexts/ipv4_first_getter_ipv4GetDefaultGateway.c', 'units': ['core/net.c', '../Common/os_port_none.c'], 'lib_entry': True, 'coverage': 'Actual index-zero wrapper, indexed getter, core locks and no-RTOS mutex bodies. NULL-error paths permit one-past unused pointers; arbitrary uint32 data and host state; only selected fields initialized, self and cross-field output aliases, preserved metadata and unwritten unrelated fields. No RTOS/concurrency claim.'}

EVA_CONTEXTS[('lldp/lldp_debug.c', 'lldpGetParamName')] = {'path': 'proof/frama-c/codebase/contexts/debug_name_lldpGetParamName.c', 'units': [], 'lib_entry': True, 'coverage': 'Full uint32 key partitions, duplicate-first selection, NULL/one-past returned names without dereferencing their payload, uninitialized skipped names, exact Unknown fallback, zero-length NULL/one-past/unwritten tables. Debug-enabled profile; termination only under the explicit count condition.'}

EVA_CONTEXTS[('ntp/ntp_debug.c', 'ntpGetParamName')] = {'path': 'proof/frama-c/codebase/contexts/debug_name_ntpGetParamName.c', 'units': [], 'lib_entry': True, 'coverage': 'Full uint32 key partitions, duplicate-first selection, NULL/one-past returned names without dereferencing their payload, uninitialized skipped names, exact Unknown fallback, zero-length NULL/one-past/unwritten tables. Debug-enabled profile; termination only under the explicit count condition.'}

EVA_CONTEXTS[('mqtt_sn/mqtt_sn_client_misc.c', 'mqttSnClientFindTopicId')] = {'path': 'proof/frama-c/codebase/contexts/mqtt_sn_lookup_mqttSnClientFindTopicId.c', 'units': [], 'lib_entry': True, 'coverage': 'Full uint16 key partitions, zero-ID NULL/one-past contexts, duplicate first and final matches, unwritten name payloads; predefined empty unwritten/NULL/one-past tables and matched NULL/one-past pointers. No helper calls.'}

EVA_CONTEXTS[('mqtt_sn/mqtt_sn_client_misc.c', 'mqttSnClientFindPredefTopicId')] = {'path': 'proof/frama-c/codebase/contexts/mqtt_sn_lookup_mqttSnClientFindPredefTopicId.c', 'units': [], 'lib_entry': True, 'coverage': 'Full uint16 key partitions, zero-ID NULL/one-past contexts, duplicate first and final matches, unwritten name payloads; predefined empty unwritten/NULL/one-past tables and matched NULL/one-past pointers. No helper calls.'}

EVA_CONTEXTS[('mqtt_sn/mqtt_sn_client_misc.c', 'mqttSnClientGenerateMessageId')] = {'path': 'proof/frama-c/codebase/contexts/mqtt_sn_msgids_mqttSnClientGenerateMessageId.c', 'units': [], 'lib_entry': True, 'coverage': 'Full uint16 counter/key range and full signed ownership range; counter increment and wrap, empty and duplicate/final-entry controls, zero identifier semantics, uninitialized inactive IDs and unrelated fields. Actual bodies without callees.'}

EVA_CONTEXTS[('mqtt_sn/mqtt_sn_client_misc.c', 'mqttSnClientIsDuplicateMessageId')] = {'path': 'proof/frama-c/codebase/contexts/mqtt_sn_msgids_mqttSnClientIsDuplicateMessageId.c', 'units': [], 'lib_entry': True, 'coverage': 'Full uint16 counter/key range and full signed ownership range; counter increment and wrap, empty and duplicate/final-entry controls, zero identifier semantics, uninitialized inactive IDs and unrelated fields. Actual bodies without callees.'}

EVA_CONTEXTS[('lldp/lldp_mgmt.c', 'lldpMgmtFindRemoteTableEntry')] = {'path': 'proof/frama-c/codebase/contexts/lldp_remote_lookup_lldpMgmtFindRemoteTableEntry.c', 'units': [], 'lib_entry': True, 'coverage': 'Full unsigned 32-bit tuple keys, first duplicate and final match, inactive and short-circuit skipped keys unwritten, empty unwritten/NULL/one-past tables, SIZE_MAX receive length without payload accesses, no helper calls.'}

EVA_CONTEXTS[('mqtt_sn/mqtt_sn_client_misc.c', 'mqttSnClientStoreMessageId')] = {'path': 'proof/frama-c/codebase/contexts/mqtt_sn_id_table_mqttSnClientStoreMessageId.c', 'units': [], 'lib_entry': True, 'coverage': 'Full uint16 key range; empty/uninitialized free slots, duplicate precedence, full table, noncanonical signed ownership, first/last updates and zero ID, inactive-field initialization preservation. No helpers.'}

EVA_CONTEXTS[('mqtt_sn/mqtt_sn_client_misc.c', 'mqttSnClientDiscardMessageId')] = {'path': 'proof/frama-c/codebase/contexts/mqtt_sn_id_table_mqttSnClientDiscardMessageId.c', 'units': [], 'lib_entry': True, 'coverage': 'Full uint16 key range; empty/uninitialized free slots, duplicate precedence, full table, noncanonical signed ownership, first/last updates and zero ID, inactive-field initialization preservation. No helpers.'}

EVA_CONTEXTS[('lldp/lldp.c', 'lldpSetReinitDelay')] = {'path': 'proof/frama-c/codebase/contexts/lldp_delay_wrapper_lldpSetReinitDelay.c', 'units': ['lldp/lldp_mgmt.c', '../Common/os_port_none.c'], 'lib_entry': True, 'coverage': 'Actual wrapper, range-checked management callee and pinned no-RTOS mutex bodies. Full uint32 values, NULL context, invalid boundaries with unwritten destination, valid bounds and preserved field after rejection. Unrelated pointers/mutex storage unwritten; no RTOS or concurrency claim.'}

EVA_CONTEXTS[('lldp/lldp.c', 'lldpSetTxDelay')] = {'path': 'proof/frama-c/codebase/contexts/lldp_delay_wrapper_lldpSetTxDelay.c', 'units': ['lldp/lldp_mgmt.c', '../Common/os_port_none.c'], 'lib_entry': True, 'coverage': 'Actual wrapper, range-checked management callee and pinned no-RTOS mutex bodies. Full uint32 values, NULL context, invalid boundaries with unwritten destination, valid bounds and preserved field after rejection. Unrelated pointers/mutex storage unwritten; no RTOS or concurrency claim.'}

EVA_CONTEXTS[('lldp/lldp.c', 'lldpSetMsgTxInterval')] = {'path': 'proof/frama-c/codebase/contexts/lldp_notify_wrapper_lldpSetMsgTxInterval.c', 'units': ['lldp/lldp_mgmt.c', 'lldp/lldp_misc.c', '../Common/os_port_none.c'], 'lib_entry': True, 'coverage': 'Actual management, port notification and no-RTOS mutex bodies. Full uint32 values in three range partitions; three initially unwritten flags; empty count with unwritten/NULL/one-past table pointer; invalid values with unwritten metadata. Independent contracts cover arbitrary valid uint_t table lengths. No RTOS/concurrency claim.'}

EVA_CONTEXTS[('lldp/lldp.c', 'lldpSetMsgTxHold')] = {'path': 'proof/frama-c/codebase/contexts/lldp_notify_wrapper_lldpSetMsgTxHold.c', 'units': ['lldp/lldp_mgmt.c', 'lldp/lldp_misc.c', '../Common/os_port_none.c'], 'lib_entry': True, 'coverage': 'Actual management, port notification and no-RTOS mutex bodies. Full uint32 values in three range partitions; three initially unwritten flags; empty count with unwritten/NULL/one-past table pointer; invalid values with unwritten metadata. Independent contracts cover arbitrary valid uint_t table lengths. No RTOS/concurrency claim.'}

EVA_CONTEXTS[('http/http_client.c', 'httpClientRegisterRandCallback')] = {'path': 'proof/frama-c/codebase/contexts/http_auth_field_httpClientRegisterRandCallback.c', 'units': [], 'lib_entry': True, 'coverage': 'Enabled HTTP authentication state setters. NULL context, initially unwritten destinations, nullable callback pointers stored without invocation. Mode setter covers full uint32 mode/old-selection values and full char domain; only first username byte initialized when Basic is requested. Unrelated metadata/password/buffer remain unwritten.'}

EVA_CONTEXTS[('http/http_client.c', 'httpClientSetAllowedAuthModes')] = {'path': 'proof/frama-c/codebase/contexts/http_auth_field_httpClientSetAllowedAuthModes.c', 'units': [], 'lib_entry': True, 'coverage': 'Enabled HTTP authentication state setters. NULL context, initially unwritten destinations, nullable callback pointers stored without invocation. Mode setter covers full uint32 mode/old-selection values and full char domain; only first username byte initialized when Basic is requested. Unrelated metadata/password/buffer remain unwritten.'}

EVA_CONTEXTS[('lldp/lldp.c', 'lldpSetAdminStatus')] = {'path': 'proof/frama-c/codebase/contexts/lldp_port_wrapper_lldpSetAdminStatus.c', 'units': ['lldp/lldp_mgmt.c', 'lldp/lldp_misc.c', '../Common/os_port_none.c'], 'lib_entry': True, 'coverage': 'Actual management, port notification and no-RTOS mutex bodies. Full uint32 index/status or all mask bytes, three initially unwritten ports, empty count with unwritten pointer, zero index with unwritten metadata. Invalid status at maximum index/count needs no port pointer. All valid indices partitioned into three constant call sites for From precision; independent contracts cover arbitrary valid uint_t table lengths.'}

EVA_CONTEXTS[('lldp/lldp.c', 'lldpSetBasicTlvFilter')] = {'path': 'proof/frama-c/codebase/contexts/lldp_port_wrapper_lldpSetBasicTlvFilter.c', 'units': ['lldp/lldp_mgmt.c', 'lldp/lldp_misc.c', '../Common/os_port_none.c'], 'lib_entry': True, 'coverage': 'Actual management, port notification and no-RTOS mutex bodies. Full uint32 index/status or all mask bytes, three initially unwritten ports, empty count with unwritten pointer, zero index with unwritten metadata. Invalid status at maximum index/count needs no port pointer. All valid indices partitioned into three constant call sites for From precision; independent contracts cover arbitrary valid uint_t table lengths.'}

EVA_CONTEXTS[('mqtt_sn/mqtt_sn_message.c', 'mqttSnParseWillTopicResp')] = {'path': 'proof/frama-c/codebase/contexts/mqtt_sn_will_response_mqttSnParseWillTopicResp.c', 'units': [], 'lib_entry': True, 'coverage': 'Actual byte response parser. Empty data permits NULL/one-past output, one-past input pointer formation; only accessed byte initialized. Full uint8 payload and size_t declared length including length<pos wrapping subtraction; separate and uninitialized outputs, final buffer byte and error preservation. No claim that length metadata validates an entire packet.'}

EVA_CONTEXTS[('mqtt_sn/mqtt_sn_message.c', 'mqttSnParseWillMsgResp')] = {'path': 'proof/frama-c/codebase/contexts/mqtt_sn_will_response_mqttSnParseWillMsgResp.c', 'units': [], 'lib_entry': True, 'coverage': 'Actual byte response parser. Empty data permits NULL/one-past output, one-past input pointer formation; only accessed byte initialized. Full uint8 payload and size_t declared length including length<pos wrapping subtraction; separate and uninitialized outputs, final buffer byte and error preservation. No claim that length metadata validates an entire packet.'}

EVA_CONTEXTS[('sntp/sntp_client.c', 'sntpClientSetVersion')] = {'path': 'proof/frama-c/codebase/contexts/sntp_tftp_field_sntpClientSetVersion.c', 'units': [], 'lib_entry': True, 'coverage': 'Actual SNTP/TFTP scalar and pointer field access. Full uint32 values, NULL context, invalid-version one-past context, unwritten destination fields, NULL/live/one-past interface pointers stored without dereference. Unrelated socket/network/payload fields remain unwritten.'}

EVA_CONTEXTS[('sntp/sntp_client.c', 'sntpClientSetTimeout')] = {'path': 'proof/frama-c/codebase/contexts/sntp_tftp_field_sntpClientSetTimeout.c', 'units': [], 'lib_entry': True, 'coverage': 'Actual SNTP/TFTP scalar and pointer field access. Full uint32 values, NULL context, invalid-version one-past context, unwritten destination fields, NULL/live/one-past interface pointers stored without dereference. Unrelated socket/network/payload fields remain unwritten.'}

EVA_CONTEXTS[('sntp/sntp_client.c', 'sntpClientBindToInterface')] = {'path': 'proof/frama-c/codebase/contexts/sntp_tftp_field_sntpClientBindToInterface.c', 'units': [], 'lib_entry': True, 'coverage': 'Actual SNTP/TFTP scalar and pointer field access. Full uint32 values, NULL context, invalid-version one-past context, unwritten destination fields, NULL/live/one-past interface pointers stored without dereference. Unrelated socket/network/payload fields remain unwritten.'}

EVA_CONTEXTS[('sntp/sntp_client.c', 'sntpClientGetKissCode')] = {'path': 'proof/frama-c/codebase/contexts/sntp_tftp_field_sntpClientGetKissCode.c', 'units': [], 'lib_entry': True, 'coverage': 'Actual SNTP/TFTP scalar and pointer field access. Full uint32 values, NULL context, invalid-version one-past context, unwritten destination fields, NULL/live/one-past interface pointers stored without dereference. Unrelated socket/network/payload fields remain unwritten.'}

EVA_CONTEXTS[('tftp/tftp_client.c', 'tftpClientBindToInterface')] = {'path': 'proof/frama-c/codebase/contexts/sntp_tftp_field_tftpClientBindToInterface.c', 'units': [], 'lib_entry': True, 'coverage': 'Actual SNTP/TFTP scalar and pointer field access. Full uint32 values, NULL context, invalid-version one-past context, unwritten destination fields, NULL/live/one-past interface pointers stored without dereference. Unrelated socket/network/payload fields remain unwritten.'}

EVA_CONTEXTS[('mqtt_sn/mqtt_sn_client_message.c', 'mqttSnClientProcessWillTopicResp')] = {'path': 'proof/frama-c/codebase/contexts/mqtt_sn_will_process_mqttSnClientProcessWillTopicResp.c', 'units': ['mqtt_sn/mqtt_sn_message.c'], 'lib_entry': True, 'coverage': 'Actual parser and response-state update. Full uint32 state/type and byte response, empty message with NULL/one-past context; skipped state permits unwritten type, skipped type permits unwritten outputs. Matching updates, wrapped length, embedded context.message alias and error preservation.'}

EVA_CONTEXTS[('mqtt_sn/mqtt_sn_client_message.c', 'mqttSnClientProcessWillMsgResp')] = {'path': 'proof/frama-c/codebase/contexts/mqtt_sn_will_process_mqttSnClientProcessWillMsgResp.c', 'units': ['mqtt_sn/mqtt_sn_message.c'], 'lib_entry': True, 'coverage': 'Actual parser and response-state update. Full uint32 state/type and byte response, empty message with NULL/one-past context; skipped state permits unwritten type, skipped type permits unwritten outputs. Matching updates, wrapped length, embedded context.message alias and error preservation.'}

EVA_CONTEXTS[('nat/nat_misc.c', 'natIsPublicInterface')] = {'path': 'proof/frama-c/codebase/contexts/nat_membership_natIsPublicInterface.c', 'units': [], 'lib_entry': True, 'coverage': 'Actual NAT membership predicate with all signed bool_t enables; NULL/inactive context, NULL/live/one-past pointer equality without pointee access. Private table uses default capacity four, unwritten inactive/empty metadata and unread suffix after first match. UINT_MAX counts with first/final in-bounds match are included; general contract requires an early match if count exceeds capacity.'}

EVA_CONTEXTS[('nat/nat_misc.c', 'natIsPrivateInterface')] = {'path': 'proof/frama-c/codebase/contexts/nat_membership_natIsPrivateInterface.c', 'units': [], 'lib_entry': True, 'coverage': 'Actual NAT membership predicate with all signed bool_t enables; NULL/inactive context, NULL/live/one-past pointer equality without pointee access. Private table uses default capacity four, unwritten inactive/empty metadata and unread suffix after first match. UINT_MAX counts with first/final in-bounds match are included; general contract requires an early match if count exceeds capacity.'}

EVA_CONTEXTS[('dns_sd/dns_sd_responder.c', 'dnsSdResponderStartProbing')] = {'path': 'proof/frama-c/codebase/contexts/dns_sd_reset_dnsSdResponderStartProbing.c', 'units': [], 'lib_entry': True, 'coverage': 'Actual service-state reset loop: NULL, zero count with unwritten/NULL/one-past services pointer, first write into uninitialized states, counts zero through four and arbitrary uint32 old enum values. Other service/context fields unwritten. Universal contract retains full uint_t count with writable separated storage.'}

EVA_CONTEXTS[('dns_sd/dns_sd_responder.c', 'dnsSdResponderLinkChangeEvent')] = {'path': 'proof/frama-c/codebase/contexts/dns_sd_reset_dnsSdResponderLinkChangeEvent.c', 'units': [], 'lib_entry': True, 'coverage': 'Actual service-state reset loop: NULL, zero count with unwritten/NULL/one-past services pointer, first write into uninitialized states, counts zero through four and arbitrary uint32 old enum values. Other service/context fields unwritten. Universal contract retains full uint_t count with writable separated storage.'}

EVA_CONTEXTS[('echo/echo_server_misc.c', 'echoServerRegisterTcpConnectionEvents')] = {'path': 'proof/frama-c/codebase/contexts/echo_events_echoServerRegisterTcpConnectionEvents.c', 'units': [], 'lib_entry': True, 'coverage': 'Actual TCP echo event selection with full uint32 enum and size_t position/length domains; inactive NULL/one-past output and unwritten metadata; active NULL/live/one-past socket pointers. No pointee or buffer reads; separate caller objects.'}

EVA_CONTEXTS[('mqtt_sn/mqtt_sn_message.c', 'mqttSnParsePingReq')] = {'path': 'proof/frama-c/codebase/contexts/mqtt_sn_ping_pointer_mqttSnParsePingReq.c', 'units': [], 'lib_entry': True, 'coverage': 'Actual pointer-returning PINGREQ parser, every in-array/one-past offset symbolically, output initially unwritten, message buffer and length initially unwritten. Only pos is read; declared length may be SIZE_MAX. Separate output pointer storage; no packet validity or NUL-termination claim.'}

EVA_CONTEXTS[('http/http_client.c', 'httpClientBindToInterface')] = {'path': 'proof/frama-c/codebase/contexts/more_client_field_httpClientBindToInterface.c', 'units': [], 'lib_entry': True, 'coverage': 'Actual client interface stores or SMTP scalar fields. Full uint32 values; NULL contexts; uninitialized destination and unrelated state; NULL/live/one-past interface pointers stored without pointee access. No helper or callback execution.'}

EVA_CONTEXTS[('ftp/ftp_client.c', 'ftpClientBindToInterface')] = {'path': 'proof/frama-c/codebase/contexts/more_client_field_ftpClientBindToInterface.c', 'units': [], 'lib_entry': True, 'coverage': 'Actual client interface stores or SMTP scalar fields. Full uint32 values; NULL contexts; uninitialized destination and unrelated state; NULL/live/one-past interface pointers stored without pointee access. No helper or callback execution.'}

EVA_CONTEXTS[('smtp/smtp_client.c', 'smtpClientBindToInterface')] = {'path': 'proof/frama-c/codebase/contexts/more_client_field_smtpClientBindToInterface.c', 'units': [], 'lib_entry': True, 'coverage': 'Actual client interface stores or SMTP scalar fields. Full uint32 values; NULL contexts; uninitialized destination and unrelated state; NULL/live/one-past interface pointers stored without pointee access. No helper or callback execution.'}

EVA_CONTEXTS[('syslog/syslog_client.c', 'syslogClientBindToInterface')] = {'path': 'proof/frama-c/codebase/contexts/more_client_field_syslogClientBindToInterface.c', 'units': [], 'lib_entry': True, 'coverage': 'Actual client interface stores or SMTP scalar fields. Full uint32 values; NULL contexts; uninitialized destination and unrelated state; NULL/live/one-past interface pointers stored without pointee access. No helper or callback execution.'}

EVA_CONTEXTS[('web_socket/web_socket.c', 'webSocketBindToInterface')] = {'path': 'proof/frama-c/codebase/contexts/more_client_field_webSocketBindToInterface.c', 'units': [], 'lib_entry': True, 'coverage': 'Actual client interface stores or SMTP scalar fields. Full uint32 values; NULL contexts; uninitialized destination and unrelated state; NULL/live/one-past interface pointers stored without pointee access. No helper or callback execution.'}

EVA_CONTEXTS[('smtp/smtp_client.c', 'smtpClientSetTimeout')] = {'path': 'proof/frama-c/codebase/contexts/more_client_field_smtpClientSetTimeout.c', 'units': [], 'lib_entry': True, 'coverage': 'Actual client interface stores or SMTP scalar fields. Full uint32 values; NULL contexts; uninitialized destination and unrelated state; NULL/live/one-past interface pointers stored without pointee access. No helper or callback execution.'}

EVA_CONTEXTS[('smtp/smtp_client.c', 'smtpClientGetReplyCode')] = {'path': 'proof/frama-c/codebase/contexts/more_client_field_smtpClientGetReplyCode.c', 'units': [], 'lib_entry': True, 'coverage': 'Actual client interface stores or SMTP scalar fields. Full uint32 values; NULL contexts; uninitialized destination and unrelated state; NULL/live/one-past interface pointers stored without pointee access. No helper or callback execution.'}

EVA_CONTEXTS[('nts/nts_client.c', 'ntsClientSetTimeout')] = {'path': 'proof/frama-c/codebase/contexts/nts_field_ntsClientSetTimeout.c', 'units': [], 'lib_entry': True, 'coverage': 'Actual NTS scalar/interface/callback field access. Full uint32 values, NULL contexts, unwritten destination/unrelated state, NULL/live/one-past interface pointers, and NULL/two matching callback pointers. Callback counter stays zero; no callbacks or other callees executed.'}

EVA_CONTEXTS[('nts/nts_client.c', 'ntsClientBindToInterface')] = {'path': 'proof/frama-c/codebase/contexts/nts_field_ntsClientBindToInterface.c', 'units': [], 'lib_entry': True, 'coverage': 'Actual NTS scalar/interface/callback field access. Full uint32 values, NULL contexts, unwritten destination/unrelated state, NULL/live/one-past interface pointers, and NULL/two matching callback pointers. Callback counter stays zero; no callbacks or other callees executed.'}

EVA_CONTEXTS[('nts/nts_client.c', 'ntsClientGetKissCode')] = {'path': 'proof/frama-c/codebase/contexts/nts_field_ntsClientGetKissCode.c', 'units': [], 'lib_entry': True, 'coverage': 'Actual NTS scalar/interface/callback field access. Full uint32 values, NULL contexts, unwritten destination/unrelated state, NULL/live/one-past interface pointers, and NULL/two matching callback pointers. Callback counter stays zero; no callbacks or other callees executed.'}

EVA_CONTEXTS[('nts/nts_client.c', 'ntsClientRegisterTlsInitCallback')] = {'path': 'proof/frama-c/codebase/contexts/nts_field_ntsClientRegisterTlsInitCallback.c', 'units': [], 'lib_entry': True, 'coverage': 'Actual NTS scalar/interface/callback field access. Full uint32 values, NULL contexts, unwritten destination/unrelated state, NULL/live/one-past interface pointers, and NULL/two matching callback pointers. Callback counter stays zero; no callbacks or other callees executed.'}

EVA_CONTEXTS[('nts/nts_client.c', 'ntsClientRegisterRandCallback')] = {'path': 'proof/frama-c/codebase/contexts/nts_field_ntsClientRegisterRandCallback.c', 'units': [], 'lib_entry': True, 'coverage': 'Actual NTS scalar/interface/callback field access. Full uint32 values, NULL contexts, unwritten destination/unrelated state, NULL/live/one-past interface pointers, and NULL/two matching callback pointers. Callback counter stays zero; no callbacks or other callees executed.'}

EVA_CONTEXTS[('ipv6/ipv6.c', 'ipv6GetGlobalAddrState')] = {'path': 'proof/frama-c/codebase/contexts/ipv6_global_state_ipv6GetGlobalAddrState.c', 'units': [], 'lib_entry': True, 'coverage': 'Actual IPv6 global-address state getter, default three slots, full uint32 indices and enum states. Explicit unsigned increment wrap: UINT_MAX selects slot zero. NULL and one-past invalid-index interfaces; only selected state initialized on the wrap control. No interface writes.'}

EVA_CONTEXTS[('ipv4/ipv4_misc.c', 'ipv4IsHostAddrValid')] = {'path': 'proof/frama-c/codebase/contexts/ipv4_table_query_ipv4IsHostAddrValid.c', 'units': [], 'lib_entry': True, 'coverage': 'Actual fixed-table IPv4 query. Host validity uses default one-slot list and full uint32 enum. ARP uses default eight entries, full uint32 key/owner states, free uninitialized keys, unread suffix after an early match, duplicate keys and first-match removal controls. No table writes by either target.'}

EVA_CONTEXTS[('ipv4/arp_cache.c', 'arpFindEntry')] = {'path': 'proof/frama-c/codebase/contexts/ipv4_table_query_arpFindEntry.c', 'units': [], 'lib_entry': True, 'coverage': 'Actual fixed-table IPv4 query. Host validity uses default one-slot list and full uint32 enum. ARP uses default eight entries, full uint32 key/owner states, free uninitialized keys, unread suffix after an early match, duplicate keys and first-match removal controls. No table writes by either target.'}

EVA_CONTEXTS[('mqtt_sn/mqtt_sn_message.c', 'mqttSnParseConnAck')] = {'path': 'proof/frama-c/codebase/contexts/mqtt_sn_connack_mqttSnParseConnAck.c', 'units': [], 'lib_entry': True, 'coverage': 'Actual byte response parser. Empty data permits NULL/one-past output, one-past input pointer formation; only accessed byte initialized. Full uint8 payload and size_t declared length including length<pos wrapping subtraction; separate and uninitialized outputs, final buffer byte and error preservation. No claim that length metadata validates an entire packet.'}

EVA_CONTEXTS[('core/net_misc.c', 'netAttachLinkChangeCallback')] = {'path': 'proof/frama-c/codebase/contexts/net_callback_attach_netAttachLinkChangeCallback.c', 'units': [], 'lib_entry': True, 'coverage': 'Actual callback-table insertion. NULL callback remains a free slot, first-free selection, full table, sparse free entries, uninitialized free payload and suffix, full uint32 period, NULL/live/one-past opaque pointers, no callback invocation. Default six-slot tables.'}

EVA_CONTEXTS[('core/net_misc.c', 'netAttachTimerCallback')] = {'path': 'proof/frama-c/codebase/contexts/net_callback_attach_netAttachTimerCallback.c', 'units': [], 'lib_entry': True, 'coverage': 'Actual callback-table insertion. NULL callback remains a free slot, first-free selection, full table, sparse free entries, uninitialized free payload and suffix, full uint32 period, NULL/live/one-past opaque pointers, no callback invocation. Default six-slot tables.'}

EVA_CONTEXTS[('nts/nts_debug.c', 'ntsGetParamName')] = {'path': 'proof/frama-c/codebase/contexts/nts_debug_name_ntsGetParamName.c', 'units': [], 'lib_entry': True, 'coverage': 'Full uint32 key partitions, duplicate-first selection, NULL/one-past returned names without dereferencing their payload, uninitialized skipped names, exact Unknown fallback, zero-length NULL/one-past/unwritten tables. Debug-enabled profile; termination only under the explicit count condition.'}

EVA_CONTEXTS[('ipv4/ipv4_misc.c', 'ipv4GetBroadcastAddr')] = {'path': 'proof/frama-c/codebase/contexts/ipv4_broadcast_ipv4GetBroadcastAddr.c', 'units': ['proof/frama-c/codebase/strategies/ipv4_broadcast.c'], 'lib_entry': True, 'coverage': 'Actual broadcast getter: NULL errors without other pointer validity, no-address output one-past, unread address/mask in invalid slot, full uint32 enum/address/mask domains, separate output, address self-alias and mask self-alias including initially unwritten mask. Default one-slot profile.'}

EVA_CONTEXTS[('mqtt_sn/mqtt_sn_message.c', 'mqttSnParseGwInfo')] = {'path': 'proof/frama-c/codebase/contexts/mqtt_sn_gwinfo_mqttSnParseGwInfo.c', 'units': [], 'lib_entry': True, 'coverage': 'Actual GWINFO header parser. Full uint8 ID and uint64 declared length, unsigned underflow, NULL/one-past empty outputs, uninitialized payload, returned one-past gateway address, ID self-alias and length output aliasing message.pos. Three distinct output regions required for simultaneous value guarantees; no blanket message/output separation.'}

EVA_CONTEXTS[('ipv4/ipv4_misc.c', 'ipv4IsTentativeAddr')] = {'path': 'proof/frama-c/codebase/contexts/ipv4_classification_ipv4IsTentativeAddr.c', 'units': [], 'lib_entry': True, 'coverage': 'Actual IPv4 tentative lookup and address-scope classification. Default one-slot table, full uint32 state/key/address, unused address unwritten on non-tentative state, metadata frames. Scope caller spans full uint32 plus each classification boundary. No helper bodies.'}

EVA_CONTEXTS[('ipv4/ipv4_misc.c', 'ipv4GetAddrScope')] = {'path': 'proof/frama-c/codebase/contexts/ipv4_classification_ipv4GetAddrScope.c', 'units': [], 'lib_entry': True, 'coverage': 'Actual IPv4 tentative lookup and address-scope classification. Default one-slot table, full uint32 state/key/address, unused address unwritten on non-tentative state, metadata frames. Scope caller spans full uint32 plus each classification boundary. No helper bodies.'}

EVA_CONTEXTS[('ipv4/ipv4_misc.c', 'ipv4IsLocalHostAddr')] = {'path': 'proof/frama-c/codebase/contexts/ipv4_local_host_ipv4IsLocalHostAddr.c', 'units': [], 'lib_entry': True, 'coverage': 'Actual local-host classification: loopback NULL/one-past context, empty count with uninitialized table pointer, early match with unwritten suffix, inactive uninitialized address fields, full uint32 keys and state; three interfaces/default one address each.'}

EVA_CONTEXTS[('web_socket/web_socket.c', 'webSocketRegisterRandCallback')] = {'path': 'proof/frama-c/codebase/contexts/websocket_global_callback_webSocketRegisterRandCallback.c', 'units': [], 'lib_entry': True, 'coverage': 'Actual global callback setter. NULL rejection from NULL and previously stored values; two compatible callback symbols, exact stores/replacements and initialization. Callback symbols are never invoked; no callback-effect assumptions.'}

EVA_CONTEXTS[('ipv4/ipv4_misc.c', 'ipv4GetPrefixLength')] = {'path': 'proof/frama-c/codebase/contexts/ipv4_prefix_length_ipv4GetPrefixLength.c', 'units': ['../Common/cpu_endian.c'], 'lib_entry': True, 'coverage': 'Full uint32 network mask, exact leading-one prefix and first-zero bit, constant boundary lengths, noncontiguous mask and first-bit-zero controls. Uses actual swapInt32 body; helper independently rechecked.'}

EVA_CONTEXTS[('ipv4/ipv4_misc.c', 'ipv4CompPrefix')] = {'path': 'proof/frama-c/codebase/contexts/ipv4_prefix_compare_ipv4CompPrefix.c', 'units': ['../Common/cpu_endian.c'], 'lib_entry': True, 'coverage': 'Full uint32 address pairs and full size_t lengths, branch-separated zero/partial/full/oversized calls, same-address and subnet controls. Actual swapInt32 body; helper separately rechecked.'}

EVA_CONTEXTS[('ipv4/ipv4_misc.c', 'ipv4CompPrefix')] = {'path': 'proof/frama-c/codebase/contexts/ipv4_prefix_compare_ipv4CompPrefix.c', 'units': ['../Common/cpu_endian.c', 'proof/frama-c/codebase/strategies/ipv4_prefix_compare.c'], 'lib_entry': True, 'coverage': 'Full uint32 address pairs and full size_t lengths, branch-separated zero/partial/full/oversized calls, same-address and subnet controls. Actual swapInt32 body; helper separately rechecked.'}

EVA_CONTEXTS[('ipv4/ipv4_misc.c', 'ipv4IsOnLink')] = {'path': 'proof/frama-c/codebase/contexts/ipv4_subnet_predicate_ipv4IsOnLink.c', 'units': [], 'lib_entry': True, 'coverage': 'Default one-slot IPv4 subnet predicates; full uint32 state/key/address/mask, inactive unwritten address/mask, pure frames, TENTATIVE and unnamed active states, directed broadcast versus /32 mask, global-broadcast NULL/one-past interface bypass. No contiguous-mask assumption.'}

EVA_CONTEXTS[('ipv4/ipv4_misc.c', 'ipv4IsBroadcastAddr')] = {'path': 'proof/frama-c/codebase/contexts/ipv4_subnet_predicate_ipv4IsBroadcastAddr.c', 'units': [], 'lib_entry': True, 'coverage': 'Default one-slot IPv4 subnet predicates; full uint32 state/key/address/mask, inactive unwritten address/mask, pure frames, TENTATIVE and unnamed active states, directed broadcast versus /32 mask, global-broadcast NULL/one-past interface bypass. No contiguous-mask assumption.'}

EVA_CONTEXTS[('modbus/modbus_client.c', 'modbusClientGetExceptionCode')] = {'path': 'proof/frama-c/codebase/contexts/modbus_exception_getter_modbusClientGetExceptionCode.c', 'units': [], 'lib_entry': True, 'coverage': 'NULL context/output, one-past unused companion pointers, unwritten source and output on error, exact full uint32 enum copy, output initialization, self-alias output and unchanged unrelated storage.'}

EVA_CONTEXTS[('mqtt/mqtt_client.c', 'mqttClientRegisterCallbacks')] = {'path': 'proof/frama-c/codebase/contexts/mqtt_callback_copy_mqttClientRegisterCallbacks.c', 'units': [], 'lib_entry': True, 'coverage': 'TLS-enabled ten-field callback structure copy. NULL context with NULL/unwritten/one-past source, independent NULL/A/B choices for every typed callback field, unwritten destination, exact/self copy, all-NULL replacement and unchanged unrelated fields. Callbacks are never invoked.'}

EVA_CONTEXTS[('core/net_misc.c', 'netDetachLinkChangeCallback')] = {'path': 'proof/frama-c/codebase/contexts/net_callback_detach_netDetachLinkChangeCallback.c', 'units': [], 'lib_entry': True, 'coverage': 'Six-slot complete removal scan. Fully initialized table with rotating per-slot matching/mismatch and NULL/A/B callbacks, NULL/live/one-past opaque pointers; separate deterministic partial-initialization table checks short-circuit unread fields and duplicate clearing. No callback invoked.'}

EVA_CONTEXTS[('core/net_misc.c', 'netDetachTimerCallback')] = {'path': 'proof/frama-c/codebase/contexts/net_callback_detach_netDetachTimerCallback.c', 'units': [], 'lib_entry': True, 'coverage': 'Six-slot complete removal scan. Fully initialized table with rotating per-slot matching/mismatch and NULL/A/B callbacks, NULL/live/one-past opaque pointers; separate deterministic partial-initialization table checks short-circuit unread fields and duplicate clearing. No callback invoked.'}

EVA_CONTEXTS[('ipv6/ipv6_misc.c', 'ipv6GetCommonPrefixLength')] = {'path': 'proof/frama-c/codebase/contexts/ipv6_common_prefix_ipv6GetCommonPrefixLength.c', 'units': [], 'lib_entry': True, 'coverage': 'Independent full uint8 values in all sixteen byte positions, exact common-prefix length, self alias, and first-byte mismatch with unwritten suffix. Actual byte-member accesses only, no libc helper.'}

EVA_CONTEXTS[('web_socket/web_socket_misc.c', 'webSocketCheckStatusCode')] = {'path': 'proof/frama-c/codebase/contexts/websocket_status_code_webSocketCheckStatusCode.c', 'units': [], 'lib_entry': True, 'coverage': 'Full uint16 status-code domain, exact accepted sets 1000..1003, 1007..1011 and 3000..65535. Boundary/gap controls explicitly retain 5000 and UINT16_MAX acceptance. Actual implementation predicate, not protocol compliance.'}

EVA_CONTEXTS[('ipv6/ipv6_misc.c', 'ipv6ChangeAddrState')] = {'path': 'proof/frama-c/codebase/contexts/ipv6_state_change_ipv6ChangeAddrState.c', 'units': [], 'lib_entry': True, 'coverage': 'Default configuration without IPV6_CHANGE_ADDR_STATE_HOOK. Full uint32 old/new state, changed/same state, unwritten lifetime fields, and a const-qualified view passed only on the no-write branch. Native controls additionally use actual static const storage.'}

EVA_CONTEXTS[('http/http_client_misc.c', 'httpClientChangeState')] = {'path': 'proof/frama-c/codebase/contexts/http_state_clock_httpClientChangeState.c', 'units': ['../Common/os_port_none.c'], 'lib_entry': True, 'coverage': 'Full uint32 state and initialized clock, unwritten destination fields, exact state, initialized timestamp, untouched unrelated state/timeout, repeated call. Actual pinned no-RTOS clock; no clock-accuracy/asynchronous-update claim. Uses existing clock declaration, independently rechecked.'}

EVA_CONTEXTS[('http/http_client_misc.c', 'httpClientChangeRequestState')] = {'path': 'proof/frama-c/codebase/contexts/http_state_clock_httpClientChangeRequestState.c', 'units': ['../Common/os_port_none.c'], 'lib_entry': True, 'coverage': 'Full uint32 state and initialized clock, unwritten destination fields, exact state, initialized timestamp, untouched unrelated state/timeout, repeated call. Actual pinned no-RTOS clock; no clock-accuracy/asynchronous-update claim. Uses existing clock declaration, independently rechecked.'}

EVA_CONTEXTS[('core/net_misc.c', 'netStartTimer')] = {'path': 'proof/frama-c/codebase/contexts/persist_timer_start_netStartTimer.c', 'units': ['../Common/os_port_none.c'], 'lib_entry': True, 'coverage': 'Full uint32 interval/clock, unwritten destination fields, exact non-clock timer fields and clock-field initialization, untouched adjacent guard and unrelated socket fields. Actual pinned no-RTOS clock; no exact-time/asynchronous-update claim. Timer helper contract is separately checked with actual clock body.'}

EVA_CONTEXTS[('core/tcp_misc.c', 'tcpStartPersistTimer')] = {'path': 'proof/frama-c/codebase/contexts/persist_timer_start_tcpStartPersistTimer.c', 'units': ['core/net_misc.c', '../Common/os_port_none.c'], 'lib_entry': True, 'coverage': 'Full uint32 interval/clock, unwritten destination fields, exact non-clock timer fields and clock-field initialization, untouched adjacent guard and unrelated socket fields. Actual pinned no-RTOS clock; no exact-time/asynchronous-update claim. Timer helper contract is separately checked with actual clock body.'}

EVA_CONTEXTS[('core/net_misc.c', 'netTimerExpired')] = {'path': 'proof/frama-c/codebase/contexts/timer_query_bounds_netTimerExpired.c', 'units': ['../Common/os_port_none.c'], 'lib_entry': True, 'coverage': 'No-RTOS clock, full signed running flag and uint32 start/interval/tick, stopped timer with unwritten start/interval, actual const stopped timer and negative running flag with zero interval. Claims normalization, stopped/zero-interval behavior and remaining-time bounds, not an exact volatile-time deadline theorem.'}

EVA_CONTEXTS[('core/net_misc.c', 'netGetRemainingTime')] = {'path': 'proof/frama-c/codebase/contexts/timer_query_bounds_netGetRemainingTime.c', 'units': ['../Common/os_port_none.c'], 'lib_entry': True, 'coverage': 'No-RTOS clock, full signed running flag and uint32 start/interval/tick, stopped timer with unwritten start/interval, actual const stopped timer and negative running flag with zero interval. Claims normalization, stopped/zero-interval behavior and remaining-time bounds, not an exact volatile-time deadline theorem.'}

EVA_CONTEXTS[('ftp/ftp_client_misc.c', 'ftpClientChangeState')] = {'path': 'proof/frama-c/codebase/contexts/more_state_clock_ftpClientChangeState.c', 'units': ['../Common/os_port_none.c'], 'lib_entry': True, 'coverage': 'Full uint32 state and clock, unwritten destination fields, exact state, initialized timestamp, untouched replyCode/timeout, repeated call. Actual pinned no-RTOS clock and independently checked existing declaration. No exact-time/asynchronous-update claim.'}

EVA_CONTEXTS[('smtp/smtp_client_misc.c', 'smtpClientChangeState')] = {'path': 'proof/frama-c/codebase/contexts/more_state_clock_smtpClientChangeState.c', 'units': ['../Common/os_port_none.c'], 'lib_entry': True, 'coverage': 'Full uint32 state and clock, unwritten destination fields, exact state, initialized timestamp, untouched replyCode/timeout, repeated call. Actual pinned no-RTOS clock and independently checked existing declaration. No exact-time/asynchronous-update claim.'}

EVA_CONTEXTS[('nat/nat.c', 'natStart')] = {'path': 'proof/frama-c/codebase/contexts/nat_operation_natStart.c', 'units': ['core/net.c', '../Common/os_port_none.c'], 'lib_entry': False, 'coverage': 'NULL; separate zero, full negative and full positive running-flag call sites retain all signed flags while avoiding a merged From SELF dependency. Untouched unwritten metadata. Stop additionally zero count with unwritten pointer, separate constant-count 0..4 call sites and unwritten session protocols/remaining fields. Repeated calls. Actual no-RTOS locks; INFO trace disabled.'}

EVA_CONTEXTS[('nat/nat.c', 'natStop')] = {'path': 'proof/frama-c/codebase/contexts/nat_operation_natStop.c', 'units': ['core/net.c', '../Common/os_port_none.c'], 'lib_entry': False, 'coverage': 'NULL; separate zero, full negative and full positive running-flag call sites retain all signed flags while avoiding a merged From SELF dependency. Untouched unwritten metadata. Stop additionally zero count with unwritten pointer, separate constant-count 0..4 call sites and unwritten session protocols/remaining fields. Repeated calls. Actual no-RTOS locks; INFO trace disabled.'}

EVA_CONTEXTS[('nts/nts_client_misc.c', 'ntsClientChangeState')] = {'path': 'proof/frama-c/codebase/contexts/nts_state_clock_ntsClientChangeState.c', 'units': ['../Common/os_port_none.c'], 'lib_entry': True, 'coverage': 'Full uint32 state and clock, unwritten destination fields, exact state, initialized timestamp, untouched kissCode/timeout, repeated call. Actual pinned no-RTOS clock and independently checked existing declaration. No exact-time/asynchronous-update claim.'}

EVA_CONTEXTS[('nat/nat.c', 'natClearPortForwardingRule')] = {'path': 'proof/frama-c/codebase/contexts/nat_rule_clear_natClearPortForwardingRule.c', 'units': ['core/net.c', '../Common/os_port_none.c'], 'lib_entry': False, 'coverage': 'NULL/full uint32 index; explicit empty-table/full-index, full-count/UINT32_MAX-index and four-entry/out-of-range-index error sites with checked bounds and rule/lock pointers unwritten. This refined caller covers full scalar domains separately, not every ordered count/index pair from the first imprecise caller; four separate selected slots with full counts index+1..UINT32_MAX, selected protocol unwritten, other protocols marked, unused fields unwritten, repeated calls. Only selected entry storage is required, not the entire declared count. Actual no-RTOS lock bodies.'}

EVA_CONTEXTS[('nat/nat.c', 'natSetPortRangeForwardingRule')] = {'path': 'proof/frama-c/codebase/contexts/nat_rule_range_natSetPortRangeForwardingRule.c', 'units': ['core/net.c', '../Common/os_port_none.c'], 'lib_entry': False, 'coverage': 'NULL context, NULL private interface with unused live/one-past context, explicit error-count/index sites, full invalid-protocol intervals, four selected slots per TCP/UDP with full uint16 port triples and uint32 IP/count values, live/one-past stored private interface, initially unwritten selected fields and marked other protocols. Only selected rule storage required; inverted and wrapping port ranges retained. Actual no-RTOS locks.'}

EVA_CONTEXTS[('nat/nat.c', 'natSetPortForwardingRule')] = {'path': 'proof/frama-c/codebase/contexts/nat_rule_single_natSetPortForwardingRule.c', 'units': ['core/net.c', '../Common/os_port_none.c'], 'lib_entry': False, 'coverage': 'NULL context, NULL private interface with unused live/one-past context, explicit error-count/index sites, full invalid-protocol intervals, four selected slots per TCP/UDP with full uint16 public/private ports and uint32 IP/count, live/one-past stored private interface, initially unwritten selected fields and marked other protocols. Exact equal public endpoints and equal private endpoints; actual range setter and no-RTOS locks separately checked.'}

EVA_CONTEXTS[('nat/nat.c', 'natSetPublicInterface')] = {'path': 'proof/frama-c/codebase/contexts/nat_public_interface_natSetPublicInterface.c', 'units': ['core/net.c', '../Common/os_port_none.c'], 'lib_entry': False, 'coverage': 'NULL context, NULL interface with unused live/one-past context; live/one-past stored interface; zero count with session pointer unwritten; four-entry backing with count 0..4 and initially unwritten protocols, plus a separate fully initialized symbolic-marker table for untouched-suffix value frames and repeated calls. Full uint32 marker; actual no-RTOS locks.'}

EVA_CONTEXTS[('nat/nat_misc.c', 'natTick')] = {'path': 'proof/frama-c/codebase/contexts/nat_tick_natTick.c', 'units': ['../Common/os_port_none.c'], 'lib_entry': True, 'coverage': 'NULL, empty with sessions pointer unwritten, counts 0..4 and all zero protocols with timestamps unwritten; TCP/UDP/ICMP/full uint32 other protocol with full uint32 timestamps/ticks, metadata and unused-field frames, repeat. Actual pinned no-RTOS clock. No exact volatile-time theorem.'}

EVA_CONTEXTS[('nat/nat_misc.c', 'natCreateSession')] = {'path': 'proof/frama-c/codebase/contexts/nat_session_select_natCreateSession.c', 'units': ['../Common/os_port_none.c'], 'lib_entry': True, 'coverage': 'Empty with table pointer unwritten; first/second free with counts through UINT32_MAX and unread suffix/timestamps; sole occupied with timestamp unwritten; 2..4 occupied entries/full uint32 nonzero protocols/timestamps/tick, selected pointer membership/readability/init and frames/repeat. Actual no-RTOS clock; no exact oldest-time theorem.'}

EVA_CONTEXTS[('nat/nat.c', 'natDeinit')] = {'path': 'proof/frama-c/codebase/contexts/nat_deinit_natDeinit.c', 'units': ['core/net.c', '../Common/os_port_none.c'], 'lib_entry': False, 'coverage': 'NULL, context with only lock pointer initialized, unwritten net nat pointer/mutex, all context bytes cleared/initialized; reset lock pointer before repeat with full uint32 session/rule counts and signed running, unused unwritten backing tables unchanged. Actual no-RTOS locks and existing memset library model.'}

EVA_CONTEXTS[('http/http_client_misc.c', 'httpClientCheckTimeout')] = {'path': 'proof/frama-c/codebase/contexts/client_timeout_httpClientCheckTimeout.c', 'units': ['../Common/os_port_none.c'], 'lib_entry': True, 'coverage': 'Full independent uint32 start/timeout/tick, unread unrelated state, error-domain and pure input-frame assertions, repeat with fresh tick. Actual non-RTOS branch and pinned clock; no exact volatile-time postcondition.'}

EVA_CONTEXTS[('ftp/ftp_client_misc.c', 'ftpClientCheckTimeout')] = {'path': 'proof/frama-c/codebase/contexts/client_timeout_ftpClientCheckTimeout.c', 'units': ['../Common/os_port_none.c'], 'lib_entry': True, 'coverage': 'Full independent uint32 start/timeout/tick, unread unrelated state, error-domain and pure input-frame assertions, repeat with fresh tick. Actual non-RTOS branch and pinned clock; no exact volatile-time postcondition.'}

EVA_CONTEXTS[('smtp/smtp_client_misc.c', 'smtpClientCheckTimeout')] = {'path': 'proof/frama-c/codebase/contexts/client_timeout_smtpClientCheckTimeout.c', 'units': ['../Common/os_port_none.c'], 'lib_entry': True, 'coverage': 'Full independent uint32 start/timeout/tick, unread unrelated state, error-domain and pure input-frame assertions, repeat with fresh tick. Actual non-RTOS branch and pinned clock; no exact volatile-time postcondition.'}

EVA_CONTEXTS[('modbus/modbus_client_misc.c', 'modbusClientCheckTimeout')] = {'path': 'proof/frama-c/codebase/contexts/client_timeout_modbusClientCheckTimeout.c', 'units': ['../Common/os_port_none.c'], 'lib_entry': True, 'coverage': 'Full independent uint32 start/timeout/tick, unread unrelated state, error-domain and pure input-frame assertions, repeat with fresh tick. Actual non-RTOS branch and pinned clock; no exact volatile-time postcondition.'}

EVA_CONTEXTS[('mqtt/mqtt_client_misc.c', 'mqttClientCheckTimeout')] = {'path': 'proof/frama-c/codebase/contexts/client_timeout_mqttClientCheckTimeout.c', 'units': ['../Common/os_port_none.c'], 'lib_entry': True, 'coverage': 'Full independent uint32 start/timeout/tick, unread unrelated state, error-domain and pure input-frame assertions, repeat with fresh tick. Actual non-RTOS branch and pinned clock; no exact volatile-time postcondition.'}

EVA_CONTEXTS[('sntp/sntp_client_misc.c', 'sntpClientCheckTimeout')] = {'path': 'proof/frama-c/codebase/contexts/sntp_timeout_sntpClientCheckTimeout.c', 'units': ['../Common/os_port_none.c'], 'lib_entry': True, 'coverage': 'Independent full uint32 start/timeout/retransmit-start/retransmit-timeout/tick; state initially unwritten then full uint32 initialized, conditional state/init/backoff and unchanged error-path assertions. Actual non-RTOS branch/clock. No exact volatile-deadline postcondition.'}

EVA_CONTEXTS[('web_socket/web_socket_misc.c', 'webSocketChangeState')] = {'path': 'proof/frama-c/codebase/contexts/websocket_state_clock_webSocketChangeState.c', 'units': ['../Common/os_port_none.c'], 'lib_entry': True, 'coverage': 'Full uint32 state/ticks, all destinations initially unwritten, exact main state/reset substates/init and unused timeout/buffer lengths/endpoint, repeat. Actual pinned no-RTOS clock; no exact volatile-time postcondition.'}

EVA_CONTEXTS[('ppp/ppp_fsm.c', 'pppChangeState')] = {'path': 'proof/frama-c/codebase/contexts/ppp_state_pppChangeState.c', 'units': [], 'lib_entry': False, 'coverage': 'Full uint32 new state, initially unwritten destination and unrelated identifier/counters/timestamp; repeated call with full uint32 metadata marker and frame assertions. Ordinary below-INFO tracing profile only.'}

EVA_CONTEXTS[('ppp/lcp.c', 'lcpZeroRestartCount')] = {'path': 'proof/frama-c/codebase/contexts/ppp_zero_clock_lcpZeroRestartCount.c', 'units': ['../Common/os_port_none.c'], 'lib_entry': True, 'coverage': 'Full uint32 ticks, initially unwritten counter/timestamp and unrelated local/other-FSM fields, zero/init/frame checks; repeat with full uint32 metadata marker and prior counter. Actual no-RTOS clock below INFO tracing; no exact volatile-time postcondition.'}

EVA_CONTEXTS[('ppp/ipcp.c', 'ipcpZeroRestartCount')] = {'path': 'proof/frama-c/codebase/contexts/ppp_zero_clock_ipcpZeroRestartCount.c', 'units': ['../Common/os_port_none.c'], 'lib_entry': True, 'coverage': 'Full uint32 ticks, initially unwritten counter/timestamp and unrelated local/other-FSM fields, zero/init/frame checks; repeat with full uint32 metadata marker and prior counter. Actual no-RTOS clock below INFO tracing; no exact volatile-time postcondition.'}

EVA_CONTEXTS[('ppp/ipv6cp.c', 'ipv6cpZeroRestartCount')] = {'path': 'proof/frama-c/codebase/contexts/ppp_zero_clock_ipv6cpZeroRestartCount.c', 'units': ['../Common/os_port_none.c'], 'lib_entry': True, 'coverage': 'Full uint32 ticks, initially unwritten counter/timestamp and unrelated local/other-FSM fields, zero/init/frame checks; repeat with full uint32 metadata marker and prior counter. Actual no-RTOS clock below INFO tracing; no exact volatile-time postcondition.'}

EVA_CONTEXTS[('nat/nat_misc.c', 'natMatchPortForwardingRule')] = {'path': 'proof/frama-c/codebase/contexts/nat_rule_match_natMatchPortForwardingRule.c', 'units': [], 'lib_entry': False, 'coverage': 'Empty table with pointer/protocol unwritten; inbound protocol/lower-bound short circuits; NONE protocol first match with UINT32_MAX declared count and unread suffix; outbound interface/protocol/IP/lower-bound short circuits and prefix-only storage; two-entry full uint32 protocol/IP and all uint16 ports/ranges with exact first-match assertions; NULL/live/one-past opaque interfaces, no pointee reads.'}

EVA_CONTEXTS[('nat/nat_misc.c', 'natMatchSession')] = {'path': 'proof/frama-c/codebase/contexts/nat_session_match_natMatchSession.c', 'units': [], 'lib_entry': False, 'coverage': 'Empty table with pointer/protocol unwritten; inbound/outbound interface, protocol, each IP, first port and ICMP ID short circuits; UINT32_MAX declared count with first matching entry and unread suffix/timestamp; full uint16 ICMP types per direction; NONE and unknown protocols; two-entry full uint32 protocol/IP and uint16 port/query/type symbolic earliest-match checks; NULL/live/one-past opaque interfaces; no interface or lock pointee reads.'}

# NAT session caller scenarios are separate checked void helpers to limit WP formula growth.

EVA_CONTEXTS[('dhcp/dhcp_client_misc.c', 'dhcpClientComputeElapsedTime')] = {'path': 'proof/frama-c/codebase/contexts/dhcp_elapsed_dhcpClientComputeElapsedTime.c', 'units': ['../Common/os_port_none.c', '../Common/cpu_endian.c'], 'lib_entry': True, 'coverage': 'Full uint32 timestamp/tick and v6 retransmission count; unrelated state unwritten; pure input frames; repeated fresh tick. V6 first transmission with timestamp unwritten returns zero. Actual clock and swapInt16 bodies; exact volatile-time relation checked only natively.'}

EVA_CONTEXTS[('dhcpv6/dhcpv6_client_misc.c', 'dhcpv6ClientComputeElapsedTime')] = {'path': 'proof/frama-c/codebase/contexts/dhcp_elapsed_dhcpv6ClientComputeElapsedTime.c', 'units': ['../Common/os_port_none.c', '../Common/cpu_endian.c'], 'lib_entry': True, 'coverage': 'Full uint32 timestamp/tick and v6 retransmission count; unrelated state unwritten; pure input frames; repeated fresh tick. V6 first transmission with timestamp unwritten returns zero. Actual clock and swapInt16 bodies; exact volatile-time relation checked only natively.'}

EVA_CONTEXTS[('mqtt_sn/mqtt_sn_client_misc.c', 'mqttSnClientIsShortTopicName')] = {'path': 'proof/frama-c/codebase/contexts/mqtt_sn_short_topic_mqttSnClientIsShortTopicName.c', 'units': [], 'lib_entry': False, 'coverage': 'Empty and one-octet strings, symbolic full 256x256 first-two-octet domain including early NUL, three-octet string, explicit #/+ first-byte rejection, readonly high-byte pair acceptance, exact result/frame and unread trailing-storage assertions. Existing strlen/strchr models; no UTF-8 restriction.'}

EVA_CONTEXTS[('mqtt_sn/mqtt_sn_client_misc.c', 'mqttSnClientDeleteTopic')] = {'path': 'proof/frama-c/codebase/contexts/mqtt_sn_delete_topic_mqttSnClientDeleteTopic.c', 'units': [], 'lib_entry': False, 'coverage': 'Default ten-entry, 32-byte-name profile. First empty-string match with remainder unwritten; all-miss; duplicate matches delete first only; external input frame; self-aliasing and repeat empty-alias input; symbolic selected index 0..9; trailing name bytes/topic IDs/state unwritten. Existing strcmp model.'}

EVA_CONTEXTS[('mqtt_sn/mqtt_sn_client_misc.c','mqttSnClientDeleteTopic')]['coverage'] += ' Independent scenario setup retains the original input heaps; symbolic selected index 0..9 is dispatched to constant-index call sites. Two checked initial-prefix hints.'

EVA_CONTEXTS[('mqtt/mqtt_client_misc.c', 'mqttSerializeData')] = {'path': 'proof/frama-c/codebase/contexts/mqtt_serialize_data_mqttSerializeData.c', 'units': [], 'lib_entry': False, 'coverage': 'Read-only error metadata; full nonzero size_t positions and lengths independently on early error with NULL unused buffers; arbitrary octets copied to unwritten output, disjoint slices within one buffer, one-past zero-copy pointers, selected offsets and full declared capacity. Target contract permits metadata aliases; native controls exercise them. Existing memcpy model.'}

EVA_CONTEXTS[('mqtt_sn/mqtt_sn_client_misc.c', 'mqttSnClientFindTopicName')] = {'path': 'proof/frama-c/codebase/contexts/mqtt_sn_name_lookup_mqttSnClientFindTopicName.c', 'units': [], 'lib_entry': False, 'coverage': 'NULL-query NULL/one-past contexts; full uint16 selected IDs including zero; empty-string and no-match cases; duplicate and self/suffix-alias names; reached-prefix initialization with unread unused IDs/context fields; predefined UINT32_MAX count with match at first entry and empty count with unread table pointer/one-past query. Existing strcmp model.'}

EVA_CONTEXTS[('mqtt_sn/mqtt_sn_client_misc.c', 'mqttSnClientFindPredefTopicName')] = {'path': 'proof/frama-c/codebase/contexts/mqtt_sn_name_lookup_mqttSnClientFindPredefTopicName.c', 'units': [], 'lib_entry': False, 'coverage': 'NULL-query NULL/one-past contexts; full uint16 selected IDs including zero; empty-string and no-match cases; duplicate and self/suffix-alias names; reached-prefix initialization with unread unused IDs/context fields; predefined UINT32_MAX count with match at first entry and empty count with unread table pointer/one-past query. Existing strcmp model.'}

EVA_CONTEXTS[('ipv6/ndp_misc.c', 'ndpCheckOptions')] = {'path': 'proof/frama-c/codebase/contexts/ndp_check_options_ndpCheckOptions.c', 'units': [], 'lib_entry': False, 'coverage': 'NULL/one-past inputs on length 0/1; zero/nonzero option-length octets, accepted truncated first option, three-option and trailing-zero chains, arbitrary length octets. Type/payload bytes deliberately unwritten. Existing conservative SIZE_MAX-2048 termination bound retained; Typed diagnostic replaces prior Bytes selection.'}

EVA_CONTEXTS[('ipv6/ndp_misc.c', 'ndpGetOption')] = {'path': 'proof/frama-c/codebase/contexts/ndp_get_option_ndpGetOption.c', 'units': [], 'lib_entry': False, 'coverage': 'NULL/one-past short inputs; arbitrary initialized byte buffer and full uint8 selector; zero/oversized option lengths, first duplicate and wildcard, second entry, no match, truncated matching and zero tail, exact input frame and initialized returned eight-byte extent. Retained SIZE_MAX-2048 bound; Typed comparison to historical Bytes result.'}

EVA_CONTEXTS[('lldp/lldp_misc.c', 'lldpCompareMsapId')] = {'path': 'proof/frama-c/codebase/contexts/lldp_msap_compare_lldpCompareMsapId.c', 'units': [], 'lib_entry': False, 'coverage': 'Full nonzero size_t length mismatches in both directions with unused pointer/port fields unwritten; one-past zero-length comparisons with all payload bytes unwritten; arbitrary octets, equal/self, port/chassis mismatch and complete metadata/data frame checks. Distinct-byte early exit with port fields unwritten. Non-NULL object pointers required on reached libc memcmp calls, including zero length.'}

EVA_CONTEXTS[('web_socket/web_socket_auth.c', 'webSocketConvertArrayToHexString')] = {'path': 'proof/frama-c/codebase/contexts/websocket_hex_encode_webSocketConvertArrayToHexString.c', 'units': [], 'lib_entry': True, 'coverage': 'Empty NULL and one-past input, full-domain 32 arbitrary octets, boundary nibbles, exact hexadecimal output and terminator, source and surrounding markers preserved. Separate buffers. Function body token-identical to HTTP encoder after renaming; independent replay required.'}

EVA_CONTEXTS[('core/bsd_socket_misc.c', 'socketCmsgFirstHdr')] = {'path': 'proof/frama-c/codebase/contexts/bsd_first_header_socketCmsgFirstHdr.c', 'units': [], 'lib_entry': True, 'coverage': 'NULL message, all short lengths with unwritten control field, full size_t long lengths with NULL and live unwritten header, actual readonly message/header. Exact returned pointer and no writes. Retains previous typed-header storage precondition for reached casts; no header-content initialization.'}

EVA_CONTEXTS[('dhcpv6/dhcpv6_relay.c', 'dhcpv6RelayGetDefaultSettings')] = {'path': 'proof/frama-c/codebase/contexts/dhcpv6_relay_defaults_dhcpv6RelayGetDefaultSettings.c', 'units': ['../Common/os_port_none.c', 'dhcpv6/dhcpv6_common.c'], 'lib_entry': False, 'coverage': 'Initially unwritten settings; exact task/scalar/array/address defaults and initialization; repeated defaults after live/one-past interfaces and changed full-width scalars; arbitrary neighboring markers and unwritten pointee. Actual no-RTOS task and DHCPv6 multicast constants included.'}

EVA_CONTEXTS[('core/net_mem.c', 'netBufferAt')] = {'path': 'proof/frama-c/codebase/contexts/buffer_at_netBufferAt.c', 'units': [], 'lib_entry': False, 'coverage': 'Actual flexible-array allocation using existing malloc/free models; counts 0,1,3; unwritten payload, empty chunks, exact first/later slices, crossing and one-past-end NULL results, SIZE_MAX offsets/lengths under existing nonwrap requirement, payload aliasing descriptor metadata and no-write markers. Existing metadata requirements retained.'}

EVA_CONTEXTS[('nts/nts_client_misc.c', 'ntsClientParseNtpv4PortRecord')] = {'path': 'proof/frama-c/codebase/contexts/nts_port_record_ntsClientParseNtpv4PortRecord.c', 'units': [], 'lib_entry': True, 'coverage': 'Full size_t wrong lengths with NULL/unwritten/one-past arguments, arbitrary two-octet unaligned input, exact unsigned big-endian value including port zero, readonly input, maximum value, input/output alias and neighboring scalar frame. No separation requirement; no crypto operations selected.'}

EVA_CONTEXTS[('nts/nts_client_misc.c', 'ntsClientParseNtpv4PortRecord')]["coverage"] += " Wrong lengths are split into separate 0..1 and 3..SIZE_MAX call sites, retaining the entire domain without interval merging across length 2."

EVA_CONTEXTS[('nts/nts_client_misc.c', 'ntsClientParseNtsNextProtoNegoRecord')] = {'path': 'proof/frama-c/codebase/contexts/nts_negotiation_records_ntsClientParseNtsNextProtoNegoRecord.c', 'units': [], 'lib_entry': True, 'coverage': 'Full signed nonzero duplicate flags with unused NULL/one-past body, all wrong lengths split into 0..1 and 3..SIZE_MAX, arbitrary two-octet identifiers, exact/repeated/mismatch records, flag consumption on invalid first record, source preservation and source aliasing the flag before its store. Post-state payload semantics; no separation requirement. Only parsing/control flow, no cryptographic operations.'}

EVA_CONTEXTS[('nts/nts_client_misc.c', 'ntsClientParseAeadAlgoNegoRecord')] = {'path': 'proof/frama-c/codebase/contexts/nts_negotiation_records_ntsClientParseAeadAlgoNegoRecord.c', 'units': [], 'lib_entry': True, 'coverage': 'Full signed nonzero duplicate flags with unused NULL/one-past body, all wrong lengths split into 0..1 and 3..SIZE_MAX, arbitrary two-octet identifiers, exact/repeated/mismatch records, flag consumption on invalid first record, source preservation and source aliasing the flag before its store. Post-state payload semantics; no separation requirement. Only parsing/control flow, no cryptographic operations.'}

EVA_CONTEXTS[('dhcp/dhcp_common.c', 'dhcpGetOption')] = {'path': 'proof/frama-c/codebase/contexts/dhcp_get_option_dhcpGetOption.c', 'units': [], 'lib_entry': False, 'coverage': 'NULL/one-past short and header-only inputs, unwritten fixed header with initialized options, arbitrary selector and one-byte option, padding/end not returned, zero-length options, duplicate earliest match, later match, absent/truncated options and frame/initialized header. Packed flexible-array casts retained as model diagnostics. Long-input addition bound excludes the top fifteen size_t lengths.'}

EVA_CONTEXTS[('mqtt_sn/mqtt_sn_client.c', 'mqttSnClientSetGateway')] = {'path': 'proof/frama-c/codebase/contexts/peer_addresses_mqttSnClientSetGateway.c', 'units': [], 'lib_entry': False, 'coverage': 'Dual-stack aggregate address copy: null/one-past/unwritten unused arguments, full size_t address length and uint16 port, arbitrary 16 union bytes, initially unwritten destination, exact copy and initialized output, exact self-copy, 0/65535 port and SIZE_MAX length. TFTP additionally retains full uint32 nonzero state with unread one-past source. No address-length validation invented; partial aggregate overlap excluded according to C copy semantics.'}

EVA_CONTEXTS[('tftp/tftp_client.c', 'tftpClientConnect')] = {'path': 'proof/frama-c/codebase/contexts/peer_addresses_tftpClientConnect.c', 'units': [], 'lib_entry': False, 'coverage': 'Dual-stack aggregate address copy: null/one-past/unwritten unused arguments, full size_t address length and uint16 port, arbitrary 16 union bytes, initially unwritten destination, exact copy and initialized output, exact self-copy, 0/65535 port and SIZE_MAX length. TFTP additionally retains full uint32 nonzero state with unread one-past source. No address-length validation invented; partial aggregate overlap excluded according to C copy semantics.'}

EVA_CONTEXTS[('coap/coap_message.c', 'coapSetCode')] = {'path': 'proof/frama-c/codebase/contexts/coap_header_setters_coapSetCode.c', 'units': [], 'lib_entry': False, 'coverage': 'Short 0..3 lengths with unwritten header, full 4..SIZE_MAX length domain and full unsigned enum domain, arbitrary first byte, exact truncation and preserved neighboring header bytes, zero/MAX enum values and SIZE_MAX metadata. Type setter requires initialized first byte because it preserves version/token bits; code setter does not require old destination initialization. Packed/bit-field model warnings retained.'}

EVA_CONTEXTS[('coap/coap_message.c', 'coapSetType')] = {'path': 'proof/frama-c/codebase/contexts/coap_header_setters_coapSetType.c', 'units': [], 'lib_entry': False, 'coverage': 'Short 0..3 lengths with unwritten header, full 4..SIZE_MAX length domain and full unsigned enum domain, arbitrary first byte, exact truncation and preserved neighboring header bytes, zero/MAX enum values and SIZE_MAX metadata. Type setter requires initialized first byte because it preserves version/token bits; code setter does not require old destination initialization. Packed/bit-field model warnings retained.'}

EVA_CONTEXTS[('core/tcp_misc.c', 'tcpGetOption')] = {'path': 'proof/frama-c/codebase/contexts/tcp_get_option_tcpGetOption.c', 'units': [], 'lib_entry': False, 'coverage': 'Retained readable/initialized fixed TCP header; all dataOffset 0..5 short/empty inputs, maximal option extent, END/NOP markers, zero/one/oversized option lengths, first duplicate and later match, absent/truncated options, full kind domain, byte frames and initialized result. Packed/flexible-array address identities are checked assertions, not assumptions.'}

EVA_CONTEXTS[('lldp/lldp_mgmt.c', 'lldpMgmtLock')] = {'path': 'proof/frama-c/codebase/contexts/lldp_locks_lldpMgmtLock.c', 'units': [], 'lib_entry': False, 'coverage': 'Actual pinned no-RTOS mutex stub, no concurrency claim: readable unwritten context, full uint32 mutex/interval contents, preserved initialization and values, unrelated unwritten fields, and actual read-only context. Other RTOS backends remain open.'}

EVA_CONTEXTS[('lldp/lldp_mgmt.c', 'lldpMgmtUnlock')] = {'path': 'proof/frama-c/codebase/contexts/lldp_locks_lldpMgmtUnlock.c', 'units': [], 'lib_entry': False, 'coverage': 'Actual pinned no-RTOS mutex stub, no concurrency claim: readable unwritten context, full uint32 mutex/interval contents, preserved initialization and values, unrelated unwritten fields, and actual read-only context. Other RTOS backends remain open.'}

EVA_CONTEXTS[('web_socket/web_socket.c', 'webSocketIsRxReady')] = {'path': 'proof/frama-c/codebase/contexts/websocket_rx_ready_webSocketIsRxReady.c', 'units': [], 'lib_entry': False, 'coverage': 'TLS enabled / DTLS disabled. NULL TLS pointer, zero and full size_t buffered-byte counts, unrelated TLS/WebSocket fields uninitialized, exact boolean result and input preservation, actual read-only contexts, actual helper NULL input. No payload reads or transport operation.'}

EVA_CONTEXTS[('ppp/pap.c', 'papAbortAuth')] = {'path': 'proof/frama-c/codebase/contexts/ppp_auth_abort_papAbortAuth.c', 'units': [], 'lib_entry': False, 'coverage': 'Initially unwritten state fields; arbitrary full uint32 local/peer states; exact initial reset, initialized outputs and NO_ERROR; counters/timestamps/timeout preserved, unrelated fields remain unwritten. Below-INFO tracing only; logging-enabled branch remains open.'}

EVA_CONTEXTS[('ppp/chap.c', 'chapAbortAuth')] = {'path': 'proof/frama-c/codebase/contexts/ppp_auth_abort_chapAbortAuth.c', 'units': [], 'lib_entry': False, 'coverage': 'Initially unwritten state fields; arbitrary full uint32 local/peer states; exact initial reset, initialized outputs and NO_ERROR; counters/timestamps/timeout preserved, unrelated fields remain unwritten. Below-INFO tracing only; logging-enabled branch remains open.'}

EVA_CONTEXTS[('core/socket_misc.c', 'socketDeleteMulticastGroupEntry')] = {'path': 'proof/frama-c/codebase/contexts/socket_group_delete_socketDeleteMulticastGroupEntry.c', 'units': [], 'lib_entry': False, 'coverage': 'Initially unwritten multicast group, full size_t old length and uint32 address words; exact aggregate copy, zero length, initialization, external guards preserved. Actual IP_ADDR_UNSPECIFIED from core/ip.c. Default source-filter capacity; native positive-capacity control separate.'}

EVA_CONTEXTS[('http/http_server_misc.c', 'httpCompExtension')] = {'path': 'proof/frama-c/codebase/contexts/http_extension_httpCompExtension.c', 'units': [], 'lib_entry': False, 'coverage': 'Empty and symbolic byte strings, shorter filename, full256x256 first-two-byte domain including early NUL, self and suffix overlap, unread allocation suffixes, read-only case variants. Contract proves safety, no writes, boolean domain and truncated-short rejection only; installed strncasecmp model has no case-comparison postcondition.'}

EVA_CONTEXTS[('http/http_server_misc.c', 'httpDecodePercentEncodedString')] = {'path': 'proof/frama-c/codebase/contexts/http_percent_decode_httpDecodePercentEncodedString.c', 'units': [], 'lib_entry': False, 'coverage': 'NULL guards with unused one-past/unwritten arguments and SIZE_MAX capacity; zero capacity reads only one input byte and allows one-past output; empty, symbolic octet, plus substitution, in-place and backward overlap, percent-triplet termination/initialization. Existing strtoul model and its errno effects retained; no exact numeric-conversion postcondition assumed.'}

EVA_CONTEXTS[('ppp/lcp.c', 'lcpThisLayerStarted')] = {'path': 'proof/frama-c/codebase/contexts/ppp_trace_callbacks_lcpThisLayerStarted.c', 'units': [], 'lib_entry': False, 'coverage': 'Empty callback below INFO; NULL, unwritten object, one-past pointer, arbitrary full uint32 metadata and read-only object. No memory effects or pointer dereference. INFO logging explicitly remains open.'}

EVA_CONTEXTS[('ppp/ipcp.c', 'ipcpThisLayerStarted')] = {'path': 'proof/frama-c/codebase/contexts/ppp_trace_callbacks_ipcpThisLayerStarted.c', 'units': [], 'lib_entry': False, 'coverage': 'Empty callback below INFO; NULL, unwritten object, one-past pointer, arbitrary full uint32 metadata and read-only object. No memory effects or pointer dereference. INFO logging explicitly remains open.'}

EVA_CONTEXTS[('ppp/ipcp.c', 'ipcpThisLayerFinished')] = {'path': 'proof/frama-c/codebase/contexts/ppp_trace_callbacks_ipcpThisLayerFinished.c', 'units': [], 'lib_entry': False, 'coverage': 'Empty callback below INFO; NULL, unwritten object, one-past pointer, arbitrary full uint32 metadata and read-only object. No memory effects or pointer dereference. INFO logging explicitly remains open.'}

EVA_CONTEXTS[('ppp/ipv6cp.c', 'ipv6cpThisLayerStarted')] = {'path': 'proof/frama-c/codebase/contexts/ppp_trace_callbacks_ipv6cpThisLayerStarted.c', 'units': [], 'lib_entry': False, 'coverage': 'Empty callback below INFO; NULL, unwritten object, one-past pointer, arbitrary full uint32 metadata and read-only object. No memory effects or pointer dereference. INFO logging explicitly remains open.'}

EVA_CONTEXTS[('ppp/ipv6cp.c', 'ipv6cpThisLayerFinished')] = {'path': 'proof/frama-c/codebase/contexts/ppp_trace_callbacks_ipv6cpThisLayerFinished.c', 'units': [], 'lib_entry': False, 'coverage': 'Empty callback below INFO; NULL, unwritten object, one-past pointer, arbitrary full uint32 metadata and read-only object. No memory effects or pointer dereference. INFO logging explicitly remains open.'}

EVA_CONTEXTS[('ftp/ftp_server_commands.c', 'ftpServerProcessNoop')] = {'path': 'proof/frama-c/codebase/contexts/ftp_fixed_replies_ftpServerProcessNoop.c', 'units': [], 'lib_entry': False, 'coverage': 'Initially unwritten response and metadata; exact constant reply and terminator, initialized prefix, unchanged suffix and full size_t metadata. Unused param NULL, self alias, unwritten byte, one-past and read-only. Existing strcpy model only; output initialization independently investigated.'}

EVA_CONTEXTS[('ftp/ftp_server_commands.c', 'ftpServerProcessSyst')] = {'path': 'proof/frama-c/codebase/contexts/ftp_fixed_replies_ftpServerProcessSyst.c', 'units': [], 'lib_entry': False, 'coverage': 'Initially unwritten response and metadata; exact constant reply and terminator, initialized prefix, unchanged suffix and full size_t metadata. Unused param NULL, self alias, unwritten byte, one-past and read-only. Existing strcpy model only; output initialization independently investigated.'}

EVA_CONTEXTS[('mqtt_sn/mqtt_sn_message.c', 'mqttSnParsePubRec')] = {'path': 'proof/frama-c/codebase/contexts/mqtt_sn_pubrec_mqttSnParsePubRec.c', 'units': [], 'lib_entry': False, 'coverage': 'Short zero/one-byte paths with NULL/one-past output and unread data; arbitrary two octets, odd payload position, full size_t lengths including wrapped subtraction and oversized logical length. Exact big-endian scalar and initialization, original metadata/data frame. Actual swapInt16 body included.'}

EVA_CONTEXTS[('mqtt_sn/mqtt_sn_message.c', 'mqttSnParsePubRel')] = {'path': 'proof/frama-c/codebase/contexts/mqtt_sn_id_replies_mqttSnParsePubRel.c', 'units': [], 'lib_entry': False, 'coverage': 'Short zero/one-byte paths with NULL/one-past output and unread data; arbitrary two octets, odd payload position, full size_t lengths including wrapped subtraction and oversized logical length. Partitioned length call sites retain all lengths. Exact big-endian scalar and initialization, original metadata/data frame. Actual swapInt16 body included.'}

EVA_CONTEXTS[('mqtt_sn/mqtt_sn_message.c', 'mqttSnParsePubComp')] = {'path': 'proof/frama-c/codebase/contexts/mqtt_sn_id_replies_mqttSnParsePubComp.c', 'units': [], 'lib_entry': False, 'coverage': 'Short zero/one-byte paths with NULL/one-past output and unread data; arbitrary two octets, odd payload position, full size_t lengths including wrapped subtraction and oversized logical length. Partitioned length call sites retain all lengths. Exact big-endian scalar and initialization, original metadata/data frame. Actual swapInt16 body included.'}

EVA_CONTEXTS[('mqtt_sn/mqtt_sn_message.c', 'mqttSnParseUnsubAck')] = {'path': 'proof/frama-c/codebase/contexts/mqtt_sn_id_replies_mqttSnParseUnsubAck.c', 'units': [], 'lib_entry': False, 'coverage': 'Short zero/one-byte paths with NULL/one-past output and unread data; arbitrary two octets, odd payload position, full size_t lengths including wrapped subtraction and oversized logical length. Partitioned length call sites retain all lengths. Exact big-endian scalar and initialization, original metadata/data frame. Actual swapInt16 body included.'}

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketGetIpPktInfoOption')] = {'path': 'proof/frama-c/codebase/contexts/bsd_ipv4_flag_getters_socketGetIpPktInfoOption.c', 'units': [], 'lib_entry': False, 'coverage': 'Initially unwritten optval/errno, short request; full int32 lengths including negatives, full uint32 flags/old errno, arbitrary old result, exact flag boolean/status/length/errno and unchanged unrelated fields. Separate short/success call sites preserve full domain. Actual errno helper and compile-time empty-hook guard.'}

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketGetIpRecvTosOption')] = {'path': 'proof/frama-c/codebase/contexts/bsd_ipv4_flag_getters_socketGetIpRecvTosOption.c', 'units': [], 'lib_entry': False, 'coverage': 'Initially unwritten optval/errno, short request; full int32 lengths including negatives, full uint32 flags/old errno, arbitrary old result, exact flag boolean/status/length/errno and unchanged unrelated fields. Separate short/success call sites preserve full domain. Actual errno helper and compile-time empty-hook guard.'}

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketGetIpRecvTtlOption')] = {'path': 'proof/frama-c/codebase/contexts/bsd_ipv4_flag_getters_socketGetIpRecvTtlOption.c', 'units': [], 'lib_entry': False, 'coverage': 'Initially unwritten optval/errno, short request; full int32 lengths including negatives, full uint32 flags/old errno, arbitrary old result, exact flag boolean/status/length/errno and unchanged unrelated fields. Separate short/success call sites preserve full domain. Actual errno helper and compile-time empty-hook guard.'}

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketGetIpv6MulticastLoopOption')] = {'path': 'proof/frama-c/codebase/contexts/bsd_ipv6_flag_getters_socketGetIpv6MulticastLoopOption.c', 'units': [], 'lib_entry': False, 'coverage': 'Initially unwritten optval/errno, short request; full int32 lengths including negatives, full uint32 flags, arbitrary signed old errno/output, exact boolean/status/length/errno and unchanged unrelated fields. Separate short/success call sites retain full domain. Actual errno helper and compile-time empty-hook guard.'}

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketGetIpv6OnlyOption')] = {'path': 'proof/frama-c/codebase/contexts/bsd_ipv6_flag_getters_socketGetIpv6OnlyOption.c', 'units': [], 'lib_entry': False, 'coverage': 'Initially unwritten optval/errno, short request; full int32 lengths including negatives, full uint32 flags, arbitrary signed old errno/output, exact boolean/status/length/errno and unchanged unrelated fields. Separate short/success call sites retain full domain. Actual errno helper and compile-time empty-hook guard.'}

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketGetIpv6DontFragOption')] = {'path': 'proof/frama-c/codebase/contexts/bsd_ipv6_flag_getters_socketGetIpv6DontFragOption.c', 'units': [], 'lib_entry': False, 'coverage': 'Initially unwritten optval/errno, short request; full int32 lengths including negatives, full uint32 flags, arbitrary signed old errno/output, exact boolean/status/length/errno and unchanged unrelated fields. Separate short/success call sites retain full domain. Actual errno helper and compile-time empty-hook guard.'}

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketGetIpv6PktInfoOption')] = {'path': 'proof/frama-c/codebase/contexts/bsd_ipv6_flag_getters_socketGetIpv6PktInfoOption.c', 'units': [], 'lib_entry': False, 'coverage': 'Initially unwritten optval/errno, short request; full int32 lengths including negatives, full uint32 flags, arbitrary signed old errno/output, exact boolean/status/length/errno and unchanged unrelated fields. Separate short/success call sites retain full domain. Actual errno helper and compile-time empty-hook guard.'}

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketGetIpv6RecvTrafficClassOption')] = {'path': 'proof/frama-c/codebase/contexts/bsd_ipv6_flag_getters_socketGetIpv6RecvTrafficClassOption.c', 'units': [], 'lib_entry': False, 'coverage': 'Initially unwritten optval/errno, short request; full int32 lengths including negatives, full uint32 flags, arbitrary signed old errno/output, exact boolean/status/length/errno and unchanged unrelated fields. Separate short/success call sites retain full domain. Actual errno helper and compile-time empty-hook guard.'}

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketGetIpv6RecvHopLimitOption')] = {'path': 'proof/frama-c/codebase/contexts/bsd_ipv6_flag_getters_socketGetIpv6RecvHopLimitOption.c', 'units': [], 'lib_entry': False, 'coverage': 'Initially unwritten optval/errno, short request; full int32 lengths including negatives, full uint32 flags, arbitrary signed old errno/output, exact boolean/status/length/errno and unchanged unrelated fields. Separate short/success call sites retain full domain. Actual errno helper and compile-time empty-hook guard.'}

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketGetSoReuseAddrOption')] = {'path': 'proof/frama-c/codebase/contexts/bsd_more_flag_getters_socketGetSoReuseAddrOption.c', 'units': [], 'lib_entry': False, 'coverage': 'Initially unwritten optval/errno, short request; full int32 lengths including negatives, full uint32 flags, arbitrary signed old errno/output, exact boolean/status/length/errno and unchanged unrelated fields. Separate short/success call sites retain full domain. Actual errno helper and compile-time empty-hook guard.'}

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketGetSoBroadcastOption')] = {'path': 'proof/frama-c/codebase/contexts/bsd_more_flag_getters_socketGetSoBroadcastOption.c', 'units': [], 'lib_entry': False, 'coverage': 'Initially unwritten optval/errno, short request; full int32 lengths including negatives, full uint32 flags, arbitrary signed old errno/output, exact boolean/status/length/errno and unchanged unrelated fields. Separate short/success call sites retain full domain. Actual errno helper and compile-time empty-hook guard.'}

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketGetSoNoCheckOption')] = {'path': 'proof/frama-c/codebase/contexts/bsd_more_flag_getters_socketGetSoNoCheckOption.c', 'units': [], 'lib_entry': False, 'coverage': 'Initially unwritten optval/errno, short request; full int32 lengths including negatives, full uint32 flags, arbitrary signed old errno/output, exact boolean/status/length/errno and unchanged unrelated fields. Separate short/success call sites retain full domain. Actual errno helper and compile-time empty-hook guard.'}

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketGetIpMulticastLoopOption')] = {'path': 'proof/frama-c/codebase/contexts/bsd_more_flag_getters_socketGetIpMulticastLoopOption.c', 'units': [], 'lib_entry': False, 'coverage': 'Initially unwritten optval/errno, short request; full int32 lengths including negatives, full uint32 flags, arbitrary signed old errno/output, exact boolean/status/length/errno and unchanged unrelated fields. Separate short/success call sites retain full domain. Actual errno helper and compile-time empty-hook guard.'}

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketGetIpDontFragOption')] = {'path': 'proof/frama-c/codebase/contexts/bsd_more_flag_getters_socketGetIpDontFragOption.c', 'units': [], 'lib_entry': False, 'coverage': 'Initially unwritten optval/errno, short request; full int32 lengths including negatives, full uint32 flags, arbitrary signed old errno/output, exact boolean/status/length/errno and unchanged unrelated fields. Separate short/success call sites retain full domain. Actual errno helper and compile-time empty-hook guard.'}

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketGetTcpNoDelayOption')] = {'path': 'proof/frama-c/codebase/contexts/bsd_more_flag_getters_socketGetTcpNoDelayOption.c', 'units': [], 'lib_entry': False, 'coverage': 'Initially unwritten optval/errno, short request; full int32 lengths including negatives, full uint32 flags, arbitrary signed old errno/output, exact boolean/status/length/errno and unchanged unrelated fields. Separate short/success call sites retain full domain. Actual errno helper and compile-time empty-hook guard.'}

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketGetIpTosOption')] = {'path': 'proof/frama-c/codebase/contexts/bsd_byte_getters_socketGetIpTosOption.c', 'units': [], 'lib_entry': False, 'coverage': 'Initially unwritten optval/errno, short request; full int32 lengths including negatives, all uint8 field values, arbitrary signed old errno/output, exact field/status/length/errno and unchanged unrelated fields. Separate short/success call sites retain full domain. Checked arbitrary-input initialization, actual errno helper and compile-time empty-hook guard.'}

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketGetIpTtlOption')] = {'path': 'proof/frama-c/codebase/contexts/bsd_byte_getters_socketGetIpTtlOption.c', 'units': [], 'lib_entry': False, 'coverage': 'Initially unwritten optval/errno, short request; full int32 lengths including negatives, all uint8 field values, arbitrary signed old errno/output, exact field/status/length/errno and unchanged unrelated fields. Separate short/success call sites retain full domain. Checked arbitrary-input initialization, actual errno helper and compile-time empty-hook guard.'}

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketGetIpMulticastTtlOption')] = {'path': 'proof/frama-c/codebase/contexts/bsd_byte_getters_socketGetIpMulticastTtlOption.c', 'units': [], 'lib_entry': False, 'coverage': 'Initially unwritten optval/errno, short request; full int32 lengths including negatives, all uint8 field values, arbitrary signed old errno/output, exact field/status/length/errno and unchanged unrelated fields. Separate short/success call sites retain full domain. Checked arbitrary-input initialization, actual errno helper and compile-time empty-hook guard.'}

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketGetIpv6TrafficClassOption')] = {'path': 'proof/frama-c/codebase/contexts/bsd_byte_getters_socketGetIpv6TrafficClassOption.c', 'units': [], 'lib_entry': False, 'coverage': 'Initially unwritten optval/errno, short request; full int32 lengths including negatives, all uint8 field values, arbitrary signed old errno/output, exact field/status/length/errno and unchanged unrelated fields. Separate short/success call sites retain full domain. Checked arbitrary-input initialization, actual errno helper and compile-time empty-hook guard.'}

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketGetIpv6UnicastHopsOption')] = {'path': 'proof/frama-c/codebase/contexts/bsd_byte_getters_socketGetIpv6UnicastHopsOption.c', 'units': [], 'lib_entry': False, 'coverage': 'Initially unwritten optval/errno, short request; full int32 lengths including negatives, all uint8 field values, arbitrary signed old errno/output, exact field/status/length/errno and unchanged unrelated fields. Separate short/success call sites retain full domain. Checked arbitrary-input initialization, actual errno helper and compile-time empty-hook guard.'}

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketGetIpv6MulticastHopsOption')] = {'path': 'proof/frama-c/codebase/contexts/bsd_byte_getters_socketGetIpv6MulticastHopsOption.c', 'units': [], 'lib_entry': False, 'coverage': 'Initially unwritten optval/errno, short request; full int32 lengths including negatives, all uint8 field values, arbitrary signed old errno/output, exact field/status/length/errno and unchanged unrelated fields. Separate short/success call sites retain full domain. Checked arbitrary-input initialization, actual errno helper and compile-time empty-hook guard.'}

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketGetSoKeepAliveOption')] = {'path': 'proof/frama-c/codebase/contexts/bsd_numeric_getters_socketGetSoKeepAliveOption.c', 'units': [], 'lib_entry': False, 'coverage': 'Initially unwritten optval/errno, short request; full int32 lengths, complete field domain (s32), signed old errno/output, exact C integer conversion or milliseconds/1000 result, frames and unrelated unwritten fields. Separate short/success call sites, checked input initialization, actual errno helper with empty-hook guard.'}

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketGetTcpKeepIdleOption')] = {'path': 'proof/frama-c/codebase/contexts/bsd_numeric_getters_socketGetTcpKeepIdleOption.c', 'units': [], 'lib_entry': False, 'coverage': 'Initially unwritten optval/errno, short request; full int32 lengths, complete field domain (u32_ms), signed old errno/output, exact C integer conversion or milliseconds/1000 result, frames and unrelated unwritten fields. Separate short/success call sites, checked input initialization, actual errno helper with empty-hook guard.'}

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketGetTcpKeepIntvlOption')] = {'path': 'proof/frama-c/codebase/contexts/bsd_numeric_getters_socketGetTcpKeepIntvlOption.c', 'units': [], 'lib_entry': False, 'coverage': 'Initially unwritten optval/errno, short request; full int32 lengths, complete field domain (u32_ms), signed old errno/output, exact C integer conversion or milliseconds/1000 result, frames and unrelated unwritten fields. Separate short/success call sites, checked input initialization, actual errno helper with empty-hook guard.'}

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketGetTcpKeepCntOption')] = {'path': 'proof/frama-c/codebase/contexts/bsd_numeric_getters_socketGetTcpKeepCntOption.c', 'units': [], 'lib_entry': False, 'coverage': 'Initially unwritten optval/errno, short request; full int32 lengths, complete field domain (u32), signed old errno/output, exact C integer conversion or milliseconds/1000 result, frames and unrelated unwritten fields. Separate short/success call sites, checked input initialization, actual errno helper with empty-hook guard.'}

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketGetSoSndBufOption')] = {'path': 'proof/frama-c/codebase/contexts/bsd_numeric_getters_socketGetSoSndBufOption.c', 'units': [], 'lib_entry': False, 'coverage': 'Initially unwritten optval/errno, short request; full int32 lengths, complete field domain (u64), signed old errno/output, exact C integer conversion or milliseconds/1000 result, frames and unrelated unwritten fields. Separate short/success call sites, checked input initialization, actual errno helper with empty-hook guard.'}

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketGetSoRcvBufOption')] = {'path': 'proof/frama-c/codebase/contexts/bsd_numeric_getters_socketGetSoRcvBufOption.c', 'units': [], 'lib_entry': False, 'coverage': 'Initially unwritten optval/errno, short request; full int32 lengths, complete field domain (u64), signed old errno/output, exact C integer conversion or milliseconds/1000 result, frames and unrelated unwritten fields. Separate short/success call sites, checked input initialization, actual errno helper with empty-hook guard.'}

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketGetSoKeepAliveOption')]["coverage"] += " Actual keep-alive getter leaves optlen unchanged on both success and error."

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketGetTcpKeepIdleOption')]["coverage"] += " Actual keep-alive getter leaves optlen unchanged on both success and error."

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketGetTcpKeepIntvlOption')]["coverage"] += " Actual keep-alive getter leaves optlen unchanged on both success and error."

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketGetTcpKeepCntOption')]["coverage"] += " Actual keep-alive getter leaves optlen unchanged on both success and error."

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketGetSoTypeOption')] = {'path': 'proof/frama-c/codebase/contexts/bsd_type_error_getters_socketGetSoTypeOption.c', 'units': [], 'lib_entry': False, 'coverage': 'Full int32 option lengths, arbitrary old output and full uint32 socket type or signed errno. Exact type fallback mapping or return-and-clear errno behavior, actual EFAULT helper on short lengths, full-domain split call sites and checked input initialization. Original separation retained.'}

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketGetSoErrorOption')] = {'path': 'proof/frama-c/codebase/contexts/bsd_type_error_getters_socketGetSoErrorOption.c', 'units': [], 'lib_entry': False, 'coverage': 'Full int32 option lengths, arbitrary old output and full uint32 socket type or signed errno. Exact type fallback mapping or return-and-clear errno behavior, actual EFAULT helper on short lengths, full-domain split call sites and checked input initialization. Original separation retained.'}

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketGetSoSndTimeoOption')] = {'path': 'proof/frama-c/codebase/contexts/bsd_timeval_getters_socketGetSoSndTimeoOption.c', 'units': [], 'lib_entry': False, 'coverage': 'Full uint32 timeout including INFINITE_DELAY and full int32 lengths; initially unwritten timeval output and errno on short branch, arbitrary old signed seconds/microseconds/errno, exact seconds and microseconds conversion, frames, initialized output fields and untouched netContext. Split full-domain calls and checked input initialization.'}

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketGetSoRcvTimeoOption')] = {'path': 'proof/frama-c/codebase/contexts/bsd_timeval_getters_socketGetSoRcvTimeoOption.c', 'units': [], 'lib_entry': False, 'coverage': 'Full uint32 timeout including INFINITE_DELAY and full int32 lengths; initially unwritten timeval output and errno on short branch, arbitrary old signed seconds/microseconds/errno, exact seconds and microseconds conversion, frames, initialized output fields and untouched netContext. Split full-domain calls and checked input initialization.'}

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketGetTcpMaxSegOption')] = {'path': 'proof/frama-c/codebase/contexts/bsd_tcp_maxseg_socketGetTcpMaxSegOption.c', 'units': [], 'lib_entry': False, 'coverage': 'Full uint32 TCP state, uint16 mss/smss, signed option lengths/old output/errno. Valid minimally initialized NetContext; actual no-RTOS lock bodies; exact state-dependent selection, optlen preservation, errno, frames and checked initialization.'}

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketSetSoReuseAddrOption')] = {'path': 'proof/frama-c/codebase/contexts/bsd_flag_setters_socketSetSoReuseAddrOption.c', 'units': [], 'lib_entry': False, 'coverage': 'Full uint32 option flags, signed input/length/errno; actual no-RTOS lock bodies; exact single-bit set/clear and untouched flag preservation, errno, input/context frames and checked initialization.'}

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketSetSoNoCheckOption')] = {'path': 'proof/frama-c/codebase/contexts/bsd_flag_setters_socketSetSoNoCheckOption.c', 'units': [], 'lib_entry': False, 'coverage': 'Full uint32 option flags, signed input/length/errno; actual no-RTOS lock bodies; exact single-bit set/clear and untouched flag preservation, errno, input/context frames and checked initialization.'}

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketSetIpMulticastLoopOption')] = {'path': 'proof/frama-c/codebase/contexts/bsd_flag_setters_socketSetIpMulticastLoopOption.c', 'units': [], 'lib_entry': False, 'coverage': 'Full uint32 option flags, signed input/length/errno; actual no-RTOS lock bodies; exact single-bit set/clear and untouched flag preservation, errno, input/context frames and checked initialization.'}

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketSetIpDontFragOption')] = {'path': 'proof/frama-c/codebase/contexts/bsd_flag_setters_socketSetIpDontFragOption.c', 'units': [], 'lib_entry': False, 'coverage': 'Full uint32 option flags, signed input/length/errno; actual no-RTOS lock bodies; exact single-bit set/clear and untouched flag preservation, errno, input/context frames and checked initialization.'}

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketSetIpPktInfoOption')] = {'path': 'proof/frama-c/codebase/contexts/bsd_flag_setters_socketSetIpPktInfoOption.c', 'units': [], 'lib_entry': False, 'coverage': 'Full uint32 option flags, signed input/length/errno; actual no-RTOS lock bodies; exact single-bit set/clear and untouched flag preservation, errno, input/context frames and checked initialization.'}

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketSetIpRecvTosOption')] = {'path': 'proof/frama-c/codebase/contexts/bsd_flag_setters_socketSetIpRecvTosOption.c', 'units': [], 'lib_entry': False, 'coverage': 'Full uint32 option flags, signed input/length/errno; actual no-RTOS lock bodies; exact single-bit set/clear and untouched flag preservation, errno, input/context frames and checked initialization.'}

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketSetIpRecvTtlOption')] = {'path': 'proof/frama-c/codebase/contexts/bsd_flag_setters_socketSetIpRecvTtlOption.c', 'units': [], 'lib_entry': False, 'coverage': 'Full uint32 option flags, signed input/length/errno; actual no-RTOS lock bodies; exact single-bit set/clear and untouched flag preservation, errno, input/context frames and checked initialization.'}

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketSetIpv6MulticastLoopOption')] = {'path': 'proof/frama-c/codebase/contexts/bsd_more_flag_setters_socketSetIpv6MulticastLoopOption.c', 'units': [], 'lib_entry': False, 'coverage': 'Full uint32 option flags, signed input/length/errno; actual no-RTOS lock bodies; exact single-bit set/clear and untouched flag preservation, errno, input/context frames and checked initialization.'}

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketSetIpv6OnlyOption')] = {'path': 'proof/frama-c/codebase/contexts/bsd_more_flag_setters_socketSetIpv6OnlyOption.c', 'units': [], 'lib_entry': False, 'coverage': 'Full uint32 option flags, signed input/length/errno; actual no-RTOS lock bodies; exact single-bit set/clear and untouched flag preservation, errno, input/context frames and checked initialization.'}

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketSetIpv6DontFragOption')] = {'path': 'proof/frama-c/codebase/contexts/bsd_more_flag_setters_socketSetIpv6DontFragOption.c', 'units': [], 'lib_entry': False, 'coverage': 'Full uint32 option flags, signed input/length/errno; actual no-RTOS lock bodies; exact single-bit set/clear and untouched flag preservation, errno, input/context frames and checked initialization.'}

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketSetIpv6PktInfoOption')] = {'path': 'proof/frama-c/codebase/contexts/bsd_more_flag_setters_socketSetIpv6PktInfoOption.c', 'units': [], 'lib_entry': False, 'coverage': 'Full uint32 option flags, signed input/length/errno; actual no-RTOS lock bodies; exact single-bit set/clear and untouched flag preservation, errno, input/context frames and checked initialization.'}

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketSetIpv6RecvTrafficClassOption')] = {'path': 'proof/frama-c/codebase/contexts/bsd_more_flag_setters_socketSetIpv6RecvTrafficClassOption.c', 'units': [], 'lib_entry': False, 'coverage': 'Full uint32 option flags, signed input/length/errno; actual no-RTOS lock bodies; exact single-bit set/clear and untouched flag preservation, errno, input/context frames and checked initialization.'}

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketSetIpv6RecvHopLimitOption')] = {'path': 'proof/frama-c/codebase/contexts/bsd_more_flag_setters_socketSetIpv6RecvHopLimitOption.c', 'units': [], 'lib_entry': False, 'coverage': 'Full uint32 option flags, signed input/length/errno; actual no-RTOS lock bodies; exact single-bit set/clear and untouched flag preservation, errno, input/context frames and checked initialization.'}

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketSetTcpNoDelayOption')] = {'path': 'proof/frama-c/codebase/contexts/bsd_more_flag_setters_socketSetTcpNoDelayOption.c', 'units': [], 'lib_entry': False, 'coverage': 'Full uint32 option flags, signed input/length/errno; actual no-RTOS lock bodies; exact single-bit set/clear and untouched flag preservation, errno, input/context frames and checked initialization.'}

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketSetIpv6DontFragOption')]["coverage"] = 'Full uint32 flags and signed input/length/errno. This setter has no lock calls and no initialized/valid netContext requirement; caller preserves an uninitialized network-context pointer and state. Exact option effects, frames and checked input initialization.'

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketSetIpTosOption')] = {'path': 'proof/frama-c/codebase/contexts/bsd_byte_setters_socketSetIpTosOption.c', 'units': [], 'lib_entry': False, 'coverage': 'Full signed input/length/errno, arbitrary old uint8 field, uninitialized short-branch field; exact byte conversion, errno and input/context frames with checked initialization.'}

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketSetIpTtlOption')] = {'path': 'proof/frama-c/codebase/contexts/bsd_byte_setters_socketSetIpTtlOption.c', 'units': [], 'lib_entry': False, 'coverage': 'Full signed input/length/errno, arbitrary old uint8 field, uninitialized short-branch field; exact byte conversion, errno and input/context frames with checked initialization.'}

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketSetIpMulticastTtlOption')] = {'path': 'proof/frama-c/codebase/contexts/bsd_byte_setters_socketSetIpMulticastTtlOption.c', 'units': [], 'lib_entry': False, 'coverage': 'Full signed input/length/errno, arbitrary old uint8 field, uninitialized short-branch field; exact byte conversion, errno and input/context frames with checked initialization.'}

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketSetIpv6TrafficClassOption')] = {'path': 'proof/frama-c/codebase/contexts/bsd_byte_setters_socketSetIpv6TrafficClassOption.c', 'units': [], 'lib_entry': False, 'coverage': 'Full signed input/length/errno, arbitrary old uint8 field, uninitialized short-branch field; exact byte conversion, errno and input/context frames with checked initialization.'}

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketSetIpv6UnicastHopsOption')] = {'path': 'proof/frama-c/codebase/contexts/bsd_byte_setters_socketSetIpv6UnicastHopsOption.c', 'units': [], 'lib_entry': False, 'coverage': 'Full signed input/length/errno, arbitrary old uint8 field, uninitialized short-branch field; exact byte conversion, errno and input/context frames with checked initialization.'}

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketSetIpv6MulticastHopsOption')] = {'path': 'proof/frama-c/codebase/contexts/bsd_byte_setters_socketSetIpv6MulticastHopsOption.c', 'units': [], 'lib_entry': False, 'coverage': 'Full signed input/length/errno, arbitrary old uint8 field, uninitialized short-branch field; exact byte conversion, errno and input/context frames with checked initialization.'}

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketSetTcpKeepIdleOption')] = {'path': 'proof/frama-c/codebase/contexts/bsd_keepalive_numeric_setters_socketSetTcpKeepIdleOption.c', 'units': [], 'lib_entry': False, 'coverage': 'Full signed input/length/errno and uint32 old field. Initialized input preserved, initially uninitialized field on short branch and invalid interval branch; full-domain range rejection and exact safe seconds-to-ms conversion. Actual errno helper and untouched network-context field.'}

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketSetTcpKeepIntvlOption')] = {'path': 'proof/frama-c/codebase/contexts/bsd_keepalive_numeric_setters_socketSetTcpKeepIntvlOption.c', 'units': [], 'lib_entry': False, 'coverage': 'Full signed input/length/errno and uint32 old field. Initialized input preserved, initially uninitialized field on short branch and invalid interval branch; full-domain range rejection and exact safe seconds-to-ms conversion. Actual errno helper and untouched network-context field.'}

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketSetTcpKeepCntOption')] = {'path': 'proof/frama-c/codebase/contexts/bsd_keepalive_numeric_setters_socketSetTcpKeepCntOption.c', 'units': [], 'lib_entry': False, 'coverage': 'Full signed input/length/errno and uint32 old field. Initialized input preserved, initially uninitialized field on short branch; exact signed-to-uint32 count conversion, without a positivity restriction. Actual errno helper and untouched network-context field.'}

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketSetIpMulticastIfOption')] = {'path': 'proof/frama-c/codebase/contexts/bsd_multicast_interface_stubs_socketSetIpMulticastIfOption.c', 'units': [], 'lib_entry': False, 'coverage': 'Actual length-check stub, no interface-selection implementation. Full signed lengths, live and NULL sockets, NULL and uninitialized address input, unused one-past socket/address success controls. Only short-buffer non-NULL sockets require writability; exact status/errno and untouched address/context frames.'}

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketSetIpv6MulticastIfOption')] = {'path': 'proof/frama-c/codebase/contexts/bsd_multicast_interface_stubs_socketSetIpv6MulticastIfOption.c', 'units': [], 'lib_entry': False, 'coverage': 'Actual length-check stub, no interface-selection implementation. Full signed lengths, live and NULL sockets, NULL and uninitialized address input, unused one-past socket/address success controls. Only short-buffer non-NULL sockets require writability; exact status/errno and untouched address/context frames.'}

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketSetSoSndTimeoOption')] = {'path': 'proof/frama-c/codebase/contexts/bsd_timeval_setters_socketSetSoSndTimeoOption.c', 'units': [], 'lib_entry': False, 'coverage': 'Full signed timeval fields/lengths/errno and uint32 old timeout. Initially unwritten timeout on short/invalid errors; zero timeval sentinel and nonzero submillisecond truncation; split full-domain calls, exact interval validity/conversion, frames and actual socketSetTimeout/errno/no-RTOS lock bodies.'}

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketSetSoRcvTimeoOption')] = {'path': 'proof/frama-c/codebase/contexts/bsd_timeval_setters_socketSetSoRcvTimeoOption.c', 'units': [], 'lib_entry': False, 'coverage': 'Full signed timeval fields/lengths/errno and uint32 old timeout. Initially unwritten timeout on short/invalid errors; zero timeval sentinel and nonzero submillisecond truncation; split full-domain calls, exact interval validity/conversion, frames and actual socketSetTimeout/errno/no-RTOS lock bodies.'}

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketSetSoSndTimeoOption')]["coverage"] += ' Full input domain partitioned on the actual timeval fields at INT32_MAX/1000 and (INT32_MAX%1000+1)*1000 to preserve Eva boundary precision. Direct NULL socketSetTimeout control spans the full uint32 timeout domain.'

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketSetSoRcvTimeoOption')]["coverage"] += ' Full input domain partitioned on the actual timeval fields at INT32_MAX/1000 and (INT32_MAX%1000+1)*1000 to preserve Eva boundary precision. Direct NULL socketSetTimeout control spans the full uint32 timeout domain.'

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketSetSoBroadcastOption')] = {'path': 'proof/frama-c/codebase/contexts/bsd_scalar_helper_setters_socketSetSoBroadcastOption.c', 'units': [], 'lib_entry': False, 'coverage': 'Socket is a subobject of its owning NetContext.socketTable; no socket/context separation is imposed. Full signed input/length/errno and old field domain, exact broadcast bit set/clear, untouched mutex/input frames, actual socket helper/errno/no-RTOS lock bodies, and direct NULL-helper control.'}

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketSetTcpMaxSegOption')] = {'path': 'proof/frama-c/codebase/contexts/bsd_scalar_helper_setters_socketSetTcpMaxSegOption.c', 'units': [], 'lib_entry': False, 'coverage': 'Socket is a subobject of its owning NetContext.socketTable; no socket/context separation is imposed. Full signed input/length/errno and old field domain, exact size_t conversion followed by MSS clamp, untouched mutex/input frames, actual socket helper/errno/no-RTOS lock bodies, and direct NULL-helper control.'}

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketSetSoSndBufOption')] = {'path': 'proof/frama-c/codebase/contexts/bsd_send_buffer_setter_socketSetSoSndBufOption.c', 'units': [], 'lib_entry': False, 'coverage': 'Full signed input/length/errno, full uint32 type/state and size_t old buffer. Containing NetContext.socketTable; rejection preserves uninitialized buffer. Complete branch partition retains all values, splitting type around STREAM and negative input separately from zero to avoid interval holes. Actual helper/getter/lock/errno bodies and NULL size_t helper control.'}

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketSetSoRcvBufOption')] = {'path': 'proof/frama-c/codebase/contexts/bsd_receive_buffer_setter_socketSetSoRcvBufOption.c', 'units': [], 'lib_entry': False, 'coverage': 'Window scaling explicitly enabled. Full signed input/length/errno, uint32 type/state, size_t old buffer and uint8 old shift. Original rxBufferSize initialization retained; rejected calls preserve uninitialized shift. Containing NetContext; full branch partition without interval holes; actual socket/TCP/state/scale/lock/errno closure and NULL helper.'}

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketSetSoKeepAliveOption')] = {'path': 'proof/frama-c/codebase/contexts/bsd_keepalive_toggle_socketSetSoKeepAliveOption.c', 'units': [], 'lib_entry': False, 'coverage': 'NULL/short/disabled/enabled cases; containing NetContext.socketTable; unwritten fields preserved on errors/disable; full signed input/length/flag/errno and uint32 probe/time/clock fields; input can alias keepAliveEnabled. Actual keep-alive/no-RTOS clock bodies expanded, no clock contract assumed. Conditional clock initialization and existing socket/clock separation explicit.'}

EVA_CONTEXTS[('core/bsd_socket_options.c', 'socketSetSoBindToDeviceOption')] = {'path': 'proof/frama-c/codebase/contexts/bsd_bind_device_socketSetSoBindToDeviceOption.c', 'units': [], 'lib_entry': False, 'coverage': 'Actual negative-length unbind, zero-length first-interface binding with non-NULL input/unwritten names, empty table, prefix/duplicate/absent names; three-entry table context with full signed lengths and character input. Independent table-count domain is full uint32. Standard strncmp model remains an external assumption; no body replacement.'}

EVA_CONTEXTS[('core/socket.c', 'socketEnableKeepAlive')] = {'path': 'proof/frama-c/codebase/contexts/socket_keepalive_rx_socketEnableKeepAlive.c', 'units': [], 'lib_entry': False, 'coverage': 'Standalone nullable helper; Socket inside owning NetContext. Full signed enable and uint32 old fields/clock; disabled unwritten counter/timestamp; actual embedded clock body without an assumed clock contract.'}

EVA_CONTEXTS[('core/socket.c', 'socketSetRxBufferSize')] = {'path': 'proof/frama-c/codebase/contexts/socket_keepalive_rx_socketSetRxBufferSize.c', 'units': [], 'lib_entry': False, 'coverage': 'Standalone nullable helper; Socket inside owning NetContext. Full size_t input/old buffer, uint32 type/state, uint8 old shift; error paths preserve uninitialized output fields. Window scaling enabled with default maximum; actual state/scale/lock callees.'}

EVA_CONTEXTS[('core/ip.c','ipCompPrefix')] = {'path': 'proof/frama-c/codebase/contexts/ip_prefix_dispatch_ipCompPrefix.c', 'units': [], 'lib_entry': False, 'coverage': 'Dual-stack dispatch, full size_t lengths, arbitrary IPv4 words/IPv6 bytes, self aliases, invalid/mismatched families, IPv6 zero/oversized with unwritten address bytes and a one-bit comparison with unwritten suffix. Actual comparators; existing external memcmp specification.'}

EVA_CONTEXTS[('ppp/lcp.c', 'lcpProcessEchoRep')] = {'path': 'proof/frama-c/codebase/contexts/lcp_ignored_packets_lcpProcessEchoRep.c', 'units': [], 'lib_entry': False, 'coverage': 'Constant-success handler below INFO; both parameters unused. NULL, minimally unwritten, one-past, read-only and arbitrary uint32 context/uint8 packet fields; exact status and frames. INFO logging remains open.'}

EVA_CONTEXTS[('ppp/lcp.c', 'lcpProcessDiscardReq')] = {'path': 'proof/frama-c/codebase/contexts/lcp_ignored_packets_lcpProcessDiscardReq.c', 'units': [], 'lib_entry': False, 'coverage': 'Constant-success handler below INFO; both parameters unused. NULL, minimally unwritten, one-past, read-only and arbitrary uint32 context/uint8 packet fields; exact status and frames. INFO logging remains open.'}

EVA_CONTEXTS[('core/net.c', 'netGetRand')] = {'path': 'proof/frama-c/codebase/contexts/net_random_wrappers_netGetRand.c', 'units': [], 'lib_entry': False, 'coverage': 'Full int32 running flag, arbitrary 36 state bytes and uint32 entropy; actual no-RTOS locks and generator bodies. Initialization and unchanged context metadata.'}

EVA_CONTEXTS[('core/net.c', 'netGetRandRange')] = {'path': 'proof/frama-c/codebase/contexts/net_random_wrappers_netGetRandRange.c', 'units': [], 'lib_entry': False, 'coverage': 'Full int32 running flag, arbitrary 36 state bytes and uint32 entropy; actual no-RTOS locks and generator bodies. Full uint32 bounds including full-width interval and reversed/equal bounds with initially unwritten random state/entropy.'}

EVA_CONTEXTS[('core/net_misc.c', 'netGenerateRandData')] = {'path': 'proof/frama-c/codebase/contexts/net_random_data_netGenerateRandData.c', 'units': [], 'lib_entry': False, 'coverage': 'Zero length with NULL output and unwritten state/entropy; helper NULL context at zero; arbitrary state bytes/entropy and signed running; lengths0..32, state overlap at variable offset/length, entropy and wrapper running byte aliases. Production contracts retain full size_t and no separation restriction.'}

EVA_CONTEXTS[('core/net.c', 'netGetRandData')] = {'path': 'proof/frama-c/codebase/contexts/net_random_data_netGetRandData.c', 'units': [], 'lib_entry': False, 'coverage': 'Zero length with NULL output and unwritten state/entropy; helper NULL context at zero; arbitrary state bytes/entropy and signed running; lengths0..32, state overlap at variable offset/length, entropy and wrapper running byte aliases. Production contracts retain full size_t and no separation restriction.'}

EVA_CONTEXTS[('igmp/igmp_common.c', 'igmpGetRandomDelay')] = {'path': 'proof/frama-c/codebase/contexts/multicast_random_delay_igmpGetRandomDelay.c', 'units': [], 'lib_entry': False, 'coverage': 'Full uint32 maximum partitioned at the tick threshold; NULL/live unwritten contexts below threshold, arbitrary36 state bytes and full uint32 entropy above; running/mutex/pointers remain unwritten. Actual generator bodies, no state distribution claim.'}

EVA_CONTEXTS[('mld/mld_common.c', 'mldGetRandomDelay')] = {'path': 'proof/frama-c/codebase/contexts/multicast_random_delay_mldGetRandomDelay.c', 'units': [], 'lib_entry': False, 'coverage': 'Full uint32 maximum partitioned at the tick threshold; NULL/live unwritten contexts below threshold, arbitrary36 state bytes and full uint32 entropy above; running/mutex/pointers remain unwritten. Actual generator bodies, no state distribution claim.'}

EVA_CONTEXTS[('ipv4/auto_ip_misc.c', 'autoIpGenerateAddr')] = {'path': 'proof/frama-c/codebase/contexts/auto_ip_address_autoIpGenerateAddr.c', 'units': [], 'lib_entry': False, 'coverage': 'Arbitrary36 state bytes and full uint32 entropy; only netContext pointer initialized in AutoIpContext; old address and unused fields unwritten. Actual generator/swap bodies. Contracts have no separation requirement; caller uses disjoint objects.'}

EVA_CONTEXTS[('core/ethernet.c', 'ethInit')] = {'path': 'proof/frama-c/codebase/contexts/table_initializers_ethInit.c', 'units': [], 'lib_entry': False, 'coverage': 'Three calls: initially unwritten table, arbitrary initialized table bytes, and repeated initialization. Neighboring field stays unwritten. Byte-zero result includes padding; no old-state initialization required.'}

EVA_CONTEXTS[('core/udp.c', 'udpInit')] = {'path': 'proof/frama-c/codebase/contexts/table_initializers_udpInit.c', 'units': [], 'lib_entry': False, 'coverage': 'Three calls: initially unwritten table, arbitrary initialized table bytes, and repeated initialization. Neighboring field stays unwritten. Byte-zero result includes padding; no old-state initialization required.'}

EVA_CONTEXTS[('dns/dns_cache.c', 'dnsInit')] = {'path': 'proof/frama-c/codebase/contexts/table_initializers_dnsInit.c', 'units': [], 'lib_entry': False, 'coverage': 'Three calls: initially unwritten table, arbitrary initialized table bytes, and repeated initialization. Neighboring field stays unwritten. Byte-zero result includes padding; no old-state initialization required.'}

EVA_CONTEXTS[('coap/coap_server_observe.c', 'coapServerFindResource')] = {'path': 'proof/frama-c/codebase/contexts/coap_resource_lookup_coapServerFindResource.c', 'units': [], 'lib_entry': False, 'coverage': 'Zero count with unwritten resources pointer and NULL query; five inactive entries with unwritten suffixes and NULL query; arbitrary one-byte keys/count0..5; first-match oracle; query alias into table; unrelated state unwritten.'}

EVA_CONTEXTS[('nts/nts_client_misc.c', 'ntsClientCheckNtsKeTimeout')] = {'path': 'proof/frama-c/codebase/contexts/nts_ke_timeout_ntsClientCheckNtsKeTimeout.c', 'units': [], 'lib_entry': False, 'coverage': 'Full uint32 timestamp, timeout and sampled clock; only required context fields initialized; repeated call with fresh clock; unused state/socket/TLS pointer fields unwritten. Actual no-RTOS clock body inlined; no clock model contract.'}

EVA_CONTEXTS[('nts/nts_client_misc.c', 'ntsClientCheckNtpTimeout')] = {'path': 'proof/frama-c/codebase/contexts/nts_ntp_timeout_ntsClientCheckNtpTimeout.c', 'units': [], 'lib_entry': False, 'coverage': 'Full uint32 primary/retransmission timer fields and clock; old state/timestamp and unrelated fields unwritten; two calls; exact wrapped doubling contract and initialization/frame assertions. Actual clock/state-change bodies inlined.'}

EVA_CONTEXTS[('core/ethernet_misc.c', 'ethCalcCrc')] = {'path': 'proof/frama-c/codebase/contexts/ethernet_crc_ethCalcCrc.c', 'units': [], 'lib_entry': False, 'coverage': 'NULL and one-past zero lengths; arbitrary four-byte slice with length0..4 and unwritten guard bytes; static read-only single-zero-byte result control. Full-size_t source contract, conditional termination at UINT_MAX; no oversized allocation in finite caller.'}

EVA_CONTEXTS[('lldp/lldp_misc.c', 'lldpGeneratePortAddr')] = {'path': 'proof/frama-c/codebase/contexts/lldp_port_address_lldpGeneratePortAddr.c', 'units': [], 'lib_entry': False, 'coverage': 'Arbitrary six source bytes; first copy with numPorts0..1 and unwritten output/index; then full uint8 port index and numPorts2..UINT_MAX. Other fields unwritten. No source/output separation required by contract; caller uses disjoint objects.'}

EVA_CONTEXTS[('core/socket_misc.c', 'socketCreateMulticastGroupEntry')] = {'path': 'proof/frama-c/codebase/contexts/socket_group_create_socketCreateMulticastGroupEntry.c', 'units': [], 'lib_entry': False, 'coverage': 'Default one group/four source slots; full table with NULL source and arbitrary positive size_t length; empty entry with arbitrary fully initialized dual-stack address and full size_t length; exact self-copy; unused metadata/source slots unwritten.'}

EVA_CONTEXTS[('mibs/mib2_impl.c', 'mib2InitIpGroup')] = {'path': 'proof/frama-c/codebase/contexts/mib2_group_defaults_mib2InitIpGroup.c', 'units': [], 'lib_entry': False, 'coverage': 'Three calls: initially unwritten group; independent full-int32 old default fields and full-uint32 untouched counters; repeat initialization. Arbitrary neighboring guards and untouched-field initialization status checked. No old-state initialization precondition.'}

EVA_CONTEXTS[('mibs/mib2_impl.c', 'mib2InitTcpGroup')] = {'path': 'proof/frama-c/codebase/contexts/mib2_group_defaults_mib2InitTcpGroup.c', 'units': [], 'lib_entry': False, 'coverage': 'Three calls: initially unwritten group; independent full-int32 old default fields and full-uint32 untouched counters; repeat initialization. Arbitrary neighboring guards and untouched-field initialization status checked. No old-state initialization precondition.'}

EVA_CONTEXTS[('mibs/mib2_impl.c', 'mib2InitSnmpGroup')] = {'path': 'proof/frama-c/codebase/contexts/mib2_group_defaults_mib2InitSnmpGroup.c', 'units': [], 'lib_entry': False, 'coverage': 'Three calls: initially unwritten group; independent full-int32 old default fields and full-uint32 untouched counters; repeat initialization. Arbitrary neighboring guards and untouched-field initialization status checked. No old-state initialization precondition.'}

EVA_CONTEXTS[('snmp/snmp_agent_usm.c', 'snmpCloneSecurityParameters')] = {'path': 'proof/frama-c/codebase/contexts/snmp_parameter_clone_snmpCloneSecurityParameters.c', 'units': [], 'lib_entry': True, 'coverage': 'Four arbitrary initialized SnmpKey globals under -lib-entry supply all256 unconstrained key bytes; scalar enums retain full uint32 nondeterminism. Only copied source fields initialized in local source; disjoint unwritten destination then exact self-copy. Source/destination status, names and public data remain unwritten. Other globals are not read by this leaf helper.'}

EVA_CONTEXTS[('web_socket/web_socket_misc.c', 'webSocketCheckUtf8Stream')] = {'path': 'proof/frama-c/codebase/contexts/websocket_utf8_webSocketCheckUtf8Stream.c', 'units': [], 'lib_entry': False, 'coverage': 'NULL and unwritten empty calls; invalid leading/continuation bytes with unwritten code point; six arbitrary bytes, separate constant lengths1..6, arbitrary decoder index0..3, full uint32 size/code point and full size_t remaining. Disjoint caller storage. Contract is safety/termination plus successful decoder-state preservation, not complete UTF-8 correctness; arbitrary input/context aliasing not covered by this caller.'}

EVA_CONTEXTS[('netbios/nbns_common.c', 'nbnsParseName')] = {'path': 'proof/frama-c/codebase/contexts/nbns_name_parser_nbnsParseName.c', 'units': [], 'lib_entry': False, 'coverage': 'NULL early errors including wrapped rejected offset; 64 arbitrary input bytes at offsets0,12,30, optional output, unwritten output and neighbor guards; concrete all-A valid encoding. Input/output disjoint in formal caller. Contract retains source/output overlap; successful byte-string guarantee and wrapped admitting guards require independent review.'}

EVA_CONTEXTS[('netbios/nbns_common.c','nbnsParseName')]['coverage'] += ' Caller now uses a byte array cast to the actual packed-header pointer, preserving every input and assertion. Prefix initialization uses (output+1)+(0..k), equivalent to output+(1..k+1). Supplemental context/From drivers retain loop unroll16 and function slevel1000. Active scanning requires the starting byte pointer to designate an object as well as a readable offset range.'

EVA_CONTEXTS[('core/udp.c', 'udpRegisterRxCallback')] = {'path': 'proof/frama-c/codebase/contexts/udp_callbacks_udpRegisterRxCallback.c', 'units': [], 'lib_entry': False, 'coverage': 'NULL interface/callback errors, unwritten interface on NULL callback, first-free positions0/10/19 with unwritten suffix callbacks and metadata, full table, full uint16 port, NULL/live/one-past opaque parameters; actual callback addresses stored and never invoked. Separate valid interface/context caller objects; untouched network fields and opaque bytes.'}

EVA_CONTEXTS[('core/udp.c', 'udpUnregisterRxCallback')] = {'path': 'proof/frama-c/codebase/contexts/udp_callbacks_udpUnregisterRxCallback.c', 'units': [], 'lib_entry': False, 'coverage': 'NULL/empty errors, full uint16 exact matches at positions0/10/19 with duplicate removal and other interfaces retained, repeat miss and constant port53/query54 miss. Inactive metadata and all opaque parameters may remain unwritten; callbacks never invoked. Separate valid interface/context caller objects; untouched network fields and opaque bytes.'}

EVA_CONTEXTS[('netbios/nbns_common.c', 'nbnsCompareName')] = {'path': 'proof/frama-c/codebase/contexts/nbns_name_compare_nbnsCompareName.c', 'units': ['proof/frama-c/codebase/strategies/nbns_name_compare.c'], 'lib_entry': False, 'coverage': 'NULL early errors including wrapped rejected offsets, invalid label/nibble with NULL reference,64 arbitrary input bytes at offsets0/12/30 and all15 arbitrary reference bytes plus one/two-byte NUL-terminated buffers; exact15-byte match without terminator, ASCII case mismatch, padding stop, readonly frames. Checked caller hints expose empty/short reference bounds and initialized two-byte range. Installed toupper contract is an external libc assumption; no body replacement. Packed original API kept.'}

EVA_CONTEXTS[('core/net.c', 'netSetInterfaceName')] = {'path': 'proof/frama-c/codebase/contexts/net_name_setters_netSetInterfaceName.c', 'units': ['../Common/os_port_none.c'], 'lib_entry': False, 'coverage': 'Actual no-RTOS locks. NULL interface/name with unreadable or unwritten counterpart; too-long name with one-past unreadable interface. Arbitrary non-NUL byte values at lengths0/1/7/8, unwritten output suffixes, initialized copied prefix, NUL, same-container disjoint other-member source, arbitrary ID and context/mutex frames. Companion Eva uses ilevel256 to preserve all255 non-NUL bytes through signed conversion. strcpy overlap is excluded only on actual copying paths.'}

EVA_CONTEXTS[('core/net.c', 'netSetHostname')] = {'path': 'proof/frama-c/codebase/contexts/net_name_setters_netSetHostname.c', 'units': ['../Common/os_port_none.c'], 'lib_entry': False, 'coverage': 'Actual no-RTOS locks. NULL interface/name with unreadable or unwritten counterpart; too-long name with one-past unreadable interface. Arbitrary non-NUL byte values at lengths0/1/23/24, unwritten output suffixes, initialized copied prefix, NUL, same-container disjoint other-member source, arbitrary ID and context/mutex frames. Companion Eva uses ilevel256 to preserve all255 non-NUL bytes through signed conversion. strcpy overlap is excluded only on actual copying paths.'}

EVA_CONTEXTS[('mqtt_sn/mqtt_sn_message.c', 'mqttSnParseDisconnect')] = {'path': 'proof/frama-c/codebase/contexts/mqtt_sn_disconnect_mqttSnParseDisconnect.c', 'units': [], 'lib_entry': False, 'coverage': 'Absent zero-duration with old output unwritten and payload unread, one-past payload formation, one-byte failure with NULL/one-past output, all two-octet values at odd position, full size_t lengths with modulo wrap, exact output and frames. No output/source separation required; bounded caller uses disjoint output. Actual swapInt16 body.'}

EVA_CONTEXTS[('mqtt_sn/mqtt_sn_client_message.c', 'mqttSnClientProcessDisconnect')] = {'path': 'proof/frama-c/codebase/contexts/mqtt_sn_disconnect_handler_mqttSnClientProcessDisconnect.c', 'units': [], 'lib_entry': False, 'coverage': 'Actual DISCONNECT parser and swapInt16; one-byte failure permits NULL/one-past context and old state unwritten; absent success initializes state without payload reads; arbitrary byte pairs, full size_t lengths and uint32 old states; embedded message, unchanged unrelated fields.'}

EVA_CONTEXTS[('mld/mld_node_misc.c', 'mldNodeMatchGroup')] = {'path': 'proof/frama-c/codebase/contexts/mld_group_match_mldNodeMatchGroup.c', 'units': [], 'lib_entry': False, 'coverage': 'Inactive NULL/one-past search pointers with addresses unwritten; all 16 arbitrary byte values and full uint32 enum states; self alias, wildcard, first/last mismatch, unused fields; final wildcard with stored group address unwritten. Actual IPv6 constants, assumed existing libc memcmp model.'}

EVA_CONTEXTS[('ftp/ftp_server_misc.c', 'ftpServerStripRootDir')] = {'path': 'proof/frama-c/codebase/contexts/ftp_root_strip_ftpServerStripRootDir.c', 'units': [], 'lib_entry': False, 'coverage': 'Empty/one-character root identity, shorter/equal/longer path, deliberately nonmatching prefix, path aliases root and suffix, full byte values including internal NUL in bounded arbitrary strings. Unused context/tails unwritten. Existing libc strlen specification/builtin, no prefix-validation claim.'}

EVA_CONTEXTS[('ftp/ftp_server_misc.c', 'ftpServerStripUserRootDir')] = {'path': 'proof/frama-c/codebase/contexts/ftp_root_strip_ftpServerStripUserRootDir.c', 'units': [], 'lib_entry': False, 'coverage': 'Empty/one-character root identity, shorter/equal/longer path, deliberately nonmatching prefix, path aliases root and suffix, full byte values including internal NUL in bounded arbitrary strings. Unused context/tails unwritten. Existing libc strlen specification/builtin, no prefix-validation claim.'}

EVA_CONTEXTS[('ftp/ftp_server_misc.c', 'ftpServerIsPathInRootDir')] = {'path': 'proof/frama-c/codebase/contexts/ftp_root_membership_ftpServerIsPathInRootDir.c', 'units': [], 'lib_entry': False, 'coverage': 'Empty root with live unwritten/one-past path; short terminated paths, full bounded nonterminated mismatch, exact/slash/nonseparator boundaries, slash-ending root, root/self suffix aliases, all 256 boundary values. Conditional path[n] validity only after nonempty equal prefix; existing libc strlen/strncmp models.'}

EVA_CONTEXTS[('mibs/ip_mib_impl.c', 'ipMibSetIpAddressSpinLock')] = {'path': 'proof/frama-c/codebase/contexts/mib_spin_setters_ipMibSetIpAddressSpinLock.c', 'units': ['mibs/mib_common.c', 'mibs/ip_mib_module.c'], 'lib_entry': False, 'coverage': 'Actual compare/increment helper and module global; full signed32 old/new counters and signed32 commit, arbitrary ignored lengths/NULL ignored pointers; max/negative/mismatch/dry-run and unwritten union tail controls.'}

EVA_CONTEXTS[('mibs/snmp_usm_mib_impl.c', 'snmpUsmMibSetUserSpinLock')] = {'path': 'proof/frama-c/codebase/contexts/mib_spin_setters_snmpUsmMibSetUserSpinLock.c', 'units': ['mibs/mib_common.c', 'mibs/snmp_usm_mib_module.c'], 'lib_entry': False, 'coverage': 'Actual compare/increment helper and module global; full signed32 old/new counters and signed32 commit, arbitrary ignored lengths/NULL ignored pointers; max/negative/mismatch/dry-run and unwritten union tail controls.'}

EVA_CONTEXTS[('mibs/snmp_vacm_mib_impl.c', 'snmpVacmMibSetViewSpinLock')] = {'path': 'proof/frama-c/codebase/contexts/mib_spin_setters_snmpVacmMibSetViewSpinLock.c', 'units': ['mibs/mib_common.c', 'mibs/snmp_vacm_mib_module.c'], 'lib_entry': False, 'coverage': 'Actual compare/increment helper and module global; full signed32 old/new counters and signed32 commit, arbitrary ignored lengths/NULL ignored pointers; max/negative/mismatch/dry-run and unwritten union tail controls.'}

EVA_CONTEXTS[('mibs/snmp_mib_impl.c', 'snmpMibSetSnmpSetSerialNo')] = {'path': 'proof/frama-c/codebase/contexts/mib_spin_setters_snmpMibSetSnmpSetSerialNo.c', 'units': ['mibs/mib_common.c', 'mibs/snmp_mib_module.c'], 'lib_entry': False, 'coverage': 'Actual compare/increment helper and module global; full signed32 old/new counters and signed32 commit, arbitrary ignored lengths/NULL ignored pointers; max/negative/mismatch/dry-run and unwritten union tail controls.'}

EVA_CONTEXTS[('mibs/mib_common.c', 'mibEncodeIndex')] = {'path': 'proof/frama-c/codebase/contexts/mib_oid_encode_mibEncodeIndex.c', 'units': ['../CycloneCRYPTO/encoding/oid.c'], 'lib_entry': False, 'coverage': 'Actual OID encoder; full value domain (uint32 or uint16), fresh output and exact encoding, NULL/one-past output on insufficient capacity, read-only cursor on error, very large cursor and wrapped-but-rejected sum. Success cursor/output separation; only write-admitting cursor wrap excluded.'}

EVA_CONTEXTS[('mibs/mib_common.c', 'mibEncodeUnsigned32')] = {'path': 'proof/frama-c/codebase/contexts/mib_oid_encode_mibEncodeUnsigned32.c', 'units': ['../CycloneCRYPTO/encoding/oid.c'], 'lib_entry': False, 'coverage': 'Actual OID encoder; full value domain (uint32 or uint16), fresh output and exact encoding, NULL/one-past output on insufficient capacity, read-only cursor on error, very large cursor and wrapped-but-rejected sum. Success cursor/output separation; only write-admitting cursor wrap excluded.'}

EVA_CONTEXTS[('mibs/mib_common.c', 'mibEncodePort')] = {'path': 'proof/frama-c/codebase/contexts/mib_oid_encode_mibEncodePort.c', 'units': ['../CycloneCRYPTO/encoding/oid.c'], 'lib_entry': False, 'coverage': 'Actual OID encoder; full value domain (uint32 or uint16), fresh output and exact encoding, NULL/one-past output on insufficient capacity, read-only cursor on error, very large cursor and wrapped-but-rejected sum. Success cursor/output separation; only write-admitting cursor wrap excluded.'}

EVA_CONTEXTS[('netbios/nbns_common.c','nbnsEncodeName')] = {'path': 'proof/frama-c/codebase/contexts/nbns_name_encode_nbnsEncodeName.c', 'units': [], 'lib_entry': False, 'coverage': 'Arbitrary fifteen bytes followed by NUL, fresh34-byte output plus unwritten guard,15-byte self-alias, wildcard and empty literal cases. Short strings require disjoint output; long strings allow overlap except first output byte on original terminator. This is a sufficient domain, not all safe alias configurations.'}

EVA_CONTEXTS[('mibs/ip_mib_impl.c', 'ipMibSetIpv6RouterAdvertSpinLock')] = {'path': 'proof/frama-c/codebase/contexts/ipv6_mib_spin_ipMibSetIpv6RouterAdvertSpinLock.c', 'units': ['mibs/mib_common.c', 'mibs/ip_mib_module.c'], 'lib_entry': False, 'coverage': 'IPv6-enabled actual setter/helper/global, full signed32 old/new counters and commit; ignored NULL pointers/lengths. Separate disabled profile admits NULL value and no reads/writes.'}

EVA_CONTEXTS[('mibs/ip_mib_impl.c', 'ipMibGetIpAddressSpinLock')] = {'path': 'proof/frama-c/codebase/contexts/mib_spin_getters_ipMibGetIpAddressSpinLock.c', 'units': ['mibs/ip_mib_module.c'], 'lib_entry': False, 'coverage': 'Actual module global with full signed32 counter, fresh disjoint MibVariant integer output and unwritten tail; ignored NULL object/OID/valueLen, arbitrary ignored length, uninitialized or unchanged output-length pointer. Contract only requires writable integer member; no separation assumption.'}

EVA_CONTEXTS[('mibs/snmp_usm_mib_impl.c', 'snmpUsmMibGetUserSpinLock')] = {'path': 'proof/frama-c/codebase/contexts/mib_spin_getters_snmpUsmMibGetUserSpinLock.c', 'units': ['mibs/snmp_usm_mib_module.c'], 'lib_entry': False, 'coverage': 'Actual module global with full signed32 counter, fresh disjoint MibVariant integer output and unwritten tail; ignored NULL object/OID/valueLen, arbitrary ignored length, uninitialized or unchanged output-length pointer. Contract only requires writable integer member; no separation assumption.'}

EVA_CONTEXTS[('mibs/snmp_vacm_mib_impl.c', 'snmpVacmMibGetViewSpinLock')] = {'path': 'proof/frama-c/codebase/contexts/mib_spin_getters_snmpVacmMibGetViewSpinLock.c', 'units': ['mibs/snmp_vacm_mib_module.c'], 'lib_entry': False, 'coverage': 'Actual module global with full signed32 counter, fresh disjoint MibVariant integer output and unwritten tail; ignored NULL object/OID/valueLen, arbitrary ignored length, uninitialized or unchanged output-length pointer. Contract only requires writable integer member; no separation assumption.'}

EVA_CONTEXTS[('mibs/snmp_mib_impl.c', 'snmpMibGetSnmpSetSerialNo')] = {'path': 'proof/frama-c/codebase/contexts/mib_spin_getters_snmpMibGetSnmpSetSerialNo.c', 'units': ['mibs/snmp_mib_module.c'], 'lib_entry': False, 'coverage': 'Actual module global with full signed32 counter, fresh disjoint MibVariant integer output and unwritten tail; ignored NULL object/OID/valueLen, arbitrary ignored length, uninitialized or unchanged output-length pointer. Contract only requires writable integer member; no separation assumption.'}

EVA_CONTEXTS[('mibs/ip_mib_impl.c', 'ipMibGetIpv6RouterAdvertSpinLock')] = {'path': 'proof/frama-c/codebase/contexts/mib_spin_getters_ipMibGetIpv6RouterAdvertSpinLock.c', 'units': ['mibs/ip_mib_module.c'], 'lib_entry': False, 'coverage': 'Actual module global with full signed32 counter, fresh disjoint MibVariant integer output and unwritten tail; ignored NULL object/OID/valueLen, arbitrary ignored length, uninitialized or unchanged output-length pointer. Contract only requires writable integer member; no separation assumption.'}

EVA_CONTEXTS[('mibs/mib_common.c', 'mibDecodeIndex')] = {'path': 'proof/frama-c/codebase/contexts/mib_oid_decode_mibDecodeIndex.c', 'units': ['../CycloneCRYPTO/encoding/oid.c', 'proof/frama-c/codebase/strategies/mib_oid_decode.c'], 'lib_entry': False, 'coverage': 'Actual base128 decoder, arbitrary five bytes and distinct length0..5 calls; fresh output, NULL empty inputs and Index/Port error outputs, read-only syntax-error cursors, overflow, zero success, port-too-large cursor advancement. Return states fully partitioned; explicit bounded initialization-loop frame and variant.', 'split_return': {'mibDecodeIndex': 'full', 'oidDecodeSubIdentifier': 'full'}}

EVA_CONTEXTS[('mibs/mib_common.c', 'mibDecodeUnsigned32')] = {'path': 'proof/frama-c/codebase/contexts/mib_oid_decode_mibDecodeUnsigned32.c', 'units': ['../CycloneCRYPTO/encoding/oid.c', 'proof/frama-c/codebase/strategies/mib_oid_decode.c'], 'lib_entry': False, 'coverage': 'Actual base128 decoder, arbitrary five bytes and distinct length0..5 calls; fresh output, NULL empty inputs and Index/Port error outputs, read-only syntax-error cursors, overflow, zero success, port-too-large cursor advancement. Return states fully partitioned; explicit bounded initialization-loop frame and variant.', 'split_return': {'mibDecodeUnsigned32': 'full', 'oidDecodeSubIdentifier': 'full'}}

EVA_CONTEXTS[('mibs/mib_common.c', 'mibDecodePort')] = {'path': 'proof/frama-c/codebase/contexts/mib_oid_decode_mibDecodePort.c', 'units': ['../CycloneCRYPTO/encoding/oid.c', 'proof/frama-c/codebase/strategies/mib_oid_decode.c'], 'lib_entry': False, 'coverage': 'Actual base128 decoder, arbitrary five bytes and distinct length0..5 calls; fresh output, NULL empty inputs and Index/Port error outputs, read-only syntax-error cursors, overflow, zero success, port-too-large cursor advancement. Return states fully partitioned; explicit bounded initialization-loop frame and variant.', 'split_return': {'mibDecodePort': 'full', 'oidDecodeSubIdentifier': 'full'}}

EVA_CONTEXTS[('ppp/ppp.c', 'pppParseFrameHeader')] = {'path': 'proof/frama-c/codebase/contexts/ppp_frame_header_pppParseFrameHeader.c', 'units': ['proof/frama-c/codebase/strategies/ppp_frame_header.c'], 'lib_entry': False, 'split_return': {'pppParseFrameHeader': 'full'}, 'coverage': 'All256^4 header byte combinations covered by six disjoint input classes: first even, first odd below255, first255 with second0..2 or4..255, prefix255/3 with third odd or even. Distinct length0..4 calls per class; other bytes unrestricted. Fresh output, NULL/readonly errors, SIZE_MAX one-byte compressed input, even second protocol octet, legal word/byte alias.156 caller assertions; full return splits. No callees.'}

EVA_CONTEXTS[('ipv4/ipv4.c', 'ipv4SetHostAddr')] = {'path': 'proof/frama-c/codebase/contexts/ipv4_host_setters_ipv4SetHostAddr.c', 'units': ['core/net.c', '../Common/os_port_none.c'], 'lib_entry': False, 'split_return': {'ipv4SetHostAddr': 'full', 'ipv4SetHostAddrEx': 'full'}, 'coverage': 'Fulluint32 address and fulluint32 index forEx; fresh interface address fields, only netContext pointer initialized; actual no-RTOS locks; NULL and readonly multicast/bad-index errors; broadcast accepted, zero invalidates, readonly NetContext success. mDNS responder disabled as in source profile.'}

EVA_CONTEXTS[('ipv4/ipv4.c', 'ipv4SetHostAddrEx')] = {'path': 'proof/frama-c/codebase/contexts/ipv4_host_setters_ipv4SetHostAddrEx.c', 'units': ['core/net.c', '../Common/os_port_none.c'], 'lib_entry': False, 'split_return': {'ipv4SetHostAddrEx': 'full'}, 'coverage': 'Fulluint32 address and fulluint32 index forEx; fresh interface address fields, only netContext pointer initialized; actual no-RTOS locks; NULL and readonly multicast/bad-index errors; broadcast accepted, zero invalidates, readonly NetContext success. mDNS responder disabled as in source profile.'}

EVA_CONTEXTS[('lldp/lldp_tlv.c', 'lldpGetFirstTlv')] = {'path': 'proof/frama-c/codebase/contexts/lldp_tlv_extract_lldpGetFirstTlv.c', 'units': [], 'lib_entry': False, 'split_return': {'lldpGetFirstTlv': 'full', 'lldpGetNextTlv': 'full'}, 'coverage': 'All two-byte header values at length0..6, fresh output and uninitialized payload; first old cursor uninitialized; Next readonly EOF at SIZE_MAX.'}

EVA_CONTEXTS[('lldp/lldp_tlv.c', 'lldpGetNextTlv')] = {'path': 'proof/frama-c/codebase/contexts/lldp_tlv_extract_lldpGetNextTlv.c', 'units': [], 'lib_entry': False, 'split_return': {'lldpGetNextTlv': 'full'}, 'coverage': 'All two-byte header values at length0..6, fresh output and uninitialized payload; first old cursor uninitialized; Next readonly EOF at SIZE_MAX.'}

EVA_CONTEXTS[('lldp/lldp_tlv.c', 'lldpDecodeMgmtAddrTlv')] = {'path': 'proof/frama-c/codebase/contexts/lldp_mgmt_decode_lldpDecodeMgmtAddrTlv.c', 'units': [], 'lib_entry': False, 'split_return': {'lldpDecodeMgmtAddrTlv': 'full'}, 'coverage': 'All first-byte and OID length byte values; separate length0,1,2,7,8,9,38,166,SIZE_MAX calls; conditional two-byte reads, fresh optional outputs and readonly short errors. No output separation in contract.'}

EVA_CONTEXTS[('lldp/lldp_fsm.c', 'lldpFsmError')] = {'path': 'proof/frama-c/codebase/contexts/trace_noops_lldpFsmError.c', 'units': [], 'lib_entry': False, 'coverage': 'Actual feature-enabled body at existing low trace level, no memory requirements. NULL, fresh pointed-to bytes/fields, one-past, readonly unwritten objects and arbitrary marker preservation; full size_t lengths for MQTT-SN. Logging threshold branch separately retained and unresolved.'}

EVA_CONTEXTS[('mqtt_sn/mqtt_sn_debug.c', 'mqttSnDumpWillMsg')] = {'path': 'proof/frama-c/codebase/contexts/trace_noops_mqttSnDumpWillMsg.c', 'units': [], 'lib_entry': False, 'coverage': 'Actual feature-enabled body at existing low trace level, no memory requirements. NULL, fresh pointed-to bytes/fields, one-past, readonly unwritten objects and arbitrary marker preservation; full size_t lengths for MQTT-SN. Logging threshold branch separately retained and unresolved.'}

EVA_CONTEXTS[('mqtt_sn/mqtt_sn_debug.c', 'mqttSnDumpWillMsgUpd')] = {'path': 'proof/frama-c/codebase/contexts/trace_noops_mqttSnDumpWillMsgUpd.c', 'units': [], 'lib_entry': False, 'coverage': 'Actual feature-enabled body at existing low trace level, no memory requirements. NULL, fresh pointed-to bytes/fields, one-past, readonly unwritten objects and arbitrary marker preservation; full size_t lengths for MQTT-SN. Logging threshold branch separately retained and unresolved.'}

EVA_CONTEXTS[('mqtt_sn/mqtt_sn_debug.c', 'mqttSnDumpPingReq')] = {'path': 'proof/frama-c/codebase/contexts/trace_noops_mqttSnDumpPingReq.c', 'units': [], 'lib_entry': False, 'coverage': 'Actual feature-enabled body at existing low trace level, no memory requirements. NULL, fresh pointed-to bytes/fields, one-past, readonly unwritten objects and arbitrary marker preservation; full size_t lengths for MQTT-SN. Logging threshold branch separately retained and unresolved.'}

EVA_CONTEXTS[('web_socket/web_socket.c', 'webSocketInit')] = {'path': 'proof/frama-c/codebase/contexts/websocket_init_webSocketInit.c', 'units': [], 'lib_entry': False, 'coverage': 'Actual global initializer, WebSocket and TLS enabled. Three calls from initial zero global storage, arbitrary constant byte patterns (all 256 via signed-char fill values, avoiding known memset model conversion defect), and repeated zero state. Exact return, all bytes including padding zero and initialized, NULL/non-NULL separate callback preserved; callback never invoked.'}

EVA_CONTEXTS[('mibs/lldp_mib_impl.c', 'lldpMibLock')] = {'path': 'proof/frama-c/codebase/contexts/lldp_mib_locks_lldpMibLock.c', 'units': ['lldp/lldp_mgmt.c', 'mibs/lldp_mib_module.c', '../Common/os_port_none.c'], 'lib_entry': False, 'coverage': 'Actual MIB global and LLDP management/no-RTOS mutex bodies. Initially unwritten context, full32bit interval/mutex, constant read-only context and read-only unwritten context. Exact global pointer preservation and no context writes/initialization. LLDP MIB and LLDP support enabled; no synchronization claim.'}

EVA_CONTEXTS[('mibs/lldp_mib_impl.c', 'lldpMibUnlock')] = {'path': 'proof/frama-c/codebase/contexts/lldp_mib_locks_lldpMibUnlock.c', 'units': ['lldp/lldp_mgmt.c', 'mibs/lldp_mib_module.c', '../Common/os_port_none.c'], 'lib_entry': False, 'coverage': 'Actual MIB global and LLDP management/no-RTOS mutex bodies. Initially unwritten context, full32bit interval/mutex, constant read-only context and read-only unwritten context. Exact global pointer preservation and no context writes/initialization. LLDP MIB and LLDP support enabled; no synchronization claim.'}

EVA_CONTEXTS[('mqtt/mqtt_client_misc.c', 'mqttSerializeHeader')] = {'path': 'proof/frama-c/codebase/contexts/mqtt_header_encode_mqttSerializeHeader.c', 'units': [], 'lib_entry': False, 'split_return': {'mqttSerializeHeader': 'full'}, 'coverage': 'MQTT fixed-header prepend serialization. Full size_t positions on invalid-length path, full oversized remaining lengths, read-only zero-prefix failure, fresh byte output with all valid remaining lengths and full integer flag/enum representations. Wire header, length bytes, initialized output and untouched unwritten prefix.'}

EVA_CONTEXTS[('mqtt/mqtt_client_misc.c','mqttSerializeHeader')]['units'] = ['proof/frama-c/codebase/strategies/mqtt_header_encode.c']

EVA_CONTEXTS[('mqtt/mqtt_client_misc.c', 'mqttDeserializeHeader')] = {'path': 'proof/frama-c/codebase/contexts/mqtt_header_decode_partitioned.c', 'units': ['proof/frama-c/codebase/strategies/mqtt_header_encode.c'], 'lib_entry': False, 'split_return': {'mqttDeserializeHeader': 'full'}, 'coverage': 'Actual-body decoder RTE and caller assertions only, not a full memory-safety/functional contract.256 header-byte partitions, all four remaining bytes and size_t bufferLen retained, cursor0 and separate outputs. All128 two-byte minimal allocations, partial read-only error, cursor/accumulator alias error and SIZE_MAX-1 NULL-buffer early error. No arbitrary-cursor or unrestricted-alias theorem.'}

EVA_CONTEXTS[('mibs/snmp_usm_mib_impl.c', 'snmpUsmMibLock')] = {'path': 'proof/frama-c/codebase/contexts/mib_temp_reset_snmpUsmMibLock.c', 'units': ['mibs/snmp_usm_mib_module.c', 'proof/frama-c/codebase/strategies/mib_temp_reset.c'], 'lib_entry': False, 'coverage': 'Actual temporary-record clearing body and actual global definition; SNMPv3 and selected MIB enabled, VACM enabled for VACM. Initial zero state, all 256 constant byte patterns via signed-char fill values, repeated call. NULL/non-NULL context pointer preservation; full int32 counter preservation where present. No synchronization or secure-erasure claim.'}

EVA_CONTEXTS[('mibs/snmp_usm_mib_impl.c', 'snmpUsmMibUnlock')] = {'path': 'proof/frama-c/codebase/contexts/mib_temp_reset_snmpUsmMibUnlock.c', 'units': ['mibs/snmp_usm_mib_module.c', 'proof/frama-c/codebase/strategies/mib_temp_reset.c'], 'lib_entry': False, 'coverage': 'Actual temporary-record clearing body and actual global definition; SNMPv3 and selected MIB enabled, VACM enabled for VACM. Initial zero state, all 256 constant byte patterns via signed-char fill values, repeated call. NULL/non-NULL context pointer preservation; full int32 counter preservation where present. No synchronization or secure-erasure claim.'}

EVA_CONTEXTS[('mibs/snmp_community_mib_impl.c', 'snmpCommunityMibLock')] = {'path': 'proof/frama-c/codebase/contexts/mib_temp_reset_snmpCommunityMibLock.c', 'units': ['mibs/snmp_community_mib_module.c', 'proof/frama-c/codebase/strategies/mib_temp_reset.c'], 'lib_entry': False, 'coverage': 'Actual temporary-record clearing body and actual global definition; SNMPv3 and selected MIB enabled, VACM enabled for VACM. Initial zero state, all 256 constant byte patterns via signed-char fill values, repeated call. NULL/non-NULL context pointer preservation; full int32 counter preservation where present. No synchronization or secure-erasure claim.'}

EVA_CONTEXTS[('mibs/snmp_community_mib_impl.c', 'snmpCommunityMibUnlock')] = {'path': 'proof/frama-c/codebase/contexts/mib_temp_reset_snmpCommunityMibUnlock.c', 'units': ['mibs/snmp_community_mib_module.c', 'proof/frama-c/codebase/strategies/mib_temp_reset.c'], 'lib_entry': False, 'coverage': 'Actual temporary-record clearing body and actual global definition; SNMPv3 and selected MIB enabled, VACM enabled for VACM. Initial zero state, all 256 constant byte patterns via signed-char fill values, repeated call. NULL/non-NULL context pointer preservation; full int32 counter preservation where present. No synchronization or secure-erasure claim.'}

EVA_CONTEXTS[('mibs/snmp_vacm_mib_impl.c', 'snmpVacmMibLock')] = {'path': 'proof/frama-c/codebase/contexts/mib_temp_reset_snmpVacmMibLock.c', 'units': ['mibs/snmp_vacm_mib_module.c', 'proof/frama-c/codebase/strategies/mib_temp_reset.c'], 'lib_entry': False, 'coverage': 'Actual temporary-record clearing body and actual global definition; SNMPv3 and selected MIB enabled, VACM enabled for VACM. Initial zero state, all 256 constant byte patterns via signed-char fill values, repeated call. NULL/non-NULL context pointer preservation; full int32 counter preservation where present. No synchronization or secure-erasure claim.'}

EVA_CONTEXTS[('mibs/snmp_vacm_mib_impl.c', 'snmpVacmMibUnlock')] = {'path': 'proof/frama-c/codebase/contexts/mib_temp_reset_snmpVacmMibUnlock.c', 'units': ['mibs/snmp_vacm_mib_module.c', 'proof/frama-c/codebase/strategies/mib_temp_reset.c'], 'lib_entry': False, 'coverage': 'Actual temporary-record clearing body and actual global definition; SNMPv3 and selected MIB enabled, VACM enabled for VACM. Initial zero state, all 256 constant byte patterns via signed-char fill values, repeated call. NULL/non-NULL context pointer preservation; full int32 counter preservation where present. No synchronization or secure-erasure claim.'}

EVA_CONTEXTS[('mibs/mib2_impl_sys.c', 'mib2GetSysUpTime')] = {'path': 'proof/frama-c/codebase/contexts/mib_uptime_mib2GetSysUpTime.c', 'units': ['../Common/os_port_none.c'], 'lib_entry': False, 'coverage': 'Actual pinned no-RTOS clock with full uint32 volatile tick domain; fresh output, unwritten suffix/length, all 256 signed-char fill patterns, repeated write, read-only and NULL ignored valueLen, NULL ignored object/OID and full-size length endpoint. Result, initialized uint32 ticks and upper bound; no exact-time or concurrent-clock relation.'}

EVA_CONTEXTS[('mibs/snmp_mib_impl.c', 'snmpMibGetSysUpTime')] = {'path': 'proof/frama-c/codebase/contexts/mib_uptime_snmpMibGetSysUpTime.c', 'units': ['../Common/os_port_none.c'], 'lib_entry': False, 'coverage': 'Actual pinned no-RTOS clock with full uint32 volatile tick domain; fresh output, unwritten suffix/length, all 256 signed-char fill patterns, repeated write, read-only and NULL ignored valueLen, NULL ignored object/OID and full-size length endpoint. Result, initialized uint32 ticks and upper bound; no exact-time or concurrent-clock relation.'}

EVA_CONTEXTS[('core/nic.c','nicGetLogicalInterface')] = {'path': 'proof/frama-c/codebase/contexts/nic_logical.c', 'units': ['core/ethernet.c'], 'lib_entry': False, 'coverage': 'Actual VLAN-enabled logical-interface walk, actual Ethernet constants. Three nodes, matching terminal address, zero/one/three bounds, bounded two-node cycle and full uint32 count with first-node match. External memcmp specification remains an explicit analysis dependency.'}

EVA_CONTEXTS[('echo/echo_server.c', 'echoServerDeinit')] = {'path': 'proof/frama-c/codebase/contexts/event_deinit_echoServerDeinit.c', 'units': ['../Common/os_port_none.c'], 'lib_entry': False, 'coverage': 'Actual selected deinitializer and empty no-RTOS osDeleteEvent; NULL call, initially unwritten context/event, all 256 signed-char fill patterns, repeated zero state. All bytes including padding initialized/zero. No other RTOS resource or synchronization claim.'}

EVA_CONTEXTS[('tftp/tftp_server.c', 'tftpServerDeinit')] = {'path': 'proof/frama-c/codebase/contexts/event_deinit_tftpServerDeinit.c', 'units': ['../Common/os_port_none.c'], 'lib_entry': False, 'coverage': 'Actual selected deinitializer and empty no-RTOS osDeleteEvent; NULL call, initially unwritten context/event, all 256 signed-char fill patterns, repeated zero state. All bytes including padding initialized/zero. No other RTOS resource or synchronization claim.'}

EVA_CONTEXTS[('dhcpv6/dhcpv6_relay.c', 'dhcpv6RelayDeinit')] = {'path': 'proof/frama-c/codebase/contexts/event_deinit_dhcpv6RelayDeinit.c', 'units': ['../Common/os_port_none.c'], 'lib_entry': False, 'coverage': 'Actual selected deinitializer and empty no-RTOS osDeleteEvent; NULL call, initially unwritten context/event, all 256 signed-char fill patterns, repeated zero state. All bytes including padding initialized/zero. No other RTOS resource or synchronization claim.'}

EVA_CONTEXTS[('coap/coap_server_observe.c', 'coapServerDeleteObserver')] = {'path': 'proof/frama-c/codebase/contexts/coap_observer_clear.c', 'units': [], 'lib_entry': False, 'coverage': 'Actual CoAP observer clear, server and observe enabled, ordinary below-INFO tracing unchanged. Inactive object with only state initialized; every nonzero uint32 enum value; all 256 signed-char fill patterns, repeated clearing and read-only inactive object. No requirement to write inactive storage or initialize unread fields.'}

EVA_CONTEXTS[('coap/coap_server_observe.c', 'coapServerCreateObserver')] = {'path': 'proof/frama-c/codebase/contexts/coap_observer_create.c', 'units': ['../Common/os_port_none.c'], 'lib_entry': False, 'coverage': 'Actual observer creation and no-RTOS clock. Full uint32 clock and uint16 port; eight arbitrary token bytes; second-slot success, no-slot NULL token with SIZE_MAX length, zero observers with unwritten table pointer, and UINT_MAX count with first-slot success and non-NULL empty token. No independent memory/frame theorem.'}

EVA_CONTEXTS[('coap/coap_server_observe.c', 'coapServerFindObserver')] = {'path': 'proof/frama-c/codebase/contexts/coap_observer_lookup.c', 'units': ['core/ip.c'], 'lib_entry': False, 'coverage': 'Actual observer lookup and IP comparator. Unspecified-address comparison, arbitrary one-byte token/full port, inactive prefix, unused NULL tokens on length mismatch and all-inactive paths, empty count with unwritten pointer, UINT_MAX count immediate zero-token match. Baseline memcmp-result precision leaves found pointer and state-read checks unresolved; no complete caller certificate.'}

EVA_CONTEXTS[('coap/coap_client_misc.c', 'coapClientGenerateToken')] = {'path': 'proof/frama-c/codebase/contexts/coap_token_generation.c', 'units': ['core/net.c', 'core/net_misc.c', '../Common/os_port_none.c'], 'lib_entry': False, 'coverage': 'Actual token wrapper and pinned no-RTOS memory-effect call chain. Only tokenLen bitfield initialized in header; full four-bit length0..15, arbitrary36 state bytes and full uint32 entropy/signed running; writable output capacity15; readonly zero-length network context. No separation requirement or randomness-security theorem.'}

EVA_CONTEXTS[('coap/coap_client_request.c', 'coapClientSetType')] = {'path': 'proof/frama-c/codebase/contexts/coap_header_wrappers_coapClientSetType.c', 'units': ['coap/coap_message.c'], 'lib_entry': False, 'coverage': 'Actual nullable CoAP wrapper and byte setter. NULL inputs, all short lengths with unwritten header, full long size_t domain/full uint32 enum, exact selected byte/truncation, neighbor preservation, zero/MAX enum, SIZE_MAX length, read-only short input and fresh minimally initialized success. Packed callee proof gaps remain explicit.'}

EVA_CONTEXTS[('coap/coap_client_request.c', 'coapClientSetMethodCode')] = {'path': 'proof/frama-c/codebase/contexts/coap_header_wrappers_coapClientSetMethodCode.c', 'units': ['coap/coap_message.c'], 'lib_entry': False, 'coverage': 'Actual nullable CoAP wrapper and byte setter. NULL inputs, all short lengths with unwritten header, full long size_t domain/full uint32 enum, exact selected byte/truncation, neighbor preservation, zero/MAX enum, SIZE_MAX length, read-only short input and fresh minimally initialized success. Packed callee proof gaps remain explicit.'}

EVA_CONTEXTS[('coap/coap_server_request.c', 'coapServerSetResponseCode')] = {'path': 'proof/frama-c/codebase/contexts/coap_header_wrappers_coapServerSetResponseCode.c', 'units': ['coap/coap_message.c'], 'lib_entry': False, 'coverage': 'Actual nullable CoAP wrapper and byte setter. NULL inputs, all short lengths with unwritten header, full long size_t domain/full uint32 enum, exact selected byte/truncation, neighbor preservation, zero/MAX enum, SIZE_MAX length, read-only short input and fresh minimally initialized success. Packed callee proof gaps remain explicit.'}

EVA_CONTEXTS[('mibs/mib_common.c', 'mibDecodeOctetString')] = {'path': 'proof/frama-c/codebase/contexts/mib_string_decode_mibDecodeOctetString.c', 'units': ['../CycloneCRYPTO/encoding/oid.c', 'proof/frama-c/codebase/strategies/mib_oid_decode.c'], 'lib_entry': False, 'coverage': 'Actual OID and octet decoder bodies: explicit and implied lengths; zero/exact/insufficient output capacity; arbitrary low bytes; malformed/overflow/truncated sub-identifiers; empty NULL octet output and readonly cursor; string terminator, fresh output, readonly syntax error with NULL output. Bounded callers; no claim of universal heap coverage.', 'split_return': {'mibDecodeOctetString': 'full', 'oidDecodeSubIdentifier': 'full'}}

EVA_CONTEXTS[('mibs/mib_common.c', 'mibDecodeString')] = {'path': 'proof/frama-c/codebase/contexts/mib_string_decode_mibDecodeString.c', 'units': ['../CycloneCRYPTO/encoding/oid.c', 'proof/frama-c/codebase/strategies/mib_oid_decode.c'], 'lib_entry': False, 'coverage': 'Actual OID and octet decoder bodies: explicit and implied lengths; zero/exact/insufficient output capacity; arbitrary low bytes; malformed/overflow/truncated sub-identifiers; empty NULL octet output and readonly cursor; string terminator, fresh output, readonly syntax error with NULL output. Bounded callers; no claim of universal heap coverage.', 'split_return': {'mibDecodeString': 'full', 'mibDecodeOctetString': 'full', 'oidDecodeSubIdentifier': 'full'}}

EVA_CONTEXTS[('mibs/mib_common.c', 'mibEncodeOctetString')] = {'path': 'proof/frama-c/codebase/contexts/mib_string_encode_mibEncodeOctetString.c', 'units': ['../CycloneCRYPTO/encoding/oid.c', 'proof/frama-c/codebase/strategies/mib_string_decode.c'], 'lib_entry': False, 'coverage': 'Actual OID/octet encoder bodies and existing strlen model. Explicit/implied lengths0..2; arbitrary1..127 and128..255 bytes, zero/exact/insufficient capacities, partial writes, NULL implied-empty cursor/output/data, readonly prefix-error cursor with unused source, fresh output and unwritten frame bytes. Full bodies and features retained.', 'split_return': {'mibEncodeOctetString': 'full', 'oidEncodeSubIdentifier': 'full'}}

EVA_CONTEXTS[('mibs/mib_common.c', 'mibEncodeString')] = {'path': 'proof/frama-c/codebase/contexts/mib_string_encode_mibEncodeString.c', 'units': ['../CycloneCRYPTO/encoding/oid.c', 'proof/frama-c/codebase/strategies/mib_string_decode.c'], 'lib_entry': False, 'coverage': 'Actual OID/octet encoder bodies and existing strlen model. Explicit/implied lengths0..2; arbitrary1..127 and128..255 bytes, zero/exact/insufficient capacities, partial writes, NULL implied-empty cursor/output/data, readonly prefix-error cursor with unused source, fresh output and unwritten frame bytes. Full bodies and features retained.', 'split_return': {'mibEncodeString': 'full', 'mibEncodeOctetString': 'full', 'oidEncodeSubIdentifier': 'full'}}

EVA_CONTEXTS[('mibs/mib_common.c', 'mibEncodeObjectIdentifier')] = {'path': 'proof/frama-c/codebase/contexts/mib_object_id_mibEncodeObjectIdentifier.c', 'units': ['../CycloneCRYPTO/encoding/oid.c', 'proof/frama-c/codebase/strategies/mib_oid_decode.c', 'proof/frama-c/codebase/strategies/mib_string_decode.c'], 'lib_entry': False, 'coverage': 'Actual object-ID encoder/decoder and both OID helpers. Explicit/implied nodes, actual OR-combination result, zero/insufficient/exact capacities, raw tail copying, malformed tail before cursor/first-byte read, NULL unused input/output, readonly error cursor, uninitialized cursor initialized by aliased output-length store, and length/cursor alias semantics. Round-trip counterexample remains separate.', 'split_return': {'mibEncodeObjectIdentifier': 'full', 'oidEncodeSubIdentifier': 'full', 'oidDecodeSubIdentifier': 'full'}}

EVA_CONTEXTS[('mibs/mib_common.c', 'mibDecodeObjectIdentifier')] = {'path': 'proof/frama-c/codebase/contexts/mib_object_id_mibDecodeObjectIdentifier.c', 'units': ['../CycloneCRYPTO/encoding/oid.c', 'proof/frama-c/codebase/strategies/mib_oid_decode.c', 'proof/frama-c/codebase/strategies/mib_string_decode.c'], 'lib_entry': False, 'coverage': 'Actual object-ID encoder/decoder and both OID helpers. Explicit/implied nodes, actual OR-combination result, zero/insufficient/exact capacities, raw tail copying, malformed tail before cursor/first-byte read, NULL unused input/output, readonly error cursor, uninitialized cursor initialized by aliased output-length store, and length/cursor alias semantics. Round-trip counterexample remains separate.', 'split_return': {'mibDecodeObjectIdentifier': 'full', 'oidEncodeSubIdentifier': 'full', 'oidDecodeSubIdentifier': 'full'}}

EVA_CONTEXTS[('core/net.c', 'netSetEui64')] = {'path': 'proof/frama-c/codebase/contexts/net_eui64_netSetEui64.c', 'units': ['../Common/os_port_none.c'], 'lib_entry': False, 'coverage': 'No-RTOS EUI-64 setter: arbitrary eight source bytes, exact self-copy, destination/context frames, unread NULL-argument paths and one-past unused interface, fresh target fields, read-only context and unrelated unwritten metadata.'}

EVA_CONTEXTS[('mibs/mib_common.c', 'mibCompIpAddr')] = {'path': 'proof/frama-c/codebase/contexts/mib_ip_compare_mibCompIpAddr.c', 'units': [], 'lib_entry': False, 'coverage': 'Full size_t unequal lengths, zero and self comparisons with unwritten payload, arbitrary one-byte equal/different/self comparisons with unwritten suffix, readonly input and exact frames. Existing external memcmp specification remains an explicit dependency.'}

EVA_CONTEXTS[('mqtt/mqtt_client_misc.c', 'mqttSerializeString')] = {'path': 'proof/frama-c/codebase/contexts/mqtt_string_encode_mqttSerializeString.c', 'units': [], 'lib_entry': False, 'coverage': 'Actual modular capacity test, readonly/NULL no-access errors spanning size_t, arbitrary payload bytes, uninitialized header-as-source initialized by the two header writes, one-past zero-copy source and disjoint slices of one buffer. Existing memcpy model remains external.'}

EVA_CONTEXTS[('core/net.c', 'netSetMacAddr')] = {'path': 'proof/frama-c/codebase/contexts/net_mac_netSetMacAddr.c', 'units': ['../Common/os_port_none.c', 'core/ethernet.c'], 'lib_entry': False, 'coverage': 'No-RTOS, Ethernet enabled: arbitrary six-byte ordinary and exact self-copy, unused NULL/error paths, actual MAC conversion and lock/mutex bodies. Separate body views investigate source/EUI overlap excluded by the existing helper contract.'}

EVA_CONTEXTS[('dns/dns_cache.c', 'dnsDeleteEntry')] = {'path': 'proof/frama-c/codebase/contexts/dns_delete_dnsDeleteEntry.c', 'units': ['core/udp.c'], 'lib_entry': False, 'coverage': 'NULL, inactive arbitrary states, unread short-circuit fields, pending zero-port/null-interface cases, empty/duplicate-match tables, embedded DNS entry and readonly empty context. Actual UDP removal body; no callback invocation. Separate companion carries a negative assertion; helper pointer-model closure remains open.'}

EVA_CONTEXTS[('core/tcp_misc.c', 'tcpComputeRto')] = {'path': 'proof/frama-c/codebase/contexts/tcp_compute_rto_tcpComputeRto.c', 'units': [], 'lib_entry': False, 'coverage': 'Idle and pending partially initialized/read-only sockets; equal and half-range sequence boundaries; wrapping active first estimate; full signed busy flag and uint32 sequence/time/estimator fields. Actual no-RTOS clock body inlined, trace below DEBUG. Separate sign-partitioned companion validates all dependency clauses; mixed-caller return dependency remains Unknown.'}

EVA_CONTEXTS[('core/net.c', 'netStart')] = {'path': 'proof/frama-c/codebase/contexts/net_start_netStart.c', 'units': [], 'lib_entry': False, 'coverage': 'NULL; start with only running initialized; second start; full negative and positive running ranges partitioned without domain loss. Untouched task parameters, entropy, stop and taskId initialization checked. Actual no-RTOS osCreateTask inlined; it does not invoke netTask.'}

EVA_CONTEXTS[('web_socket/web_socket.c', 'webSocketSetTimeout')] = {'path': 'proof/frama-c/codebase/contexts/websocket_timeout_webSocketSetTimeout.c', 'units': ['core/socket.c', 'core/net.c', '../Common/os_port_none.c'], 'lib_entry': False, 'coverage': 'Full uint32 timeout values, NULL WebSocket, no socket, partially initialized standalone and NetContext-embedded sockets; exact timeout propagation and untouched field initialization. Actual socket setter and no-RTOS locks.'}

EVA_CONTEXTS[('core/socket.c', 'socketSetTimeout')] = {'path': 'proof/frama-c/codebase/contexts/websocket_timeout_socketSetTimeout.c', 'units': ['core/net.c', '../Common/os_port_none.c'], 'lib_entry': False, 'coverage': 'NULL and partially initialized standalone/NetContext-embedded sockets, full uint32 timeout values, exact stored timeout and untouched type/mutex/running fields. Replaces unconstrained generated parent pointer with concrete actual storage; independent contract remains general.'}

EVA_CONTEXTS[('tftp/tftp_client_misc.c', 'tftpClientProcessAckPacket')] = {'path': 'proof/frama-c/codebase/contexts/tftp_ack_tftpClientProcessAckPacket.c', 'units': ['../Common/cpu_endian.c'], 'lib_entry': False, 'coverage': 'Short lengths0..3 with NULL context/packet, inactive states8..UINT32_MAX and NULL packet, fixed matching block17 and port123 through WRQ/DATA/LAST_DATA, partial input/output initialization and checked acceptance. This concrete dependency caller does not restrict the independent full-domain contract; separate mixed caller and native aliases remain in the evidence.'}

EVA_CONTEXTS[('tftp/tftp_client_misc.c', 'tftpClientProcessErrorPacket')] = {'path': 'proof/frama-c/codebase/contexts/tftp_error_tftpClientProcessErrorPacket.c', 'units': [], 'lib_entry': False, 'coverage': 'Short lengths0..3 with NULL context/packet, inactive states8..UINT32_MAX accepted with NULL packet and length4, wrong port with SIZE_MAX length and NULL packet, accepted ACK with length5 and NULL packet, partial context initialization. Payload tail is separately exercised by Eva and native fixtures; the independent contract includes that branch.'}

EVA_CONTEXTS[('core/ethernet_misc.c', 'ethUpdateErrorStats')] = {'path': 'proof/frama-c/codebase/contexts/ethernet_error_stats_ethUpdateErrorStats.c', 'units': [], 'lib_entry': False, 'coverage': 'Statistics enabled by the Ethernet-misc profile. Negative signed error selector with NULL interface; all five recognized codes; uint32 wraparound and near-wrap counter; unrelated fields remain uninitialized. Separate full-domain symbolic caller passes21/21 and remains in the evidence.'}

EVA_CONTEXTS[('ipv4/ipv4_misc.c', 'ipv4TrapIgmpPacket')] = {'path': 'proof/frama-c/codebase/contexts/igmp_trap_ipv4TrapIgmpPacket.c', 'units': ['../Common/cpu_endian.c'], 'lib_entry': False, 'coverage': 'Actual byte-swap helper and IPv4 classifier; fragmented packet with only fragment field initialized, unfragmented unicast with protocol uninitialized, recognized IGMP, other protocol, DF/reserved flag acceptance, untouched length/checksum initialization. These concrete representative branches supplement the general independent contract; symbolic contract-copy and native full fragment/type samples remain in the family evidence.'}
INPUTS.append('proof/frama-c/codebase/contexts/igmp_trap_ipv4TrapIgmpPacket.c')

EVA_CONTEXTS[('core/ethernet_misc.c', 'ethPadFrame')] = {'path': 'proof/frama-c/codebase/contexts/ethernet_padding_ethPadFrame.c', 'units': ['core/net_mem.c'], 'lib_entry': False, 'coverage': 'Actual descriptor append: full size_t no-padding range with NULL buffer, read-only sufficient/full lengths, inverted capacity, successful lengths0/1/59 with initially unwritten descriptors, exact count/length/size, observed static zero bytes and untouched next descriptor. Full concrete caller WP hits flexible-array model limitation; target and independent proofs recorded separately.'}
INPUTS.append('proof/frama-c/codebase/contexts/ethernet_padding_ethPadFrame.c')

EVA_CONTEXTS[('ipv4/ipv4_misc.c', 'ipv4UpdateInStats')] = {'path': 'proof/frama-c/codebase/contexts/ipv4_packet_stats_ipv4UpdateInStats.c', 'units': [], 'lib_entry': False, 'coverage': 'Existing full-initialization and whole-object-separation contract. Enabled IPv4 counters with one address slot; global/directed broadcast, multicast, unicast and /32 exclusion, noncontiguous mask and unnamed non-invalid state, uint64 wrap and SIZE_MAX lengths. Five concrete independent objects. Actual classifier and full caller proofs are separately recorded; no precise target From clause or universal exact-counter postcondition is added.'}
INPUTS.append('proof/frama-c/codebase/contexts/ipv4_packet_stats_ipv4UpdateInStats.c')

EVA_CONTEXTS[('ipv4/ipv4_misc.c', 'ipv4UpdateOutStats')] = {'path': 'proof/frama-c/codebase/contexts/ipv4_packet_stats_ipv4UpdateOutStats.c', 'units': [], 'lib_entry': False, 'coverage': 'Existing full-initialization and whole-object-separation contract. Enabled IPv4 counters with one address slot; global/directed broadcast, multicast, unicast and /32 exclusion, noncontiguous mask and unnamed non-invalid state, uint64 wrap and SIZE_MAX lengths. Five concrete independent objects. Actual classifier and full caller proofs are separately recorded; no precise target From clause or universal exact-counter postcondition is added.'}
INPUTS.append('proof/frama-c/codebase/contexts/ipv4_packet_stats_ipv4UpdateOutStats.c')
