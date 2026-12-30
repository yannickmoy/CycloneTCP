# DNS cache deletion handoff

Functional guarded DNS cache deletion with actual all-match UDP callback unregister. Original C-only canonical contracts and helper/model/caller boundaries preserved. No new positive interface/body change; rejected loop-only hypothesis retained.

Reviewed, accepted and certified are false.
Result `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/result-dns-delete-entry.json` SHA256 `97173c09d0226026fca72a0f3cd9d12e87104cdde50092ad5733ea3103c4b9ec`.
Empty annotation patch SHA256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

| Final phase / schedule | Completed | Valid / goals | RTE valid / goals |
|---|---:|---:|---:|
| independent/helper-full | True | 61/64 | 21/23 |
| independent/helper-false | True | 61/65 | 21/23 |
| independent/helper-missinginit | True | 58/64 | 18/23 |
| independent/target-full | True | 36/36 | 11/11 |
| independent/target-false | True | 36/37 | 11/11 |
| independent/target-missingread | True | 29/36 | 7/11 |
| independent/target-missinginit | True | 29/36 | 8/11 |
| independent/caller-full-dnsCreateEntry | True | 11/40 | 9/21 |
| independent/caller-requires-dnsCreateEntry | True | 0/17 | 0/0 |
| independent/caller-full-dnsFlushCache | True | 11/33 | 5/16 |
| independent/caller-requires-dnsFlushCache | True | 4/15 | 0/0 |
| independent/caller-full-dnsTick | False | incomplete/empty; announced 120 | not established |
| independent/caller-requires-dnsTick | True | 13/29 | 0/0 |
| independent/fixture-deletePassive | True | 18/18 | 0/0 |
| independent/fixture-deleteEmpty | True | 5/23 | 3/4 |
| independent/fixture-deleteEmbedded | True | 12/24 | 3/5 |
| independent/fixture-unregisterMatch | True | 5/16 | 3/5 |
| combined/combined-scoped-unregisterNull | True | 10/10 | 0/0 |
| combined/combined-scoped-unregisterEmpty | True | 14/15 | 0/0 |
| combined/combined-scoped-unregisterMatch | True | 24/28 | 0/0 |
| combined/combined-scoped-deleteNull | True | 33/33 | 0/0 |
| combined/combined-scoped-deletePassive | True | 33/33 | 0/0 |
| combined/combined-scoped-deleteZeroPort | True | 33/33 | 0/0 |
| combined/combined-scoped-deleteNullInterface | True | 22/22 | 0/0 |
| combined/combined-scoped-deleteEmpty | True | 26/27 | 0/0 |
| combined/combined-scoped-deleteDuplicates | True | 36/38 | 0/0 |
| combined/combined-scoped-deleteReadonly | True | 26/26 | 0/0 |
| combined/combined-scoped-deleteEmbedded | True | 42/46 | 0/0 |

Finite From statuses below use each context’s Eva export once; helper requirements and nonterminating/pruned outcomes qualify them.

- independent-Eva/eva-scoped-deleteNull: `{}`; nonvalid preconditions 7; nonterminating text False.
- independent-Eva/eva-scoped-deletePassive: `{'dnsDeleteEntry': {'Valid': 2}}`; nonvalid preconditions 7; nonterminating text False.
- independent-Eva/eva-scoped-deleteArbitraryPassive: `{'dnsDeleteEntry': {'Valid': 2}}`; nonvalid preconditions 7; nonterminating text False.
- independent-Eva/eva-scoped-deleteZeroPort: `{'dnsDeleteEntry': {'Valid': 2}}`; nonvalid preconditions 7; nonterminating text False.
- independent-Eva/eva-scoped-deleteNullInterface: `{'dnsDeleteEntry': {'Valid': 2}, 'udpUnregisterRxCallback': {'Valid': 1}}`; nonvalid preconditions 0; nonterminating text False.
- independent-Eva/eva-scoped-deleteMissingState: `{'dnsDeleteEntry': {'Dead': 5}}`; nonvalid preconditions 9; nonterminating text True.
- independent-Eva/eva-scoped-deleteMissingPort: `{'dnsDeleteEntry': {'Dead': 5}}`; nonvalid preconditions 9; nonterminating text True.
- independent-Eva/eva-scoped-deleteMissingInterface: `{'dnsDeleteEntry': {'Dead': 5}}`; nonvalid preconditions 9; nonterminating text True.
- independent-Eva/eva-scoped-unregisterNull: `{'udpUnregisterRxCallback': {'Valid': 1}}`; nonvalid preconditions 0; nonterminating text False.
- independent-Eva/eva-scoped-deleteEmpty: `{'dnsDeleteEntry': {'Valid': 3}, 'udpUnregisterRxCallback': {'Valid': 2}}`; nonvalid preconditions 0; nonterminating text False.
- independent-Eva/eva-scoped-deleteMatch: `{'dnsDeleteEntry': {'Valid': 3}, 'udpUnregisterRxCallback': {'Valid': 2}}`; nonvalid preconditions 8; nonterminating text False.
- independent-Eva/eva-scoped-deleteDuplicates: `{'dnsDeleteEntry': {'Valid': 3}, 'udpUnregisterRxCallback': {'Valid': 2}}`; nonvalid preconditions 0; nonterminating text False.
- independent-Eva/eva-scoped-deleteMissPort: `{'dnsDeleteEntry': {'Valid': 3}, 'udpUnregisterRxCallback': {'Valid': 2}}`; nonvalid preconditions 8; nonterminating text False.
- independent-Eva/eva-scoped-deleteMissInterface: `{'dnsDeleteEntry': {'Valid': 3}, 'udpUnregisterRxCallback': {'Valid': 2}}`; nonvalid preconditions 8; nonterminating text False.
- independent-Eva/eva-scoped-deleteMissingSlotPort: `{'dnsDeleteEntry': {'Dead': 5}}`; nonvalid preconditions 9; nonterminating text True.
- independent-Eva/eva-scoped-deleteMissingSlotInterface: `{'dnsDeleteEntry': {'Dead': 5}}`; nonvalid preconditions 11; nonterminating text True.
- independent-Eva/eva-scoped-deleteMissingCallbacks: `{'dnsDeleteEntry': {'Dead': 5}}`; nonvalid preconditions 9; nonterminating text True.
- independent-Eva/eva-scoped-deleteReadonly: `{'dnsDeleteEntry': {'Valid': 3}, 'udpUnregisterRxCallback': {'Valid': 2}}`; nonvalid preconditions 0; nonterminating text False.
- independent-Eva/eva-scoped-deleteEmbedded: `{'dnsDeleteEntry': {'Valid': 3}, 'udpUnregisterRxCallback': {'Valid': 2}}`; nonvalid preconditions 8; nonterminating text False.
- independent-Eva/eva-scoped-unregisterEmpty: `{'udpUnregisterRxCallback': {'Valid': 2}}`; nonvalid preconditions 0; nonterminating text False.
- independent-Eva/eva-scoped-unregisterMatch: `{'udpUnregisterRxCallback': {'Valid': 2}}`; nonvalid preconditions 4; nonterminating text False.
- independent-Eva/eva-false-deleteNull: `{}`; nonvalid preconditions 7; nonterminating text True.
- independent-Eva/eva-false-deletePassive: `{'dnsDeleteEntry': {'Valid': 2}}`; nonvalid preconditions 7; nonterminating text True.
- independent-Eva/eva-false-deleteMatch: `{'dnsDeleteEntry': {'Valid': 3}, 'udpUnregisterRxCallback': {'Valid': 2}}`; nonvalid preconditions 8; nonterminating text True.
- independent-Eva/eva-missinginit-deleteMissingState: `{'dnsDeleteEntry': {'Dead': 5}}`; nonvalid preconditions 15; nonterminating text True.
- independent-Eva/eva-missinginit-deleteMissingPort: `{'dnsDeleteEntry': {'Dead': 5}}`; nonvalid preconditions 15; nonterminating text True.
- independent-Eva/eva-missinginit-deleteMissingInterface: `{'dnsDeleteEntry': {'Dead': 5}}`; nonvalid preconditions 15; nonterminating text True.
- independent-Eva/eva-helperfalse-unregisterNull: `{'udpUnregisterRxCallback': {'Valid': 1}}`; nonvalid preconditions 0; nonterminating text True.
- independent-Eva/eva-helperfalse-unregisterMatch: `{'udpUnregisterRxCallback': {'Valid': 2}}`; nonvalid preconditions 4; nonterminating text True.
- independent-Eva/eva-helpermissinginit-deleteMissingSlotPort: `{'dnsDeleteEntry': {'Dead': 5}}`; nonvalid preconditions 5; nonterminating text True.
- independent-Eva/eva-helpermissinginit-deleteMissingSlotInterface: `{'dnsDeleteEntry': {'Dead': 5}}`; nonvalid preconditions 7; nonterminating text True.
- independent-Eva/eva-helpermissinginit-deleteMissingCallbacks: `{'dnsDeleteEntry': {'Dead': 5}}`; nonvalid preconditions 5; nonterminating text True.
- combined-Eva/combined-scoped-unregisterNull: `{'udpUnregisterRxCallback': {'Valid': 1}}`; nonvalid preconditions 0; nonterminating text False.
- combined-Eva/combined-scoped-unregisterEmpty: `{'udpUnregisterRxCallback': {'Valid': 2}}`; nonvalid preconditions 0; nonterminating text False.
- combined-Eva/combined-scoped-unregisterMatch: `{'udpUnregisterRxCallback': {'Valid': 2}}`; nonvalid preconditions 4; nonterminating text False.
- combined-Eva/combined-scoped-deleteNull: `{}`; nonvalid preconditions 7; nonterminating text False.
- combined-Eva/combined-scoped-deletePassive: `{'dnsDeleteEntry': {'Valid': 2}}`; nonvalid preconditions 7; nonterminating text False.
- combined-Eva/combined-scoped-deleteZeroPort: `{'dnsDeleteEntry': {'Valid': 2}}`; nonvalid preconditions 7; nonterminating text False.
- combined-Eva/combined-scoped-deleteNullInterface: `{'dnsDeleteEntry': {'Valid': 2}, 'udpUnregisterRxCallback': {'Valid': 1}}`; nonvalid preconditions 0; nonterminating text False.
- combined-Eva/combined-scoped-deleteEmpty: `{'dnsDeleteEntry': {'Valid': 3}, 'udpUnregisterRxCallback': {'Valid': 2}}`; nonvalid preconditions 0; nonterminating text False.
- combined-Eva/combined-scoped-deleteDuplicates: `{'dnsDeleteEntry': {'Valid': 3}, 'udpUnregisterRxCallback': {'Valid': 2}}`; nonvalid preconditions 0; nonterminating text False.
- combined-Eva/combined-scoped-deleteReadonly: `{'dnsDeleteEntry': {'Valid': 3}, 'udpUnregisterRxCallback': {'Valid': 2}}`; nonvalid preconditions 0; nonterminating text False.
- combined-Eva/combined-scoped-deleteEmbedded: `{'dnsDeleteEntry': {'Valid': 3}, 'udpUnregisterRxCallback': {'Valid': 2}}`; nonvalid preconditions 8; nonterminating text False.

Completed combined goals are split by function in the audit. Overlap with other schedules is recorded and never summed into a certificate.
Observed native positive runs: `{'positive/original-plain': {'stdout': 'MATRIX131520 READONLY1 UNUSED4 CALLBACKS0\nGEOMETRY entry168 state0 refCount4 context20432 callbacks18056 callback16 pointer8\n', 'sha256': 'dde9febb79e84ccfa0266c4dbc54baf713202990191b70e50b74ae486283451f'}, 'positive/original-sanitized': {'stdout': 'MATRIX131520 READONLY1 UNUSED4 CALLBACKS0\nGEOMETRY entry168 state0 refCount4 context20432 callbacks18056 callback16 pointer8\n', 'sha256': 'dde9febb79e84ccfa0266c4dbc54baf713202990191b70e50b74ae486283451f'}, 'positive/scoped-plain': {'stdout': 'MATRIX131520 READONLY1 UNUSED4 CALLBACKS0\nGEOMETRY entry168 state0 refCount4 context20432 callbacks18056 callback16 pointer8\n', 'sha256': 'dde9febb79e84ccfa0266c4dbc54baf713202990191b70e50b74ae486283451f'}, 'positive/scoped-sanitized': {'stdout': 'MATRIX131520 READONLY1 UNUSED4 CALLBACKS0\nGEOMETRY entry168 state0 refCount4 context20432 callbacks18056 callback16 pointer8\n', 'sha256': 'dde9febb79e84ccfa0266c4dbc54baf713202990191b70e50b74ae486283451f'}}`;22 abort controls. Source-bound fault categories/geometry are in the native audit.
Policy31 and feature15 tests passed with separate contemporaneous captures. Counts: `{'assets': 3187, 'raw': 3059, 'input_manifests': 29, 'closed_manifests': 29, 'reports': 37, 'prior_verified': 121362}`.

# DNS cache deletion: final source-bound scope

The primary is `dns/dns_cache.c:dnsDeleteEntry:1`. `core/udp.c:udpUnregisterRxCallback:1` is an actual-body support function, outside the primary denominator. The positive final source, public headers and pre-existing detailed C contracts are unchanged. The annotation patch is therefore empty. No production defect or implementation repair is asserted in this batch.

Delete checks NULL before any read. It reads state first, port only in IN_PROGRESS, and interface only when the port is nonzero. It ignores unregister's return and subsequently clears state and refCount, including permanent/referenced entries. It does not free storage, read the clock, log, or invoke a callback. Unregister accepts NULL interface as ERROR_INVALID_PARAMETER, otherwise caches netContext, scans all20 callback slots and clears every matching callback. It reads port only after nonNULL callback and interface only after matching port. No per-slot whole-object initialization or blanket separation was introduced; real embedded cache/table cases remain in the native fixtures. Exotic overlap and pointer-value model obligations remain visible rather than being assumed away.

The detailed target/helper contracts live in C definitions. Public H provides bare declarations. Private complete-type-visible current/stale/dropped declaration tests and exact normalized declaration/definition consumption checks validate private harness behavior, not shared central publication or public matched-C/H closure. Existing canonical source is the positive authority. The central publication/status adapter is unavailable in this lane; the coordinator publication request lists affected consumers and unresolved support. The generated callee-contracts.c is retained and contains seven OTHER support interfaces, not replacement definitions of Delete/unregister. Three strategy units are omitted explicitly. Actual no-RTOS source is selected. DNS/mDNS/LLMNR/NBNS client paths and IPv4/IPv6 are enabled; table size20/cache size8. UDP_TRACE_LEVEL is0; DNS_TRACE_LEVEL is absent, not an explicit0 definition.

Initial actual helper WP and six fresh Eva→WP contexts preceded the one checked loop experiment. It added three preservation invariants without changing input domains, function clauses, helpers, models or executable tokens. Of six new establishment/preservation goals, five passed; context-link preservation remained open. The old retained-prefix proof then depended on that open invariant. The predeclared adoption criterion failed, so final runs return to unchanged original loop annotations. Both versions and their exact schedules are historical/current separate; no best-of count combines them. The original two pointer-value guards involve valid_function/object_pointer; no extra requirements were added merely to close those guards.

Final independent WP includes full target/helper, false-post/missing-read/missing-initialization controls, actual Create/Flush/Tick bodies and selected caller requirements. Their generated helper/declaration cuts, clock/libc and missing-body dependencies remain assumptions rather than accepted closure. The four external Resolve families are affected consumers but are not selected actual bodies in this package. Final actual-body Eva/From preserves all21 sparse/NULL/duplicate/nonmatching/readonly/embedded contexts and negative initialization contexts. Final fresh Eva→WP is a separate eleven-context pass with no saved-state reuse, inlining or successful provider. Explicit target safety, helper closure, caller cuts, From, termination, frames and zero-RTE schedules are separate scopes. Empty, missing, failed, Unknown, Invalid/unreachable and Dead evidence is nonpositive. Finite path survival and native success never replace universal domain obligations.

Native original/scoped sources are byte/preprocessing identical. Actual Delete/unregister and no-RTOS compilation use strict warnings, with no exception, wrapper, provider or excluded backend. The fixture has exact type checks and a callback counter; unregister must not invoke it. Four matrices compare complete byte frames to an independent oracle over every16-bit port, selected states, duplicate/nonmatching slots, standalone/embedded cache entries, readonly empty tables and early unused fields. Poisoned native bytes are not Eva uninitialized storage. Eleven sanitizer/assertion controls per sanitized view distinguish actual invalid-memory faults from false functional oracles. These are local captured compiler/ABI/real-libc observations, not portable effective-type/provenance or ordinary caller/network reachability proofs. Actual-M dependencies cover consumed headers, not an exhaustive SDK or runtime library identity.

The portable validator accepts explicit phase/baseline/assets/headers/views paths, regenerates exact command plans without running analysis, checks full seven-field literal TSV bytes and duplicate multiplicity, exact nonempty successful goal schemas and identities, merged contracts, native commands and before/after source/model/header inputs. Genuine solver/combined-export variance is recorded. Failed or interrupted reports retain their raw bytes and diagnostic parse status. No historical results substitute for a fresh run. Policy31 and feature15 tests have their own contemporaneous input captures and are separate from target proofs. Reviewed, accepted and certified remain false; function validation sets remain empty while helper/model/caller closure is open.

WP reports skipped unaligned-pointer guards and invalid function-pointer-call guards. The helper also reports `valid_function not yet implemented`, with the callback pointer-value goal marked Degenerated and the retained-prefix/object-pointer goals marked Stronger in console diagnostics. No callback is invoked by this primary/helper; unsupported guard coverage is nevertheless not converted into validation. Contract-merging messages for unrelated initializers/endian/generated support declarations remain in raw/structured logs; target/helper actual normalized clauses were checked separately. Helper console totals additionally include Terminating/Unreachable entries beyond the exported JSON schedule; these are not silently added to the strict goal denominator.

False-post efficacy is decided from the exact named post/source row, its own emitted invalid alarm, positive non-bottom values in the target’s own end block and the absence of an earlier invalid diagnostic. A caller becoming nonterminating after the deliberately false post does not erase the target’s already reached exit. Empty void target blocks remain conservatively nonpositive; Unknown helper requirements still qualify the finite context.

Combined selection can include an unexecuted helper: for example a NULL Delete context still schedules residual UDP-helper properties although that helper is not called. Reports split results by function and retain each function’s own final-state block/presence. Passing residual goals for an unobserved body is not actual helper execution or independent helper closure.

Observed native geometry is entry168/state0/refCount4/context20432/callback-table18056/callback-member16/pointer8. Mode1 is READ4 starting at offset0 of a1-byte allocation, straddling its boundary by3bytes; the separately printed first poisoned byte is offset1. Mode2 is READ4 at offset0 in the freed168-byte entry. Mode6 is READ8 at offset18072 (18056+16) in the freed20432-byte context. Modes3/11 are readonly-member WRITE SEGVs without reported width, matched to actual nm symbol addresses and member offsets. Mode4 is the misaligned-address1/required8-byte-alignment member access; mode5 is NULL-context member access while forming the table-entry pointer. Modes7–10 abort at their exact false assertions. Both source views have identical executable source and statements; each raw diagnostic/source/hash remains separately bound.


Replay drivers accept explicit baseline/assets/views/header/preflight/output paths; validation has explicit paths and permits genuine solver/export variance. Full argv, four-field goal keys, seven-field literal properties, raw hashes and all earlier failures are retained. The next two source-only preparations are ntpGetParamName and dnsFlushCache, subject to fresh queue/lease dedup.
