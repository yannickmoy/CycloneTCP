# DHCPv6 client address add/remove — qualified investigation

Reviewed/accepted/certified: **false**. Runtime memory, return/termination, address selection, updates, frames and dependencies only. No general target, helper or ordinary-parser certificate is asserted.

AddAddr scans active entries for the first matching address, remembering the first free entry. A later active match wins over an earlier free slot. If every entry is busy and different, it writes nothing. Otherwise it copies the address and stores both lifetime parameters without requiring preferred<=valid or nonzero valid lifetime.

The measured client array has two entries. The candidate explicitly guards later-entry reads by absence of a first match and requires writable storage only for the selected entry. No whole-context initialization, interface validity or blanket separation is added. Source address aliases are retained. The no-write allbusy path can use a readonly context. Contracts for other compile-time list sizes are outside this fixed profile.

RemoveAddr visits every active matching entry, calls the real IPv6 removal helper and only then clears that client entry's valid lifetime. Allinactive avoids addr/interface reads. The candidate gives a finite frame and conditional termination/exits only to no-match paths. Matching paths retain actual helper/callback/alias and later-read obligations. The pointed interface is not made valid by a field-read requirement: the admitted NULL-interface control demonstrates this candidate-domain hole. It is not a valid-public-input defect or a rejected-precondition success. Initializing both lifetime fields is conservative if an earlier helper exits before reading the second.

## Evidence

5 stable inner/SDK captures, each with 751 installed files and 32,376 SDK files. Original diagnostic baseline15s has noSDKfingerprint. There are 17 complete nonempty WP exports and 5 incomplete attempts, 6/6 Eva completions, 102 actual argv and 23 literal seven-column CSVs/42166 rows. Exact goal/behavior/function/property identities, unproved obligations and complete warnings are retained in the result.

| Phase / schedule | Valid / exported |
|---|---|
| proof-01/dhcpv6ClientAddAddr-original | 38/55 |
| proof-01/dhcpv6ClientRemoveAddr-original | 10/28 |
| proof-01/dhcpv6ClientAddAddr-scoped | No successful nonempty export |
| proof-01/dhcpv6ClientRemoveAddr-scoped | 28/49 |
| proof-01/helper-remove | 25/37 |
| proof-01/helper-set | No successful nonempty export |
| proof-01/helper-nic | 61/61 |
| proof-01/helper-getter | 24/36 |
| proof-01/false-target | No successful nonempty export |
| proof-01/missing | 23/43 |
| proof-01/proofAddFirst-modular | 16/17 |
| proof-01/proofAddFree-modular | 17/19 |
| proof-01/proofAddFull-modular | 18/21 |
| proof-01/proofRemoveEmpty-modular | 11/16 |
| proof-01/proofRemoveMatch-modular | No successful nonempty export |
| proof-01/proofIaPair-modular | 13/27 |
| proof-01/proofAddFirst-combined | 52/65 |
| proof-01/proofAddFree-combined | 76/97 |
| proof-01/proofAddFull-combined | 71/91 |
| proof-01/proofRemoveEmpty-combined | 42/45 |
| proof-01/proofRemoveMatch-combined | No successful nonempty export |
| proof-01/proofIaPair-combined | 110/132 |

Eva cannot evaluate the local memcmp specification's logical result. In the first-match sparse Add fixture it consequently explores the later entry and stops on uninitialized validLifetime, although that entry is unread by the actual matching execution. This remains a model/context limitation; later Dead properties are not caller coverage. No initialization of the unused entry was added. Selected-entry From clauses and caller assertions are reported independently, including Unknown outcomes. Combined schedules are context evidence with all helper and model qualifications, never independent closure.

Typed union/Hoare unsoundness, skipped checks and NIC merged contracts qualify affected counts. The actual memcmp valid_read_or_empty/object-pointer/initialization specification and logical equality axiom remain external model assumptions. Both target false-post controls and missing-requirement fixtures remain separately classified; unproved controls do not establish full model consistency.

## Native and callers

Both views use actual source bodies and libc, with only disclosed target entry counters. Both completed positive runs observed 21,681 Add entries, 36,881 Remove entries, 168 actual IA-parser calls, two readonly cases and 213,266 checks per view; exact statuses, symbols and actual libc linkage are verified in the result. Add tests first-match/free/full combinations, parameter extremes and source aliases. Remove tests active/inactive/duplicate matches, permanent and mutable interface entries, and sources in either client entry or the interface address that the helper may clear. The reference explicitly follows the live source reads. Full byte frames use initialized object patterns and do not replace sparse formal evidence.

Actual ParseIaAddrOption retains length, lifetime-order and status checks before dispatch. Invalid lengths and preferred>valid return without target calls; ordinary successful Add/Remove paths and packet/context/interface frames remain finite fixtures. Normal clearing uses the real IPv6 SetAddr, ChangeAddrState, NIC and endian/getter bodies; positive fixtures use a NULL NIC driver and the captured disabled-mDNS profile. The multicast control reaches a named abort-only backend after actual helper execution, not a successful network provider.

NULL/short input, NULL context and readonly selected-output controls are outside the relevant candidate requirements. Matched NULL-interface removal is admitted and unsafe under this incomplete candidate. False selection uses a valid call with a deliberately incorrect oracle. Actual first fault/frame, source hash/line, access width/region where available and sanitizer versus abort distinctions are bound separately; no expected geometry is substituted for raw evidence.

## Provenance and limits

The archive contains complete C/H copies and annotation-only patches, four exact target contract boundaries, inherited public/private/definition differences, 78 body comparisons and 26 whole-source preprocessing comparisons. The latter uses a string/comment-aware tokenizer and records raw byte equality separately. Original helper bodies, statement annotations, volatile clock and global constants remain unchanged; no success or initialization bridge is supplied.

Initial setup retained two missing multicast declaration strict failures and two multi-assert-comment parse failures. Fresh corrected copies add the original multicast header/source prefix constant and split fixture comments only. The first correction generator failed on an incorrect single-include expectation, with its partial output preserved; a fresh generator checks the actual two includes and passes. No substantive proof/native retry or refinement occurred. The optional first-interface-cell Remove refinement was drafted but never generated or executed: excluding one pointer hole while retaining deeper helper requirements would not establish a general safe domain. Its untouched drafts and decision record remain archived. All 24 prior packages remain immutable; first 31 policy and 15 feature tests run only after captures close.

Read the machine result for precise scope, remaining goals, warning matrix, controls and From rows. The portable read-only validator uses explicit fresh baseline/phase/SDK paths and allows solver-result variance without changing schedule identities. Fixed limits remain120s wall,1s prover,one analyzer/prover. Main integration and acceptance are separate; no new confirmed production defect is asserted.
