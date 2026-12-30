# DNS cache flush handoff

Guarded C-only Flush candidate with actual Delete/unregister C contracts/bodies. One partial loop/termination refinement; open invariants/frame/callee obligations. No full safety/termination, central API or ordinary caller closure.

Reviewed, accepted and certified are false.
Result `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/result-dns-flush-cache.json` SHA256 `5c00d1f46dade1401f08466e71984144cee3f4415461e253075b2271bf8b7185`.
Annotation patch SHA256 `4761383673a86e37e0a4cc167321bfd91c323e6ee492e185966618b26e458d93`.

| Final phase / schedule | Completed | Valid / goals | RTE valid / goals |
|---|---:|---:|---:|
| independent/helper-unregister | True | 61/64 | 21/23 |
| independent/helper-delete | True | 36/36 | 11/11 |
| independent/helper-false | True | 61/65 | 21/23 |
| independent/target-original | True | 11/33 | 5/16 |
| independent/target-full | True | 67/74 | 17/17 |
| independent/target-posts | True | 2/2 | 0/0 |
| independent/target-frames | True | 9/10 | 0/0 |
| independent/target-calls | True | 14/15 | 0/0 |
| independent/target-rte | True | 17/17 | 17/17 |
| independent/target-loop | True | 24/29 | 0/0 |
| independent/target-false | True | 67/75 | 17/17 |
| independent/target-missingstate | True | 65/74 | 17/17 |
| independent/target-missinginterface | True | 68/74 | 17/17 |
| independent/target-missingport | True | 64/74 | 17/17 |
| independent/target-missingcallbacks | True | 64/74 | 17/17 |
| independent/caller-full-original | False | incomplete/empty; announced 65 | not established |
| independent/caller-requires-original | False | incomplete/empty; announced  | not established |
| independent/caller-full-scoped | False | incomplete/empty; announced 88 | not established |
| independent/caller-requires-scoped | True | 2/23 | 0/0 |
| independent/fixture-flushEmpty | True | 25/26 | 0/0 |
| independent/fixture-flushPassive | True | 26/26 | 0/0 |
| independent/fixture-flushDuplicates | True | 13/28 | 0/0 |
| combined/combined-scoped-unregisterEmpty | True | 14/14 | 0/0 |
| combined/combined-scoped-unregisterMatch | True | 26/27 | 0/0 |
| combined/combined-scoped-deletePassive | True | 33/33 | 0/0 |
| combined/combined-scoped-flushEmpty | True | 50/51 | 0/0 |
| combined/combined-scoped-flushForeign | True | 50/51 | 0/0 |
| combined/combined-scoped-flushPassive | True | 60/63 | 0/0 |
| combined/combined-scoped-flushPermanent | True | 52/53 | 0/0 |
| combined/combined-scoped-flushZeroPort | True | 71/77 | 0/0 |
| combined/combined-scoped-flushActiveEmpty | True | 57/68 | 0/0 |
| combined/combined-scoped-flushDuplicates | False | incomplete/empty; announced 87 | not established |
| combined/combined-scoped-flushMissPort | True | 70/83 | 0/0 |
| combined/combined-scoped-flushMissInterface | True | 71/83 | 0/0 |
| combined/combined-scoped-flushReadonlyCache | True | 50/51 | 0/0 |
| combined/combined-scoped-flushReadonlyInterface | False | incomplete/empty; announced 63 | not established |
| combined/combined-scoped-flushEmbedded | True | 52/55 | 1/4 |

Finite From statuses below use each context’s Eva export once; helper requirements and nonterminating/pruned outcomes qualify them.

- independent-Eva/eva-scoped-flushEmpty: `{'dnsFlushCache': {'Valid': 3}}`; nonvalid preconditions 22; nonterminating text False.
- independent-Eva/eva-scoped-flushForeign: `{'dnsFlushCache': {'Valid': 3}}`; nonvalid preconditions 22; nonterminating text False.
- independent-Eva/eva-scoped-flushPassive: `{'dnsDeleteEntry': {'Valid': 2}, 'dnsFlushCache': {'Valid': 3}}`; nonvalid preconditions 11; nonterminating text False.
- independent-Eva/eva-scoped-flushArbitraryPassive: `{'dnsDeleteEntry': {'Valid': 2}, 'dnsFlushCache': {'Valid': 3}}`; nonvalid preconditions 31; nonterminating text False.
- independent-Eva/eva-scoped-flushPermanent: `{'dnsDeleteEntry': {'Valid': 2}, 'dnsFlushCache': {'Valid': 3}}`; nonvalid preconditions 7; nonterminating text False.
- independent-Eva/eva-scoped-flushZeroPort: `{'dnsDeleteEntry': {'Valid': 2}, 'dnsFlushCache': {'Valid': 3}}`; nonvalid preconditions 31; nonterminating text False.
- independent-Eva/eva-scoped-flushActiveEmpty: `{'dnsDeleteEntry': {'Valid': 3}, 'dnsFlushCache': {'Valid': 3}, 'udpUnregisterRxCallback': {'Valid': 2}}`; nonvalid preconditions 24; nonterminating text False.
- independent-Eva/eva-scoped-flushDuplicates: `{'dnsDeleteEntry': {'Valid': 3}, 'dnsFlushCache': {'Valid': 3}, 'udpUnregisterRxCallback': {'Valid': 2}}`; nonvalid preconditions 32; nonterminating text False.
- independent-Eva/eva-scoped-flushMissPort: `{'dnsDeleteEntry': {'Valid': 3}, 'dnsFlushCache': {'Valid': 3}, 'udpUnregisterRxCallback': {'Valid': 2}}`; nonvalid preconditions 32; nonterminating text False.
- independent-Eva/eva-scoped-flushMissInterface: `{'dnsDeleteEntry': {'Valid': 3}, 'dnsFlushCache': {'Valid': 3}, 'udpUnregisterRxCallback': {'Valid': 2}}`; nonvalid preconditions 32; nonterminating text False.
- independent-Eva/eva-scoped-flushReadonlyCache: `{'dnsFlushCache': {'Valid': 3}}`; nonvalid preconditions 22; nonterminating text False.
- independent-Eva/eva-scoped-flushReadonlyInterface: `{'dnsDeleteEntry': {'Valid': 2}, 'dnsFlushCache': {'Valid': 3}}`; nonvalid preconditions 11; nonterminating text False.
- independent-Eva/eva-scoped-flushEmbedded: `{}`; nonvalid preconditions 45; nonterminating text True.
- independent-Eva/eva-scoped-flushNull: `{'dnsFlushCache': {'Dead': 3}}`; nonvalid preconditions 24; nonterminating text True.
- independent-Eva/eva-scoped-flushMissingState: `{'dnsFlushCache': {'Dead': 3}}`; nonvalid preconditions 24; nonterminating text True.
- independent-Eva/eva-scoped-flushMissingInterface: `{'dnsFlushCache': {'Dead': 3}}`; nonvalid preconditions 24; nonterminating text True.
- independent-Eva/eva-scoped-flushMissingPort: `{'dnsFlushCache': {'Dead': 3}}`; nonvalid preconditions 28; nonterminating text True.
- independent-Eva/eva-scoped-flushMissingCallbacks: `{'dnsFlushCache': {'Dead': 3}}`; nonvalid preconditions 40; nonterminating text True.
- independent-Eva/eva-scoped-unregisterEmpty: `{'udpUnregisterRxCallback': {'Valid': 2}}`; nonvalid preconditions 0; nonterminating text False.
- independent-Eva/eva-scoped-unregisterMatch: `{'udpUnregisterRxCallback': {'Valid': 2}}`; nonvalid preconditions 4; nonterminating text False.
- independent-Eva/eva-scoped-deletePassive: `{'dnsDeleteEntry': {'Valid': 2}}`; nonvalid preconditions 7; nonterminating text False.
- independent-Eva/eva-scoped-callerNull: `{}`; nonvalid preconditions 45; nonterminating text True.
- independent-Eva/eva-scoped-callerDown: `{'dnsFlushCache': {'Valid': 3}}`; nonvalid preconditions 64; nonterminating text False.
- independent-Eva/eva-false-flushEmpty: `{'dnsFlushCache': {'Valid': 3}}`; nonvalid preconditions 22; nonterminating text True.
- independent-Eva/eva-false-flushPassive: `{'dnsDeleteEntry': {'Valid': 2}, 'dnsFlushCache': {'Valid': 3}}`; nonvalid preconditions 11; nonterminating text True.
- independent-Eva/eva-false-flushActiveEmpty: `{'dnsDeleteEntry': {'Valid': 3}, 'dnsFlushCache': {'Valid': 3}, 'udpUnregisterRxCallback': {'Valid': 2}}`; nonvalid preconditions 24; nonterminating text True.
- independent-Eva/eva-missingstate-flushMissingState: `{'dnsFlushCache': {'Dead': 3}}`; nonvalid preconditions 46; nonterminating text True.
- independent-Eva/eva-missinginterface-flushMissingInterface: `{'dnsFlushCache': {'Dead': 3}}`; nonvalid preconditions 24; nonterminating text True.
- independent-Eva/eva-missingport-flushMissingPort: `{'dnsFlushCache': {'Dead': 3}}`; nonvalid preconditions 28; nonterminating text True.
- independent-Eva/eva-missingcallbacks-flushMissingCallbacks: `{'dnsFlushCache': {'Dead': 3}}`; nonvalid preconditions 40; nonterminating text True.
- independent-Eva/eva-helperfalse-unregisterMatch: `{'udpUnregisterRxCallback': {'Valid': 2}}`; nonvalid preconditions 4; nonterminating text True.
- combined-Eva/combined-scoped-unregisterEmpty: `{'udpUnregisterRxCallback': {'Valid': 2}}`; nonvalid preconditions 0; nonterminating text False.
- combined-Eva/combined-scoped-unregisterMatch: `{'udpUnregisterRxCallback': {'Valid': 2}}`; nonvalid preconditions 4; nonterminating text False.
- combined-Eva/combined-scoped-deletePassive: `{'dnsDeleteEntry': {'Valid': 2}}`; nonvalid preconditions 7; nonterminating text False.
- combined-Eva/combined-scoped-flushEmpty: `{'dnsFlushCache': {'Valid': 3}}`; nonvalid preconditions 22; nonterminating text False.
- combined-Eva/combined-scoped-flushForeign: `{'dnsFlushCache': {'Valid': 3}}`; nonvalid preconditions 22; nonterminating text False.
- combined-Eva/combined-scoped-flushPassive: `{'dnsDeleteEntry': {'Valid': 2}, 'dnsFlushCache': {'Valid': 3}}`; nonvalid preconditions 11; nonterminating text False.
- combined-Eva/combined-scoped-flushPermanent: `{'dnsDeleteEntry': {'Valid': 2}, 'dnsFlushCache': {'Valid': 3}}`; nonvalid preconditions 7; nonterminating text False.
- combined-Eva/combined-scoped-flushZeroPort: `{'dnsDeleteEntry': {'Valid': 2}, 'dnsFlushCache': {'Valid': 3}}`; nonvalid preconditions 31; nonterminating text False.
- combined-Eva/combined-scoped-flushActiveEmpty: `{'dnsDeleteEntry': {'Valid': 3}, 'dnsFlushCache': {'Valid': 3}, 'udpUnregisterRxCallback': {'Valid': 2}}`; nonvalid preconditions 24; nonterminating text False.
- combined-Eva/combined-scoped-flushDuplicates: `{'dnsDeleteEntry': {'Valid': 3}, 'dnsFlushCache': {'Valid': 3}, 'udpUnregisterRxCallback': {'Valid': 2}}`; nonvalid preconditions 32; nonterminating text False.
- combined-Eva/combined-scoped-flushMissPort: `{'dnsDeleteEntry': {'Valid': 3}, 'dnsFlushCache': {'Valid': 3}, 'udpUnregisterRxCallback': {'Valid': 2}}`; nonvalid preconditions 32; nonterminating text False.
- combined-Eva/combined-scoped-flushMissInterface: `{'dnsDeleteEntry': {'Valid': 3}, 'dnsFlushCache': {'Valid': 3}, 'udpUnregisterRxCallback': {'Valid': 2}}`; nonvalid preconditions 32; nonterminating text False.
- combined-Eva/combined-scoped-flushReadonlyCache: `{'dnsFlushCache': {'Valid': 3}}`; nonvalid preconditions 22; nonterminating text False.
- combined-Eva/combined-scoped-flushReadonlyInterface: `{'dnsDeleteEntry': {'Valid': 2}, 'dnsFlushCache': {'Valid': 3}}`; nonvalid preconditions 11; nonterminating text False.
- combined-Eva/combined-scoped-flushEmbedded: `{}`; nonvalid preconditions 45; nonterminating text True.

Completed combined goals are split by function in the audit. Overlap with other schedules is recorded and never summed into a certificate.
Observed native positive runs: `{'positive/original-plain': {'stdout': 'MATRIX43008 READONLY2 UNUSED2 CALLBACKS0\nGEOMETRY entry168 state0 refCount4 context20432 cache18704 callbacks18056 callback16 interface7720 netContext0 pointer8\nPAIR context0 interface20432 total28152\n', 'sha256': 'a5d7486928d1f86bac98c375a898f1c8392996377d36b3ac22d49dc46c2841f5'}, 'positive/original-sanitized': {'stdout': 'MATRIX43008 READONLY2 UNUSED2 CALLBACKS0\nGEOMETRY entry168 state0 refCount4 context20432 cache18704 callbacks18056 callback16 interface7720 netContext0 pointer8\nPAIR context0 interface20432 total28152\n', 'sha256': 'a5d7486928d1f86bac98c375a898f1c8392996377d36b3ac22d49dc46c2841f5'}, 'positive/scoped-plain': {'stdout': 'MATRIX43008 READONLY2 UNUSED2 CALLBACKS0\nGEOMETRY entry168 state0 refCount4 context20432 cache18704 callbacks18056 callback16 interface7720 netContext0 pointer8\nPAIR context0 interface20432 total28152\n', 'sha256': 'a5d7486928d1f86bac98c375a898f1c8392996377d36b3ac22d49dc46c2841f5'}, 'positive/scoped-sanitized': {'stdout': 'MATRIX43008 READONLY2 UNUSED2 CALLBACKS0\nGEOMETRY entry168 state0 refCount4 context20432 cache18704 callbacks18056 callback16 interface7720 netContext0 pointer8\nPAIR context0 interface20432 total28152\n', 'sha256': 'a5d7486928d1f86bac98c375a898f1c8392996377d36b3ac22d49dc46c2841f5'}}`;22 abort controls. Source-bound fault categories/geometry are in the native audit.
Policy31 and feature15 tests passed with separate contemporaneous captures. Counts: `{'assets': 6437, 'raw': 6189, 'input_manifests': 34, 'closed_manifests': 34, 'reports': 52, 'prior_verified': 127016}`.

Current selected identity is dns/dns_cache.c:dnsFlushCache:1, on the captured dirty repaired snapshot. Support identities are actual dnsDeleteEntry and udpUnregisterRxCallback; they are not added to the primary denominator. The ordinary source caller is core/net_misc.c:netProcessLinkChange, whose preceding clock/IPv4/IPv6 operations and later callback dispatch remain separate boundaries. No ordinary caller native execution is claimed.

Flush reads interface->netContext first and caches it. It reads every cache state, reads interface only for non-NONE entries, and calls actual Delete for every matching entry, including permanent, referenced and arbitrary non-NONE states. Delete reads port only for IN_PROGRESS, unregisters only when port is nonzero, ignores that status, then stores NONE/refCount0. UDP unregister visits all20 slots, reads port only for nonNULL callback, interface only for matching port, clears every matching callback and returns actual success/failure. It invokes no callback or scheduler/lock. Repeated cache ports can produce first success then failure, without preventing subsequent deletions. The selected profile's cache8/callback20 values are checked by preprocessing/static assertions; DNS, mDNS client, LLMNR, NBNS, IPv4 and IPv6 are enabled; mDNS responder, DNS-SD responder and RTOS are disabled. DNS/MDNS trace macros are absent, not explicit zero definitions. Ordinary caller responder/DNS-SD branches are consequently not selected.

The general candidate is C-only because the public-header include position precedes complete interface/context definitions. Original helper headers are bare declarations/comments; full helper clauses live in C. The private late-declaration test imports their exact canonical C interface after complete types into two constructed callers and rejects stale/dropped imports. This does not publish an API centrally or prove the helper. Root publication/invalidation request is separate; central canonical catalog/status adapter remains unavailable in the lane. Modular WP is the default, with actual C bodies retained for Eva/From. There are no inlined callees, saved states, generated provider replacements, Bytes runs or installed-model changes. Exactly three actual strategy units are omitted; the fresh baseline contains no generated callee-contracts.c to remove.

Entry assumptions cover the initial netContext field, each reached state/interface, and existing Delete requirements guarded by initially matched slots. No whole unused entry initialization or new separation is added. The existing active helper contracts themselves require readable interface/context objects and guarded callback metadata; these inherited requirements and their unresolved proof obligations remain explicit. Per-entry callback control and interface rereads, initially matched frame locations and post-state initialization are checked properties, not preservation assumptions. A pre-substantive generated index-capture error was found and preserved; candidate02 alpha-renames the helper callback quantifier before inserting the outer cache slot. Original draft17 requirement-count mismatch was corrected to actual15 before materialization. Initial function termination-false clauses are preserved in candidate02 evidence. The sole substantive candidate03 refinement adds13 checked loop invariants, an exact initial-match location loop frame and a variant, and changes only target C/H termination to true. Entry requirements/posts/From/exits/helpers and executable tokens remain unchanged. The adopted partial candidate has open invariant preservation, loop frame and Delete netContext initialization cuts. Valid RTE/variant/termination obligations are conditional on those open proof obligations; there is no whole-function safety/termination certification. Selected schedules overlap full, not an additive partition. Added normalized object-pointer guard gives17RTE versus16 in initial schedule; raw IDs are not equated across versions.

Native positives execute original/candidate Flush/Delete/UDP bodies. One exact-type cross-translation-unit observer delegates UDP unregister to its real body, recording actual ports/statuses; same-TU Delete is not intercepted. The observer's own global writes are instrumentation, not a proof of the production global frame. The fixture callback is a legitimate input function pointer and must remain uncalled. Expected context/interface byte images and ordered statuses form independent finite oracles. Matrix cases include all8 slot masks, seven states, three port seeds, four callback arrangements and valid enclosing context/interface aggregate versus separate globals in corrected native02; exact observed counts are reported only after runtime closure in native.json. Unused native bytes are poison-initialized, distinct from Eva's genuinely uninitialized fields. Additional readonly/sparse cases do not impose whole-object initialization on the API. Whole-object byte oracles use initialized bytes and compare padding as observed; no portable effective-type, provenance, network, concurrency or ownership theorem is inferred.

Memory controls deliberately violate field validity, writability or lifetime; they are not ordinary caller reachability claims. Undersized context reads must distinguish read-start offset from the first poisoned byte; readonly SEGV reports do not establish access width. Free/address-integer observations are captured compiler/ABI controls only. Wrong-state/refCount/callback/foreign-entry assertions are independent oracle controls. Exact observed categories, numerical geometry, first-fault source lines/hashes and direct real/wrapper symbols are recorded separately by the native audit after native closure. Real libc/ASan and actual GCC-M consumed system headers are captured, not every SDK/runtime file.

Completed WP means rc0/no timeout, a nonempty strict JSON schedule, exact announced count and unique goal/behavior plus function/property identities. Empty/missing/interrupted reports remain diagnostics, including export variance. Preserve all seven literal TSV fields, continuations and duplicate multiplicity. Finite From statuses retain invalid/Unknown helper requirements and pruned paths. Combined residual goals for uncalled helpers are not independent helper proofs. False-post efficacy requires exact named source/alarm and the target's own non-bottom final state, not the caller's exit. Literal requirement-removal selectors may leave masking helper requirements; their names do not establish effective relaxation. Independent, combined, selected frames/loops, callers, controls and native outcomes are not summed into a certificate.

Final publication requires the adopted frozen candidate03 fresh independent plus Eva-to-WP phases, actual native outcomes, captured read-only validation and31policy/15feature tests. Initial/refinement outcomes remain historical; final reports derive solely from final output paths. Full installed-share capture, resolved executables and actual consumed-header manifests bind each phase. Reviewed/accepted/certified stay false. No new production defect is asserted. Next two source-only comparator preparations remain unclaimed until current handoff and fresh queue dedup.

The frozen REQUIREMENT_CONTROL_MAP remaining-clause lists omit the unchanged object-pointer requirement for interface->netContext. Actual generated C and every analysis retained it; removed-clause lists are correct. Final validator rederives all23 positive requirements and exact control subsets from source, preserving the old map and reporting this metadata-only omission. No input/domain change or analysis rerun follows. The original ad-hoc metadata producer command is not reconstructed as captured.

No separation precondition was introduced, so there is no removed-separation control to claim. The original formal flushEmbedded fixture mistakenly indexes an uninitialized NetContext.interfaces pointer; its outputs are invalid/pruned diagnostics, not positive alias evidence. Corrected native02 alone uses two disjoint typed members of one enclosing aggregate versus separate globals; this is not overlapping-subobject or universal alias evidence. NULL, undersized, readonly-write and freed-storage controls test distinct validity/lifetime boundaries and are not relabeled separation witnesses.

Native01 built all four variants but its first plain positive exited SIGSEGV after61commands, with no completed positive outputs or controls. One separately captured existing sanitized-binary diagnosis reports fixture native.c:29 misaligned member access through0x101010101010101 (alignment8) in check, before that target invocation. NetContext.interfaces is a pointer, not an embedded array. Every formal phase retains the original erroneous flushEmbedded fixture; its 1/4RTE and surviving residual goals are not legitimate embedded-alias validation. No formal run was repeated. Native02 changes only fixture storage/oracles to an actual enclosing aggregate with disjoint typed NetContext/NetInterface members and uses new actual-M/header/strict captures. It preserves all production C/H, function contracts, observers and other controls. Formal and native fixture versions and source-bound captures are deliberately distinct.

Final reader history: validation01 closed unchanged but failed on a malformed allocation-region regex in native_audit.py. final-tools03 corrects that regex only; validation02 rereads existing evidence. Successful expectations01, selfcheck01 and portable-readiness01 are reused. No analysis or native execution was repeated. Exact original/corrected code and raw log hashes are in publication-source04/LINEAGE.json.


Replay from a source-matched CycloneTCP cwd with sibling Common/CycloneCRYPTO/CycloneSSL. The snapshot sources are checked against captured original C/H; applying candidate annotations to production first is unnecessary. Use fresh output directories and one analyzer/prover. Baseline must be freshly generated locally with the supplied selection.json/target-overrides.json (Typed, split=false, existing DnsParseSMT-named strategy, 15s diagnostics/1s prover). The historical baseline launch script also binds historical claim metadata; it is provenance, not a generic portable baseline launcher. Standard verify_codebase.py command and its fresh configuration can be supplied directly under an outer source/model freeze.

Portable materialize.py accepts --assets candidate03-assets --expected-views bundled views03 --out FRESH_VIEWS. It regenerates exact views and checks current source/token identity. The supplied loop-source01/setup.py accepts --tools tools01 --baseline FRESH_BASELINE --assets candidate03-assets --views FRESH_VIEWS --out FRESH_OUT --phase discover|headers|preflight; headers phase additionally --headers DISCOVERY, preflight --headers HEADERS. Run sequentially, closing each capture before next. These checks cover actual-M dependencies before strict/preprocessing/zero-goal analysis.

Portable reuse_materialize.py accepts --assets candidate03-assets --views FRESH_VIEWS --out FRESH_REUSE. reuse_portable.py accepts --tools tools01 --baseline FRESH_BASELINE --reuse FRESH_REUSE --preflight FRESH_PREFLIGHT --stale-contract stale-target-contract.txt --headers FRESH_HEADERS --out FRESH_OUT --phase discover|check (check also --discovery REUSE_DISCOVERY). The stale target contract is a source-bound serialized candidate02 merged contract, used only as a negative consumption comparator, not a proved provider. Fresh current helper declaration/definition and both constructed caller imports are parsed; stale and dropped imports must be rejected. This portable adapter reads the current captured UDP C. The historical producer read prior captured candidate02 UDP C with separately verified byte equality; that chronology is preserved, not rewritten.

Final replay.py accepts --tools --baseline --assets --native-assets --native-headers --native-driver --views --headers --preflight --consumption REUSE_CHECK/CONSUMPTION.json --decision DECISION.json --out FRESH_OUT --phase independent|combined. Run independent first, then combined with fresh same-process Eva/WP and no state reuse. Corrected native02-source/native.py (byte-identical driver) accepts the same source/setup arguments, using native02-assets and native02-headers rather than formal candidate03-assets/setup03-headers, plus --formal INDEPENDENT --combined COMBINED --consumption --decision --out FRESH_NATIVE. All accept --emit-plan for read-only exact argv generation. Actual drivers, not old absolute plan files, generate fresh commands.

Read-only validate.py accepts explicit --tools --baseline --assets --native-assets --native-headers --native-driver --views --headers --preflight --consumption --decision --independent --combined --native --expected --driver-dir --check-wp --out. Its expectation file is source/profile-bound; it compares source/header/config/provider hashes and exact normalized argv, independent goal inventories only when both completed, and records genuine solver/export variance. It keeps seven TSV fields, duplicate multiplicity, diagnostic exports and separate finite From/control/caller outcomes. It does not import historical solver success. Ordinary netProcessLinkChange and universal helper/model obligations remain open.

Historical history.py/seal.py intentionally verify the archived task tree and predecessor manifests; they are separate from portable fresh-output validation. Replaying a different profile/source requires a new candidate/version and fresh captures. Current result remains reviewed/accepted/certified=false.

Native01 failed fixture and the one sanitized diagnosis are historical only. For corrected native readiness, native02-source/prepare.py --tools --baseline --assets native02-assets --views --old-headers FORMAL_HEADERS --out FRESH --phase discover|check (check also --discovery) runs16actual-M then16M+8strict/preprocessing commands. Do not execute the old fixture as positive evidence. Formal flushEmbedded is deliberately retained for exact historical replay and must be classified invalid/pruned. The corrected native aggregate uses disjoint typed members, not an embedded NetInterface array in NetContext.

