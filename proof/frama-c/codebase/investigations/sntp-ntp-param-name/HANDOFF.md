# NTP parameter-name lookup handoff

Original matched C/H lookup leaf: first-match pointer identity and exact Unknown fallback, full-list validity/value initialization and guarded first-name requirements; conditional termination. No source or contract change.

Reviewed, accepted and certified are false.
Result `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/result-ntp-param-name.json` SHA256 `a28fd3f5c63802948e2566ae0c957ebdd40f47ab089452e35e49acaa9bd17bea`.
Empty annotation patch SHA256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

| Final phase / schedule | Completed | Valid / goals | RTE valid / goals |
|---|---:|---:|---:|
| independent/target-full | True | 32/32 | 11/11 |
| independent/target-false | True | 32/34 | 11/11 |
| independent/target-missingread | True | 29/32 | 8/11 |
| independent/target-missingvalue | True | 31/32 | 10/11 |
| independent/target-missingname | True | 30/32 | 9/11 |
| independent/caller-full-ntpDumpPacket | False | incomplete/empty; announced 371 | not established |
| independent/caller-requires-ntpDumpPacket | False | incomplete/empty; announced 101 | not established |
| independent/caller-full-ntpDumpExtension | True | 10/21 | 4/10 |
| independent/caller-requires-ntpDumpExtension | True | 4/9 | 0/0 |
| independent/fixture-lookupFirst | True | 6/8 | 0/1 |
| independent/fixture-lookupMiss | True | 7/8 | 0/1 |
| independent/fixture-lookupReadonly | True | 6/8 | 0/1 |
| independent/fixture-lookupNullName | True | 7/8 | 0/1 |
| combined/combined-scoped-lookupNull | True | 5/5 | 0/0 |
| combined/combined-scoped-lookupMiss | True | 5/5 | 0/0 |
| combined/combined-scoped-lookupFirst | True | 7/7 | 0/0 |
| combined/combined-scoped-lookupLast | True | 6/7 | 0/0 |
| combined/combined-scoped-lookupNullName | True | 5/5 | 0/0 |
| combined/combined-scoped-lookupOnePast | True | 5/5 | 0/0 |
| combined/combined-scoped-lookupReadonly | True | 5/5 | 0/0 |
| combined/combined-scoped-lookupAlias | True | 5/5 | 0/0 |
| combined/combined-scoped-callerPacketShort | True | 16/18 | 0/0 |
| combined/combined-scoped-callerExtensionShort | True | 16/18 | 0/0 |
| combined/combined-scoped-callerPacketHeader | True | 5/7 | 0/0 |
| combined/combined-scoped-callerExtensionKnown | True | 5/7 | 0/0 |

Finite From statuses below use each context’s Eva export once; helper requirements and nonterminating/pruned outcomes qualify them.

- independent-Eva/eva-scoped-lookupNull: `{'ntpGetParamName': {'Valid': 1}}`; nonvalid preconditions 0; nonterminating text False.
- independent-Eva/eva-scoped-lookupMiss: `{'ntpGetParamName': {'Valid': 1}}`; nonvalid preconditions 0; nonterminating text False.
- independent-Eva/eva-scoped-lookupFirst: `{'ntpGetParamName': {'Valid': 1}}`; nonvalid preconditions 4; nonterminating text False.
- independent-Eva/eva-scoped-lookupLast: `{'ntpGetParamName': {'Valid': 1}}`; nonvalid preconditions 4; nonterminating text False.
- independent-Eva/eva-scoped-lookupNullName: `{'ntpGetParamName': {'Valid': 1}}`; nonvalid preconditions 0; nonterminating text False.
- independent-Eva/eva-scoped-lookupOnePast: `{'ntpGetParamName': {'Valid': 1}}`; nonvalid preconditions 0; nonterminating text False.
- independent-Eva/eva-scoped-lookupReadonly: `{'ntpGetParamName': {'Valid': 1}}`; nonvalid preconditions 0; nonterminating text False.
- independent-Eva/eva-scoped-lookupAlias: `{'ntpGetParamName': {'Valid': 1}}`; nonvalid preconditions 0; nonterminating text False.
- independent-Eva/eva-scoped-lookupMissingValue: `{'ntpGetParamName': {'Dead': 1}}`; nonvalid preconditions 2; nonterminating text True.
- independent-Eva/eva-scoped-lookupMissingName: `{'ntpGetParamName': {'Dead': 1}}`; nonvalid preconditions 2; nonterminating text True.
- independent-Eva/eva-scoped-lookupUnusedTail: `{'ntpGetParamName': {'Dead': 1}}`; nonvalid preconditions 2; nonterminating text True.
- independent-Eva/eva-scoped-lookupMissingStorage: `{'ntpGetParamName': {'Dead': 1}}`; nonvalid preconditions 2; nonterminating text True.
- independent-Eva/eva-scoped-callerPacketShort: `{}`; nonvalid preconditions 36; nonterminating text False.
- independent-Eva/eva-scoped-callerExtensionShort: `{}`; nonvalid preconditions 9; nonterminating text False.
- independent-Eva/eva-scoped-callerPacketHeader: `{'ntpGetParamName': {'Valid': 1}}`; nonvalid preconditions 8; nonterminating text False.
- independent-Eva/eva-scoped-callerExtensionKnown: `{'ntpGetParamName': {'Valid': 1}}`; nonvalid preconditions 0; nonterminating text False.
- independent-Eva/eva-false-lookupNull: `{'ntpGetParamName': {'Valid': 1}}`; nonvalid preconditions 0; nonterminating text True.
- independent-Eva/eva-false-lookupFirst: `{'ntpGetParamName': {'Valid': 1}}`; nonvalid preconditions 4; nonterminating text True.
- independent-Eva/eva-false-lookupMiss: `{'ntpGetParamName': {'Valid': 1}}`; nonvalid preconditions 0; nonterminating text True.
- independent-Eva/eva-missingread-lookupMissingStorage: `{'ntpGetParamName': {'Dead': 1}}`; nonvalid preconditions 6; nonterminating text True.
- independent-Eva/eva-missingvalue-lookupMissingValue: `{'ntpGetParamName': {'Dead': 1}}`; nonvalid preconditions 0; nonterminating text True.
- independent-Eva/eva-missingname-lookupMissingName: `{'ntpGetParamName': {'Dead': 1}}`; nonvalid preconditions 0; nonterminating text True.
- combined-Eva/combined-scoped-lookupNull: `{'ntpGetParamName': {'Valid': 1}}`; nonvalid preconditions 0; nonterminating text False.
- combined-Eva/combined-scoped-lookupMiss: `{'ntpGetParamName': {'Valid': 1}}`; nonvalid preconditions 0; nonterminating text False.
- combined-Eva/combined-scoped-lookupFirst: `{'ntpGetParamName': {'Valid': 1}}`; nonvalid preconditions 4; nonterminating text False.
- combined-Eva/combined-scoped-lookupLast: `{'ntpGetParamName': {'Valid': 1}}`; nonvalid preconditions 4; nonterminating text False.
- combined-Eva/combined-scoped-lookupNullName: `{'ntpGetParamName': {'Valid': 1}}`; nonvalid preconditions 0; nonterminating text False.
- combined-Eva/combined-scoped-lookupOnePast: `{'ntpGetParamName': {'Valid': 1}}`; nonvalid preconditions 0; nonterminating text False.
- combined-Eva/combined-scoped-lookupReadonly: `{'ntpGetParamName': {'Valid': 1}}`; nonvalid preconditions 0; nonterminating text False.
- combined-Eva/combined-scoped-lookupAlias: `{'ntpGetParamName': {'Valid': 1}}`; nonvalid preconditions 0; nonterminating text False.
- combined-Eva/combined-scoped-callerPacketShort: `{}`; nonvalid preconditions 36; nonterminating text False.
- combined-Eva/combined-scoped-callerExtensionShort: `{}`; nonvalid preconditions 9; nonterminating text False.
- combined-Eva/combined-scoped-callerPacketHeader: `{'ntpGetParamName': {'Valid': 1}}`; nonvalid preconditions 8; nonterminating text False.
- combined-Eva/combined-scoped-callerExtensionKnown: `{'ntpGetParamName': {'Valid': 1}}`; nonvalid preconditions 0; nonterminating text False.

Completed combined goals are split by function in the audit. Overlap with other schedules is recorded and never summed into a certificate.
Observed native positive runs: `{'positive-original-plain': {'stdout': 'MATRIX3696 READONLY1 NULL_EMPTY1 ALIAS1 UNUSED_NAME1 HUGE_FIRST1\nGEOMETRY entry16 value0 name8 uint4 size8\n', 'sha256': '7a1b7e3fe380cf56a8b9f5866137994f8fa04b4ca72a9b1940af239e438b9fcf'}, 'positive-original-asan': {'stdout': 'MATRIX3696 READONLY1 NULL_EMPTY1 ALIAS1 UNUSED_NAME1 HUGE_FIRST1\nGEOMETRY entry16 value0 name8 uint4 size8\n', 'sha256': '7a1b7e3fe380cf56a8b9f5866137994f8fa04b4ca72a9b1940af239e438b9fcf'}, 'positive-scoped-plain': {'stdout': 'MATRIX3696 READONLY1 NULL_EMPTY1 ALIAS1 UNUSED_NAME1 HUGE_FIRST1\nGEOMETRY entry16 value0 name8 uint4 size8\n', 'sha256': '7a1b7e3fe380cf56a8b9f5866137994f8fa04b4ca72a9b1940af239e438b9fcf'}, 'positive-scoped-asan': {'stdout': 'MATRIX3696 READONLY1 NULL_EMPTY1 ALIAS1 UNUSED_NAME1 HUGE_FIRST1\nGEOMETRY entry16 value0 name8 uint4 size8\n', 'sha256': '7a1b7e3fe380cf56a8b9f5866137994f8fa04b4ca72a9b1940af239e438b9fcf'}}`;12 abort controls. Source-bound fault categories/geometry are in the native audit.
Policy31 and feature15 tests passed with separate contemporaneous captures. Counts: `{'assets': 2310, 'raw': 2146, 'input_manifests': 25, 'closed_manifests': 25, 'reports': 37, 'prior_verified': 124614}`.

Primary ntp/ntp_debug.c:ntpGetParamName:1 is a leaf with no calls. Canonical matched C/H preconditions require full-list readable storage and every value initialized, plus first matching name initialized/object-pointer-or-NULL. Those existing requirements are stronger than merely reached-prefix reads; no narrower input assumptions or name-string validity was added. NULL zero-length lists, sparse unused names, duplicate first-match selection, NULL/one-past names, readonly arrays and char pointers aliasing list storage remain explicit contexts. Function writes no memory. Conditional termination only for paramListLen<=UINT_MAX preserves allowed larger lengths; no unconditional termination claim.
Measured NTP_TRACE_LEVEL5 selects the actual body and ordinary logger callers. Actual cpu_endian/debug/noRTOS C/H are present and unchanged; leaf proof has no callee dependency. No generated interface unit occurs in original baseline argv; three strategy units are explicitly omitted from substantive default SMT runs. A checked memory-tactic experiment did not improve25/26 target or6/7 last-match context, so it was rejected. Checked splitting yields32/32 with unchanged source-property groups and11RTE in the experiment; final repeat remains separate, no best-of union. Last-match context precondition remains open. Max2refinements consumed; no body/contract/helper/model change.
Typed/x86_64 model and const-initialization options are explicit. Frama warns about unaligned pointers/invalid function-pointer calls; function-pointer-call warning is not a reached operation of this leaf. Alignment support remains a model limitation, not an extra proven guard. Variadic casts occur in ntpDumpPacket192, outside the primary leaf. Ordinary actual caller full/requirement schedules retain packed storage and stdio/string/array/endian/termination gaps; selected call cuts are not full caller proofs. Native builds retain actual code and garbage-collect unused logger sections; no ordinary logger runtime claim. All native dependency scope is actual GCC-M inputs, not an exhaustive system SDK/runtime-library capture.
Current/stale/dropped public-header fixtures test reuse before analysis. Frama normalized output moves merged target clauses to definition and prints earlier prototype bare; header-only current declaration independently equals that merged specification. No public-H clauses removed. There is no central status catalog/publication adapter in this lane; the existing shared source is canonical, and final coordinator status/publication/invalidation request is separate. No new positive revision is installed.
Final independent target is32/32 including11RTE; false32/34, missingread29/32 RTE8/11, missingvalue31/32 RTE10/11, missingname30/32 RTE9/11. Packet full371 and requires101 each90s/noJSON. Extension full10/21 RTE4/10, requires4/9. All12 fresh combined schedules export; lookupLast6/7 remains open, other lookup contexts5/5 or7/7. Logger short contexts16/18 and header/known5/7 remain conditional and may have uncalled lookup residual obligations. No new production defect is asserted. Historical uint_t wrap for larger lengths is prior known context, not a fresh discovery. Generic calloc/string/provider assumptions are absent from this leaf; native fixture allocation controls use actual libc only.

Native01 failed at command10 strict compilation of the deliberate UAF control; zero native programs ran. Native02 changes only the saved address to volatile uintptr_t, with four fresh fixture-M sets (before/after), four strict checks and two PP checks. All98 native02 commands completed: four3696-case matrices plus readonly1, NULLempty1, alias1, unusedname1 and huge-first1;12controls aborted. First faults at actual original/scoped ntp_debug.c433: NULL member access (no reported machine width), READ4 offset0 across a1-byte allocation by3bytes, READ4 offset0 from a freed16-byte entry. The three false oracles per view fail the intended assertions. Original/scoped positive C/H/source tokens and5PP comparisons match;20 actual-M sets before/after match. Formal captures still consume the old native fixture through preparation inputs; native02 has its own new fixture/dependency binding. No runtime count is transferred to native01.

Final raw independence has no callee dependency because the primary is a leaf. Supported scheduled body/RTE success is reported explicitly, while full-interface function acceptance sets remain empty pending universal From/model-scope review. Ordinary caller gaps are separate rather than a reason to erase the leaf body result. False controls require the actual target __retres final value and exact named alarm/source; Unknown entry requirements remain distinct, and unused-tail invalid initialization prunes target execution rather than proving a broader sparse domain.


Replay drivers accept explicit baseline/assets/views/header/preflight/output paths; validation has explicit paths and permits genuine solver/export variance. Full argv, four-field goal keys, seven-field literal properties, raw hashes and all earlier failures are retained. The next two source-only preparations are dnsFlushCache and dnsSdResponderCompareTxtRecord, subject to fresh queue/lease dedup.
