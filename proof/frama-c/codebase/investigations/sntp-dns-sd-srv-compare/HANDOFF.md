# DNS-SD SRV comparison handoff

Guarded matched C/H SRV contract; cached interface field precedes class/type/fixed-byte/extent guards, with precisely reached initialization requirements and no blanket separation. Early functional posts and a checked loop block; name-helper memory/return/SCC and library assumptions remain open. No precise From, whole-function/model/helper/caller closure inferred.

Reviewed, accepted and certified are false.
Result `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/result-dns-sd-srv-compare.json` SHA256 `8aa5a4cd380bf1d80aa001513bd12f7454a1fba26d1633ff0917ac51639addb6`.
Annotation patch SHA256 `7a1e4e9f68306263de53634ebe8669f4f14adf4d1debec56f3b51626f721a35c`.

| Final phase / schedule | Completed | Valid / goals | RTE valid / goals |
|---|---:|---:|---:|
| independent/helper-swap | True | 2/2 | 0/0 |
| independent/helper-name | False | incomplete/empty; announced 131 | not established |
| independent/helper-name-frames | True | 37/41 | 0/0 |
| independent/helper-name-rte | False | incomplete/empty; announced 80 | not established |
| independent/helper-false | True | 0/1 | 0/0 |
| independent/target-original | False | incomplete/empty; announced 60 | not established |
| independent/target-full | False | incomplete/empty; announced 148 | not established |
| independent/target-posts | False | incomplete/empty; announced 25 | not established |
| independent/target-frames | True | 38/38 | 0/0 |
| independent/target-calls | False | incomplete/empty; announced  | not established |
| independent/target-rte | True | 47/58 | 47/58 |
| independent/target-loop | True | 16/22 | 0/0 |
| independent/target-false | True | 0/1 | 0/0 |
| independent/target-missinginterface | True | 46/58 | 46/58 |
| independent/target-missingclass | True | 46/58 | 46/58 |
| independent/target-missingbytes | True | 46/58 | 46/58 |
| independent/target-missingpriority | True | 46/58 | 46/58 |
| independent/target-missingmessage | True | 45/58 | 45/58 |
| independent/caller-full-original-dnsSdResponderParseNsRecords | True | 19/44 | 17/42 |
| independent/caller-requires-original-dnsSdResponderParseNsRecords | False | incomplete/empty; announced  | not established |
| independent/caller-full-original-dnsSdResponderParseAnRecord | True | 18/45 | 16/43 |
| independent/caller-requires-original-dnsSdResponderParseAnRecord | False | incomplete/empty; announced  | not established |
| independent/caller-full-scoped-dnsSdResponderParseNsRecords | False | incomplete/empty; announced 88 | not established |
| independent/caller-requires-scoped-dnsSdResponderParseNsRecords | False | incomplete/empty; announced 44 | not established |
| independent/caller-full-scoped-dnsSdResponderParseAnRecord | False | incomplete/empty; announced 89 | not established |
| independent/caller-requires-scoped-dnsSdResponderParseAnRecord | False | incomplete/empty; announced 44 | not established |
| independent/fixture-srvClassLow | True | 48/51 | 2/4 |
| independent/fixture-srvShort6 | True | 56/67 | 10/20 |
| independent/fixture-srvNameReject | True | 45/67 | 10/20 |
| combined/combined-scoped-srvSwap | True | 4/4 | 0/0 |
| combined/combined-scoped-nameNull | True | 3/4 | 0/0 |
| combined/combined-scoped-nameDepth | True | 3/4 | 0/0 |
| combined/combined-scoped-nameRoot | True | 3/4 | 0/0 |
| combined/combined-scoped-nameCycle | True | 3/5 | 0/0 |
| combined/combined-scoped-srvClassLow | True | 4/7 | 0/0 |
| combined/combined-scoped-srvClassHigh | True | 4/7 | 0/0 |
| combined/combined-scoped-srvTypeLow | True | 4/7 | 0/0 |
| combined/combined-scoped-srvTypeHigh | True | 4/7 | 0/0 |
| combined/combined-scoped-srvShort0 | True | 7/10 | 0/0 |
| combined/combined-scoped-srvShort1 | True | 7/10 | 0/0 |
| combined/combined-scoped-srvShort2 | True | 7/10 | 0/0 |
| combined/combined-scoped-srvShort3 | True | 7/10 | 0/0 |
| combined/combined-scoped-srvShort4 | True | 7/10 | 0/0 |
| combined/combined-scoped-srvShort5 | True | 7/10 | 0/0 |
| combined/combined-scoped-srvShort6 | True | 7/10 | 0/0 |
| combined/combined-scoped-srvEarlyByte0 | True | 7/10 | 0/0 |
| combined/combined-scoped-srvEarlyByte2 | True | 7/10 | 0/0 |
| combined/combined-scoped-srvEarlyByte4 | True | 7/10 | 0/0 |
| combined/combined-scoped-srvNameReject | True | 6/10 | 0/0 |
| combined/combined-scoped-srvNameBeforeHeader | True | 8/12 | 0/0 |
| combined/combined-scoped-srvNameRoot | True | 8/12 | 0/0 |
| combined/combined-scoped-srvNameMalformed | True | 8/12 | 0/0 |
| combined/combined-scoped-srvCallerNull | True | 2/4 | 0/0 |
| combined/combined-scoped-srvCallerNsNull | True | 2/4 | 0/0 |

Finite From statuses below use each context’s Eva export once; helper requirements, inactive behavior and nonterminating/pruned outcomes qualify them.

- independent-Eva/eva-scoped-srvSwap: `{'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 0; nonterminating text False.
- independent-Eva/eva-scoped-nameNull: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 8; nonterminating text False.
- independent-Eva/eva-scoped-nameDepth: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 8; nonterminating text False.
- independent-Eva/eva-scoped-nameRoot: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 8; nonterminating text False.
- independent-Eva/eva-scoped-nameCycle: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 8; nonterminating text False.
- independent-Eva/eva-scoped-srvClassLow: `{'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 0; nonterminating text False.
- independent-Eva/eva-scoped-srvClassHigh: `{'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 0; nonterminating text False.
- independent-Eva/eva-scoped-srvTypeLow: `{'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 0; nonterminating text False.
- independent-Eva/eva-scoped-srvTypeHigh: `{'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 0; nonterminating text False.
- independent-Eva/eva-scoped-srvShort0: `{'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 0; nonterminating text False.
- independent-Eva/eva-scoped-srvShort1: `{'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 0; nonterminating text False.
- independent-Eva/eva-scoped-srvShort2: `{'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 0; nonterminating text False.
- independent-Eva/eva-scoped-srvShort3: `{'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 0; nonterminating text False.
- independent-Eva/eva-scoped-srvShort4: `{'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 0; nonterminating text False.
- independent-Eva/eva-scoped-srvShort5: `{'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 0; nonterminating text False.
- independent-Eva/eva-scoped-srvShort6: `{'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 0; nonterminating text False.
- independent-Eva/eva-scoped-srvEarlyByte0: `{'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 0; nonterminating text False.
- independent-Eva/eva-scoped-srvEarlyByte2: `{'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 0; nonterminating text False.
- independent-Eva/eva-scoped-srvEarlyByte4: `{'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 0; nonterminating text False.
- independent-Eva/eva-scoped-srvNameReject: `{'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 0; nonterminating text False.
- independent-Eva/eva-scoped-srvNameBeforeHeader: `{'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 8; nonterminating text False.
- independent-Eva/eva-scoped-srvNameRoot: `{'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 8; nonterminating text False.
- independent-Eva/eva-scoped-srvNameMalformed: `{'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 8; nonterminating text False.
- independent-Eva/eva-scoped-srvMissingInterface: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 2; nonterminating text True.
- independent-Eva/eva-scoped-srvMissingClass: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 2; nonterminating text True.
- independent-Eva/eva-scoped-srvMissingBytes: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 2; nonterminating text True.
- independent-Eva/eva-scoped-srvMissingPriority: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 2; nonterminating text True.
- independent-Eva/eva-scoped-srvMissingMessage: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 2; nonterminating text True.
- independent-Eva/eva-scoped-srvCallerNull: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 44; nonterminating text False.
- independent-Eva/eva-scoped-srvCallerNsNull: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 44; nonterminating text False.
- independent-Eva/eva-false-srvClassLow: `{'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 0; nonterminating text True.
- independent-Eva/eva-false-srvShort0: `{'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 0; nonterminating text True.
- independent-Eva/eva-false-srvEarlyByte2: `{'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 0; nonterminating text True.
- independent-Eva/eva-false-srvNameReject: `{'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 0; nonterminating text True.
- independent-Eva/eva-missinginterface-srvMissingInterface: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 0; nonterminating text True.
- independent-Eva/eva-missingclass-srvMissingClass: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 68; nonterminating text True.
- independent-Eva/eva-missingbytes-srvMissingBytes: `{'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 0; nonterminating text True.
- independent-Eva/eva-missingpriority-srvMissingPriority: `{'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 0; nonterminating text True.
- independent-Eva/eva-missingmessage-srvMissingMessage: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 2; nonterminating text True.
- independent-Eva/eva-helperfalse-nameNull: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 8; nonterminating text True.
- independent-Eva/eva-helperfalse-nameRoot: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 8; nonterminating text True.
- combined-Eva/combined-scoped-srvSwap: `{'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 0; nonterminating text False.
- combined-Eva/combined-scoped-nameNull: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 8; nonterminating text False.
- combined-Eva/combined-scoped-nameDepth: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 8; nonterminating text False.
- combined-Eva/combined-scoped-nameRoot: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 8; nonterminating text False.
- combined-Eva/combined-scoped-nameCycle: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 8; nonterminating text False.
- combined-Eva/combined-scoped-srvClassLow: `{'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 0; nonterminating text False.
- combined-Eva/combined-scoped-srvClassHigh: `{'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 0; nonterminating text False.
- combined-Eva/combined-scoped-srvTypeLow: `{'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 0; nonterminating text False.
- combined-Eva/combined-scoped-srvTypeHigh: `{'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 0; nonterminating text False.
- combined-Eva/combined-scoped-srvShort0: `{'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 0; nonterminating text False.
- combined-Eva/combined-scoped-srvShort1: `{'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 0; nonterminating text False.
- combined-Eva/combined-scoped-srvShort2: `{'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 0; nonterminating text False.
- combined-Eva/combined-scoped-srvShort3: `{'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 0; nonterminating text False.
- combined-Eva/combined-scoped-srvShort4: `{'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 0; nonterminating text False.
- combined-Eva/combined-scoped-srvShort5: `{'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 0; nonterminating text False.
- combined-Eva/combined-scoped-srvShort6: `{'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 0; nonterminating text False.
- combined-Eva/combined-scoped-srvEarlyByte0: `{'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 0; nonterminating text False.
- combined-Eva/combined-scoped-srvEarlyByte2: `{'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 0; nonterminating text False.
- combined-Eva/combined-scoped-srvEarlyByte4: `{'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 0; nonterminating text False.
- combined-Eva/combined-scoped-srvNameReject: `{'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 0; nonterminating text False.
- combined-Eva/combined-scoped-srvNameBeforeHeader: `{'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 8; nonterminating text False.
- combined-Eva/combined-scoped-srvNameRoot: `{'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 8; nonterminating text False.
- combined-Eva/combined-scoped-srvNameMalformed: `{'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 8; nonterminating text False.
- combined-Eva/combined-scoped-srvCallerNull: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 44; nonterminating text False.
- combined-Eva/combined-scoped-srvCallerNsNull: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 44; nonterminating text False.

Completed combined goals are split by function and behavior in the audit. Overlap is recorded, never summed into a certificate.
Observed native positive runs: `{'positive/original-plain': {'stdout': 'MATRIX20475 NAMES65 SPARSE8 READONLY1 ABI_ALIASES2 CALLERS8 CALLER_UNUSED2\nGEOMETRY record10 srv16 rclass2 rdata10 priority82 interface7736 interfaceContext7720 service248 context560 hostname60 message64 dnsHeader40 size_t8\n', 'sha256': '3818b79c34ac8df785216a3585180159663ad281f43c2f715535e21fd446e6f5'}, 'positive/original-sanitized': {'stdout': 'MATRIX20475 NAMES65 SPARSE8 READONLY1 ABI_ALIASES2 CALLERS8 CALLER_UNUSED2\nGEOMETRY record10 srv16 rclass2 rdata10 priority82 interface7736 interfaceContext7720 service248 context560 hostname60 message64 dnsHeader40 size_t8\n', 'sha256': '3818b79c34ac8df785216a3585180159663ad281f43c2f715535e21fd446e6f5'}, 'positive/scoped-plain': {'stdout': 'MATRIX20475 NAMES65 SPARSE8 READONLY1 ABI_ALIASES2 CALLERS8 CALLER_UNUSED2\nGEOMETRY record10 srv16 rclass2 rdata10 priority82 interface7736 interfaceContext7720 service248 context560 hostname60 message64 dnsHeader40 size_t8\n', 'sha256': '3818b79c34ac8df785216a3585180159663ad281f43c2f715535e21fd446e6f5'}, 'positive/scoped-sanitized': {'stdout': 'MATRIX20475 NAMES65 SPARSE8 READONLY1 ABI_ALIASES2 CALLERS8 CALLER_UNUSED2\nGEOMETRY record10 srv16 rclass2 rdata10 priority82 interface7736 interfaceContext7720 service248 context560 hostname60 message64 dnsHeader40 size_t8\n', 'sha256': '3818b79c34ac8df785216a3585180159663ad281f43c2f715535e21fd446e6f5'}}`;32 controls. Source-bound fault categories/geometry are in the native audit.
Policy31 and feature15 tests passed with separate contemporaneous captures. Counts: `{'assets': 7047, 'raw': 6535, 'input_manifests': 36, 'closed_manifests': 36, 'reports': 56, 'prior_verified': 141569}`.

# DNS-SD SRV comparator: source and evidence scope

Primary: `dns_sd/dns_sd_responder_misc.c:dnsSdResponderCompareSrvRecord:1`, occurrence1, on the captured repaired source. This package is a self-reviewed bounded investigation, with reviewed/accepted/certified=false and no accepted whole-function set. No source body, provider, installed model or shared registry was changed. Current LEANin SKILL f444477164d9f036fad9c191bbbe16b7a5ad2d1619fca868f46de0884403e864 and four pinned references govern the fresh target.

The matched C/H candidate has44 reached-storage requirements, seven behaviors and25 early functional posts. It preserves class/type, short n0..6, first-byte-difference, extent-reject and no-name-scan exits. It does not impose whole-object initialization or blanket separation. The name-comparison behavior has no invented functional return equation or helper storage precondition. The ordinary name-helper memory domain remains unresolved, so modular target assertions/frames using its existing assigns-nothing/exits-false declaration remain conditional. Raw strncasecmp returns must not be reduced to the set{-2,-1,0,1}.

One substantive refinement adds ten target loop invariants, a local-variable loop frame and variant6-i. All44 entry requirements, target function posts/behaviors, helper contracts, public header and executable tokens remain identical to parsed candidate02. Candidate03 is selected for final checking, not assumed valid: establishment, preservation, loop frame, variant, runtime and actual caller obligations remain separately reported. Property-selector schedules overlap and cannot be summed into a certificate.

Initial baseline uses fixed15s diagnostic limits; final substantive WP uses Typed,1s solver,90s wall and one prover. Initial assessment is retained separately from final independent WP and fresh Eva→WP on candidate03. No initial saved state, old solver result or prior TXT/parser result supplies a final proof. The actual six C units are DNS-SD misc, mDNS common, DNS common, endian, no-RTOS and debug. The baseline's three strategy units are explicitly omitted; no generated interface C unit existed in that argv. Actual helper definitions are present but presence is not independent proof.

The root has no discovered central contract publication/status adapter. Private matched C/H views and source revision hashes support a publication request listing ParseNsRecords/ParseAnRecord consumers. Current/stale/dropped header-only checks compare exact normalized definitions with declarations consumed by two constructed callers each for target,swapInt16 andmdnsCompareName. The target stale clause is its actual original stub. Reduced helper clauses are synthetic controls, not historical published revisions. These checks do not publish or accept contracts and cannot be represented as shared reuse.

Preparation history is preserved without result transfer: an unexecuted stronger whole-name initialization design was rejected; first scoped parse then failed on ACSL implicit array decay, with15 successful prior zero-goal checks and zero scheduled proof goals. A fresh explicit-first-element-address version corrected the syntax. A separate setup Python whitespace syntax failure occurred before invocation. Initial helper-only selections also included an unreachable target, and early target selections included an uncalled name helper. Final selections use actual reached function chains with exact argv lineage. Cosmetic inherited baseline/outer-driver docstrings do not override the recorded target/phase argv.

Native expectations are source-derived finite matrices, not formal API guarantees. The fixture invokes real project and libc bodies with explicit C locale, no wrappers/providers/excluded network backends. Original/scoped plain/sanitized builds must have matching preprocessor output and exact160-command schedule. Defined symbols are not runtime coverage. The name matrix includes malformed embedded-NUL labels: its decoder comment about no embedded NUL applies to accepted generated labels rather than all malformed test cases. Native poison initialization differs from sparse Eva initialization; ASan is not an uninitialized-value checker. Actual per-run counters and sanitizer first faults are recorded only after the fixed native phase closes.

All installed751 share files, resolved executables, source/header/annotation/config/task inputs and actually consumed GCC-M headers are captured before/after. This is actual-M dependency coverage, not an exhaustive SDK or runtime-libc identity theorem. Source-level packed/union/pointer warnings are retained and scoped, not erased by changing the model or deleting helper units. Read-only validation uses full seven-field literal TSV rows, exact allowed continuations and duplicate multiplicity, successful rc0/no-timeout nonempty unique goal identities and strict boolean verdicts. Failed/interrupted JSON or normalized exports remain raw diagnostics. Empty schedules are nonpositive. Fresh replay may differ in solver verdicts/export presence; historical outputs are never substituted.

# Additional source scope to retain in the final report

`dnsSdResponderCompareSrvRecord` caches `interface->mdnsResponderContext` before reading the record class. The cached pointer field must be readable/initialized even for class rejection; its pointee is unused on class/type, short-prefix, first-byte-difference and extent-rejection paths. The service priority/weight/port fields are read in two-byte groups before comparing the corresponding wire byte, so a one-byte record prefix still reaches a full priority-field read. TTL and unrelated record/interface/service fields remain unused.

The target casts the record and forms/subtracts the target and message-header pointers before the advertised extent guards. The candidate records flat-block/same-base/ptrdiff-range requirements, permits a defined negative difference converted to size_t, and does not infer a portable subobject/effective-type theorem from these Typed predicates. A negative difference rejected by the extent guard is a legitimate finite path. A huge length that lets such a converted offset reach the name helper is not made safe by the target's pointer predicates; the name helper memory domain remains unresolved.

There is no fabricated name-return equation or {-2,-1,0,1} guarantee: the real helper returns raw nonzero strncasecmp differences. The early class/type/fixed-prefix/extent outcomes have explicit posts; the name behavior has only the existing readonly/exit helper hypothesis. No precise target From clause is asserted. Standard memory/string specifications, locale semantics, packed/flexible-array and recursive default-specification warnings remain explicit boundaries. Selected property groups and finite contexts do not jointly constitute an independent whole-function certificate.

Actual caller source order remains significant. ParseAnRecord writes each matching service's conflict flag and then continues, rereading later service/record fields. ParseNsRecords writes tieBreakLost before leaving its inner loop and continues the outer service loop. If caller-owned service fields overlap packet/header/interface storage, these writes can affect later accesses and comparisons; no separation or preservation bridge has been added. The planned native ordinary-caller matrix uses disjoint objects and cannot discharge those general alias or lifetime obligations. Target-only record overlays are separately labeled compiler/ABI observations.

Fresh final helper-only combined selectors exclude the unreachable target; early target selectors exclude the uncalled name helper. The initial broader selectors remain historical diagnostics. A helper's actual source being present is not a proof of its contract, and bodyless libc rows marked Considered valid are assumptions. Header-only current/stale/dropped checks establish exact candidate consumption, not central publication. Synthetic weakened helper-header controls are not claimed to be historical published revisions.

The initial full target also reports a Hoare union-model warning at the imported mdns_common.c IPv6 multicast constant, alongside flexible-array and incompatible record/header/byte pointer warnings at the target contract/body. This source is retained because the real name helper is compiled from that unit. The warning is not reclassified as a target union access or silently removed by changing globals, helper units or the memory model. Valid subgoals remain tied to the exact Typed/constant-initialization profile and its model limitations.

Native controls are first-fault observations, not all isolated single-precondition mutations. In modes5/6/11, the service pointer/storage/lifetime is invalid and the later one-byte payload is also absent; source reads the service field first, but the actual sanitizer frame determines what was reached. Mode8 also leaves the later cached context NULL. Preserve these later-invalid-input qualifications rather than treating an expected label as proof of unique causation. The positive sparse cases and Eva missing-initialization contexts have their own distinct storage/init domains. No separation requirement exists to remove; positive overlays do not justify adding one.

Most native matrix objects use initialized poison for unused fields. The native pos-before-header case deliberately leaves the responder context's hostname bytes uninitialized and only forms its address; source guards skip the name scan. ASan does not establish initialization safety for that case. Its source-order observation and the separate sparse Eva context must remain distinct, without claiming native poison or ASan replaces uninitialized-value analysis.

## Closed independent evidence

Closed independent audit (separate read-only phase) passed: 9982 inputs/all751 stable,61 literal seven-field TSV exports176956 rows. Actual independent phase9517 stable,70commands:17 nonempty WP,3 empty,9 timeout90/noJSON;41Eva.

Four target false-post contexts and two helper false-post contexts have exact named Invalid rows/alarm, their own non-bottom return values, and no earlier Invalid diagnostic. Unknown/Dead preconditions remain individually reported; this is finite control evidence only. Negative WP posts each0/1 prove only that the false clause was not discharged.

There is no target From row in the selected finite contexts. swapInt16 has finite Valid From rows. Do not manufacture a target dependency theorem. NameRoot/depth/no-scan contexts may include eight Dead helper-call preconditions for calls never reached; these are inactive cuts, not evidence that the actual entry was rejected. Final wording should make that distinction explicit.

All original missing-initialization contexts fail at target entry (two Invalid-or-unreachable requirement rows each, no target body end). Removed-initialization variants differ: interface/class/bytes/priority enter a nonterminating body after the actual invalid read; missing-message still has Unknown guards and no target end. Preserve exact alarm/source order. Class variant has68 Unknown selected preconditions; message variant2 Unknown. These are not successful target paths.

Six open loop goals: data_class_type establishment, equal_prefix1/3/4/5/6 preservation. Variant and remaining loop obligations have their own exported statuses; no assumed invariant. Selected RTE47/58 has eleven open obligations involving cached pointer value, copied-value initialization/class/type/length accesses, target/header casts and name-call inputs. Full target148/posts25 and name full131/RTE80 did not export JSON within90s; no full inventory substitution.

The held draft03 metadata correction and exact reconstructed prior-map qualification are preserved in reader-draft03-lineage-supplement01. Draft04 adds the portable adapter source itself to its future capture and records exact selected-RTE control key/status differences; these are read-only reporting/preparation changes, not new proof inputs or refinements.

Selected frame/RTE/post obligations can use the candidate loop invariants as WP cuts. Six loop establishment/preservation obligations remain open, so favorable selected results do not independently establish safety or the loop hypotheses. Native token/preprocessor identity and finite original/candidate observations do not discharge those universal invariant obligations.

The final independent nameCycle log explicitly reports recursion at mdns_common.c:804 and says it uses the mdnsCompareName specification for recursive calls; analysis is incomplete and relies on that written specification. The fixture return remains top/Unknown. No deeper unroll was requested in this final schedule, and no depth-four Eva closure is inferred from the source limit or native cycle behavior.

Final combined schedules export zero RTE goals. The name helper declares terminates false: a Valid obligation for that conditional termination clause is vacuous and does not prove actual termination. Combined name-only contexts mainly retain that clause, exits and fixture termination; they are not independent helper memory/frame proofs. Early target combined exports retain complete/disjoint behavior and conditional termination obligations; omitted functional/RTE obligations must be assessed through their exact Eva property rows, not counted as independent WP goals.

## Closed native observations

All160 commands completed in the fixed original/scoped plain/sanitized plan;9875 inputs/all751 shares remained stable. Each of four positive runs observed MATRIX20475, NAMES65, SPARSE8, READONLY1, ABI_ALIASES2, CALLERS8 and CALLER_UNUSED2. These are scenario invocations, not a count of unique independent inputs. There were32 abort controls:22 memory diagnostics and10 false functional/frame assertions. Actual28 GCC-M dependency sets were repeated before/after; original/candidate preprocessing matched for all six real C units and the fixture. No wrappers/providers/excluded backends were used.

First faults match in original/scoped builds at their actual shifted source lines. Controls1/3/5/8/9 report UBSan NULL-member access, with no inferred load width. Control2 reports heap-buffer-overflow READ8 at the cached interface field as a wild pointer, without an allocation region: compiled offset7720 and fixture malloc(1) are separate source/ABI facts, not an observed base/range. Control4 reads2 bytes at offset2 of a1-byte allocation. Control6 reads2 at offset82 in83 allocated bytes, straddling by1; its separate region-description address is first poisoned offset83. Control7 reads1 at payload offset10 in10 bytes. Controls10/11 are raw heap-use-after-free READ2 at offsets2/82 in freed10/248-byte objects. Controls12–16 are the intended wrong-result/frame assertions. No network or ordinary-caller reachability is inferred from invalid-storage/lifetime fixtures.

Original target first-fault lines are1671(cached interface),1674(class),1713(priority),1720(payload),1735(message header),1745(hostname address); scoped lines1756,1759,1811,1818,1833,1843. Each is bound to the exact C hash, fixture line and raw diagnostic in the audit. Later-invalid payload/message/context qualifications remain explicit even though the recorded first faults match their intended earlier access.

## Preserved final preparation failure

The first publication attempt completed expectations and captured reader self-tests, then portable readiness regenerated all135 views exactly and emitted matching original/portable setup plans. Its header-reuse materializer shadowed argparse variable a with an integer block index and failed at the next kind before any header-discovery/Frama parsing invocation. The failed outer portable capture is stable and all partial files/logs remain. Fresh tools02 rename those local indices and support continuation from that verified three-command prefix; only the failed fixture generator and previously unexecuted header checks run at new paths. Original proof/native inputs and outcomes, expectations and successful self-tests remain unchanged and are not rerun.


# Portable replay

Run from the matching CycloneTCP snapshot. Provide a fresh locally generated baseline with the bundled target selection/config and exact repaired source/dependency hashes. Keep one analyzer and one prover job. The bundled drivers accept explicit baseline/tools/assets/views/preflight/header/consumption/decision/output paths; historical worker absolute paths in raw evidence are provenance only.

1. Regenerate candidate03 views with `materialize.py --assets ASSETS --expected-views BUNDLED_VIEWS --out FRESH_VIEWS`. It requires current captured dirty C/H identity, checks executable tokens and exact annotation view bytes.
2. Use `setup_portable.py` with explicit `--materialization FRESH_VIEWS/MATERIALIZED.json`, discover actual headers before preflight, then close/recheck each capture. `portable_selfcheck.py` also checks regenerated setup argv and runs fresh current/stale/dropped header-consumption checks; it is not a proof.
3. Run bundled final-source01/replay.py once in `--phase independent`, then once in `--phase combined`, with distinct fresh outputs and the final candidate03 assets. Actual function selections are callee-first; combined analyses start from sources and use no saved state. Preserve incomplete results without retries or changed limits.
4. Run final-source01/native.py after both captures close, with the exact native02-assets fixture, actual native02-check header dependencies and final views. It uses actual bodies, four original/scoped plain/sanitized builds, positive and negative controls, no providers. Fresh consumed headers must be discovered/captured before program execution.
5. Run `validate.py` with explicit `--baseline`, `--independent`, `--combined`, `--native`, all source/header/driver arguments and bundled expectations. Its output is fresh, read-only evidence aggregation. It verifies regenerated argv and path-normalized config/Why3/provider/source/model identities; independent goal inventories compare only if both exports completed, while actual solver-result and export-presence differences remain visible. Final failed JSON/normalized exports bypass strict success parsing.

The recorded FINAL_EXECUTION_MAP and PUBLICATION_MAP give the exact historical argument sets, including native header directory. For a new location, replace every path argument consistently and materialize/check the actual candidate C/H before analysis; do not install these candidate clauses into a shared tree or call private copies centrally published. Acceptance/publication/invalidation remain coordinator work. The separate history reader, tests, local seal and postseal verification do not turn incomplete primary/helper/caller results into proofs.

