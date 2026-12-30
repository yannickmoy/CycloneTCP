# DNS-SD PTR formatter handoff

General post-only return-set candidate with four variable-service encoder failure checks in the private target body. One body refinement, no added entry/helper requirements. Full safety/helper/caller/frame/dependency/termination remain unresolved.

Reviewed, accepted and certified are false.
Result `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/result-dns-sd-format-enum-ptr.json` SHA256 `9538c76c95e1ba40d4dca146102391e6d66f927ee60856d918d3f23e88aaeacc`.
Body and contract candidate patch SHA256 `e9dfeceb5dfbd3b4aa3d2e513f7a0248a703f6c4ec952dfbf42e7fc1dc0dcfb3`.

| Final phase / schedule | Completed | Valid / goals | RTE valid / goals |
|---|---:|---:|---:|
| independent/helper-swapInt16 | True | 2/2 | 0/0 |
| independent/helper-swapInt32 | True | 2/2 | 0/0 |
| independent/helper-dnsEncodeName | True | 80/83 | 37/37 |
| independent/helper-mdnsEncodeName | False | incomplete/empty; announced 59 | not established |
| independent/helper-dnsParseName | True | 60/72 | 24/30 |
| independent/helper-mdnsCompareName | False | incomplete/empty; announced 131 | not established |
| independent/helper-mdnsCheckDuplicateRecord | False | incomplete/empty; announced 102 | not established |
| independent/helper-rte-dnsEncodeName | True | 38/38 | 37/37 |
| independent/helper-frames-dnsEncodeName | True | 17/17 | 0/0 |
| independent/helper-rte-mdnsEncodeName | True | 14/27 | 14/27 |
| independent/helper-frames-mdnsEncodeName | False | incomplete/empty; announced  | not established |
| independent/helper-rte-mdnsCheckDuplicateRecord | False | incomplete/empty; announced 92 | not established |
| independent/helper-frames-mdnsCheckDuplicateRecord | False | incomplete/empty; announced  | not established |
| independent/helper-false | True | 0/1 | 0/0 |
| independent/target-original | False | incomplete/empty; announced 61 | not established |
| independent/target-repaired | False | incomplete/empty; announced 65 | not established |
| independent/target-full | False | incomplete/empty; announced 66 | not established |
| independent/target-posts | True | 1/1 | 0/0 |
| independent/target-frames | False | incomplete/empty; announced  | not established |
| independent/target-rte | False | incomplete/empty; announced 63 | not established |
| independent/target-calls | False | incomplete/empty; announced  | not established |
| independent/target-false | True | 0/1 | 0/0 |
| independent/helper-missingnameinit | True | 38/38 | 37/37 |
| independent/helper-missingseparation | True | 38/38 | 37/37 |
| independent/caller-question-original | False | incomplete/empty; announced 108 | not established |
| independent/caller-question-scoped | False | incomplete/empty; announced 108 | not established |
| independent/caller-question-requires | False | incomplete/empty; announced  | not established |
| independent/caller-announcement | True | 8/21 | 6/19 |
| independent/caller-announcement-requires | False | incomplete/empty; announced  | not established |
| independent/caller-goodbye | True | 8/21 | 6/19 |
| independent/caller-goodbye-requires | False | incomplete/empty; announced  | not established |
| independent/fixture-fmtEnumOwnerReject | True | 4/17 | 4/13 |
| independent/fixture-fmtEnumDuplicate | True | 4/21 | 4/14 |
| independent/fixture-fmtEnumInvalidSparseHeader | True | 0/5 | 0/1 |
| independent/fixture-callerQuestionPtr | False | incomplete/empty; announced  | not established |
| combined/combined-scoped-swapSmall | True | 2/2 | 0/0 |
| combined/combined-scoped-dnsMeasure | True | 18/18 | 0/0 |
| combined/combined-scoped-encodeEmpty | True | 21/22 | 0/0 |
| combined/combined-scoped-encodeMeasure | True | 19/20 | 0/0 |
| combined/combined-scoped-encodeRejected | True | 19/20 | 0/0 |
| combined/combined-scoped-parserDepth | True | 6/6 | 0/0 |
| combined/combined-scoped-nameNull | True | 3/4 | 0/0 |
| combined/combined-scoped-duplicateZero | False | incomplete/empty; announced  | not established |
| combined/combined-scoped-fmtEnumFirstReject | True | 93/99 | 0/0 |
| combined/combined-scoped-fmtEnumOwnerReject | True | 86/92 | 0/0 |
| combined/combined-scoped-fmtEnumHeaderReject | True | 93/99 | 0/0 |
| combined/combined-scoped-fmtEnumPayloadReject | True | 91/97 | 0/0 |
| combined/combined-scoped-fmtEnumSuccess | True | 89/95 | 0/0 |
| combined/combined-scoped-fmtEnumExactFit | True | 89/95 | 0/0 |
| combined/combined-scoped-fmtEnumDuplicate | True | 32/37 | 0/0 |
| combined/combined-scoped-fmtEnumRejectedName | True | 93/99 | 0/0 |
| combined/combined-scoped-fmtEnumInvalidSparseHeader | True | 93/99 | 0/0 |
| combined/combined-scoped-callerQuestionNull | True | 2/4 | 0/0 |
| combined/combined-scoped-callerQuestionPtr | False | incomplete/empty; announced  | not established |

Finite From statuses below use each context’s Eva export once; helper requirements, inactive behavior and nonterminating/pruned outcomes qualify them.

- independent-Eva/eva-scoped-swapSmall: `{'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 0; nonterminating text False.
- independent-Eva/eva-scoped-dnsMeasure: `{'dnsEncodeName': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 0; nonterminating text False.
- independent-Eva/eva-scoped-encodeEmpty: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 30; nonterminating text False.
- independent-Eva/eva-scoped-encodeMeasure: `{'dnsEncodeName': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 12; nonterminating text False.
- independent-Eva/eva-scoped-encodeRejected: `{'dnsEncodeName': {'Valid': 2}}`; nonvalid/inactive preconditions (including Dead unused calls) 18; nonterminating text False.
- independent-Eva/eva-scoped-parserDepth: `{'dnsParseName': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 2; nonterminating text False.
- independent-Eva/eva-scoped-nameNull: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 8; nonterminating text False.
- independent-Eva/eva-scoped-duplicateZero: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 18; nonterminating text False.
- independent-Eva/eva-scoped-fmtEnumSuccess: `{'dnsEncodeName': {'Valid': 3}, 'swapInt16': {'Valid': 1}, 'swapInt32': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 24; nonterminating text False.
- independent-Eva/eva-scoped-fmtEnumExactFit: `{'dnsEncodeName': {'Valid': 3}, 'swapInt16': {'Valid': 1}, 'swapInt32': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 24; nonterminating text False.
- independent-Eva/eva-scoped-fmtEnumOwnerReject: `{'dnsEncodeName': {'Valid': 3}}`; nonvalid/inactive preconditions (including Dead unused calls) 24; nonterminating text False.
- independent-Eva/eva-scoped-fmtEnumFirstReject: `{'dnsEncodeName': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 36; nonterminating text False.
- independent-Eva/eva-scoped-fmtEnumHeaderReject: `{'dnsEncodeName': {'Valid': 3}}`; nonvalid/inactive preconditions (including Dead unused calls) 24; nonterminating text False.
- independent-Eva/eva-scoped-fmtEnumPayloadReject: `{'dnsEncodeName': {'Valid': 3}, 'swapInt32': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 24; nonterminating text False.
- independent-Eva/eva-scoped-fmtEnumDuplicate: `{'dnsEncodeName': {'Valid': 3}, 'dnsParseName': {'Valid': 1}, 'swapInt16': {'Valid': 1}, 'swapInt32': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 12; nonterminating text False.
- independent-Eva/eva-scoped-fmtEnumRejectedName: `{'dnsEncodeName': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 42; nonterminating text False.
- independent-Eva/eva-scoped-fmtEnumMissingName: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 48; nonterminating text True.
- independent-Eva/eva-scoped-fmtEnumMissingLength: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 48; nonterminating text True.
- independent-Eva/eva-scoped-callerQuestionNull: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 0; nonterminating text False.
- independent-Eva/eva-scoped-callerQuestionPtr: `{'dnsEncodeName': {'Valid': 3}, 'swapInt16': {'Valid': 1}, 'swapInt32': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 10; nonterminating text False.
- independent-Eva/eva-scoped-dnsMissingInit: `{'dnsEncodeName': {'Dead': 3}}`; nonvalid/inactive preconditions (including Dead unused calls) 2; nonterminating text True.
- independent-Eva/eva-scoped-dnsOverlap: `{'dnsEncodeName': {'Dead': 3}}`; nonvalid/inactive preconditions (including Dead unused calls) 2; nonterminating text True.
- independent-Eva/eva-scoped-fmtEnumInvalidSparseHeader: `{'dnsEncodeName': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 42; nonterminating text False.
- independent-Eva/eva-false-fmtEnumOwnerReject: `{'dnsEncodeName': {'Valid': 3}}`; nonvalid/inactive preconditions (including Dead unused calls) 24; nonterminating text True.
- independent-Eva/eva-false-fmtEnumSuccess: `{'dnsEncodeName': {'Valid': 3}, 'swapInt16': {'Valid': 1}, 'swapInt32': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 24; nonterminating text True.
- independent-Eva/eva-false-fmtEnumDuplicate: `{'dnsEncodeName': {'Valid': 3}, 'swapInt16': {'Valid': 1}, 'swapInt32': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 24; nonterminating text True.
- independent-Eva/eva-false-fmtEnumInvalidSparseHeader: `{'dnsEncodeName': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 42; nonterminating text True.
- independent-Eva/eva-helperfalse-encodeEmpty: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 30; nonterminating text True.
- independent-Eva/eva-helperfalse-encodeMeasure: `{'dnsEncodeName': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 12; nonterminating text True.
- independent-Eva/eva-missingnameinit-dnsMissingInit: `{'dnsEncodeName': {'Dead': 3}}`; nonvalid/inactive preconditions (including Dead unused calls) 2; nonterminating text True.
- independent-Eva/eva-missingseparation-dnsOverlap: `{'dnsEncodeName': {'Dead': 2}}`; nonvalid/inactive preconditions (including Dead unused calls) 0; nonterminating text True.
- combined-Eva/combined-scoped-swapSmall: `{'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 0; nonterminating text False.
- combined-Eva/combined-scoped-dnsMeasure: `{'dnsEncodeName': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 0; nonterminating text False.
- combined-Eva/combined-scoped-encodeEmpty: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 30; nonterminating text False.
- combined-Eva/combined-scoped-encodeMeasure: `{'dnsEncodeName': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 12; nonterminating text False.
- combined-Eva/combined-scoped-encodeRejected: `{'dnsEncodeName': {'Valid': 2}}`; nonvalid/inactive preconditions (including Dead unused calls) 18; nonterminating text False.
- combined-Eva/combined-scoped-parserDepth: `{'dnsParseName': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 2; nonterminating text False.
- combined-Eva/combined-scoped-nameNull: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 8; nonterminating text False.
- combined-Eva/combined-scoped-duplicateZero: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 18; nonterminating text False.
- combined-Eva/combined-scoped-fmtEnumFirstReject: `{'dnsEncodeName': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 36; nonterminating text False.
- combined-Eva/combined-scoped-fmtEnumOwnerReject: `{'dnsEncodeName': {'Valid': 3}}`; nonvalid/inactive preconditions (including Dead unused calls) 24; nonterminating text False.
- combined-Eva/combined-scoped-fmtEnumHeaderReject: `{'dnsEncodeName': {'Valid': 3}}`; nonvalid/inactive preconditions (including Dead unused calls) 24; nonterminating text False.
- combined-Eva/combined-scoped-fmtEnumPayloadReject: `{'dnsEncodeName': {'Valid': 3}, 'swapInt32': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 24; nonterminating text False.
- combined-Eva/combined-scoped-fmtEnumSuccess: `{'dnsEncodeName': {'Valid': 3}, 'swapInt16': {'Valid': 1}, 'swapInt32': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 24; nonterminating text False.
- combined-Eva/combined-scoped-fmtEnumExactFit: `{'dnsEncodeName': {'Valid': 3}, 'swapInt16': {'Valid': 1}, 'swapInt32': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 24; nonterminating text False.
- combined-Eva/combined-scoped-fmtEnumDuplicate: `{'dnsEncodeName': {'Valid': 3}, 'dnsParseName': {'Valid': 1}, 'swapInt16': {'Valid': 1}, 'swapInt32': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 12; nonterminating text False.
- combined-Eva/combined-scoped-fmtEnumRejectedName: `{'dnsEncodeName': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 42; nonterminating text False.
- combined-Eva/combined-scoped-fmtEnumInvalidSparseHeader: `{'dnsEncodeName': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 42; nonterminating text False.
- combined-Eva/combined-scoped-callerQuestionNull: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 0; nonterminating text False.
- combined-Eva/combined-scoped-callerQuestionPtr: `{'dnsEncodeName': {'Valid': 3}, 'swapInt16': {'Valid': 1}, 'swapInt32': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 10; nonterminating text False.

Actual malformed-registration original/repaired comparisons and distinct unused-instance observation: /home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/tmp/dns-sd-format-enum-ptr/malformed-audit01/result.json

Completed combined goals are split by function and behavior. Overlap is recorded, never summed into a certificate.
Observed native positive runs: `{'case-original-plain-0': {'layout': [12, 10, 248, 16, 49, 64], 'matrix_cases': 324, 'internal_prefix_cases': 9, 'duplicate': 1, 'readonly': 1, 'actual_question_callers': 2, 'null_context_callers': 1, 'unused_instance_poison': 1, 'same_service_metadata_output': 1, 'sparse_rejection': 0, 'stdout': 'LAYOUT header=12 record=10 service=248 instance=16 serviceName=49 message=64\nMATRIX324 NULL_INTERFACE324 INDEPENDENT_SERIALIZER324\nVALID_PREFIX_CAPACITY9\nDUPLICATE_SCRATCH1 INDEPENDENT_DECODE1\nREADONLY_SERVICE1\nACTUAL_QUESTION_CALLERS2 UNUSED_NULL_CALLER1\nUNUSED_INSTANCE_POISON1\nSAME_SERVICE_METADATA_OUTPUT1 CAPTURED_ABI_ONLY1\n', 'log_sha256': '74f570f67f3f403355838c88ad98527fcc85de4dfee8af9a2f259e1bce8b5b29'}, 'case-original-sanitized-0': {'layout': [12, 10, 248, 16, 49, 64], 'matrix_cases': 324, 'internal_prefix_cases': 9, 'duplicate': 1, 'readonly': 1, 'actual_question_callers': 2, 'null_context_callers': 1, 'unused_instance_poison': 1, 'same_service_metadata_output': 1, 'sparse_rejection': 0, 'stdout': 'LAYOUT header=12 record=10 service=248 instance=16 serviceName=49 message=64\nMATRIX324 NULL_INTERFACE324 INDEPENDENT_SERIALIZER324\nVALID_PREFIX_CAPACITY9\nDUPLICATE_SCRATCH1 INDEPENDENT_DECODE1\nREADONLY_SERVICE1\nACTUAL_QUESTION_CALLERS2 UNUSED_NULL_CALLER1\nUNUSED_INSTANCE_POISON1\nSAME_SERVICE_METADATA_OUTPUT1 CAPTURED_ABI_ONLY1\n', 'log_sha256': '74f570f67f3f403355838c88ad98527fcc85de4dfee8af9a2f259e1bce8b5b29'}, 'case-repaired-plain-0': {'layout': [12, 10, 248, 16, 49, 64], 'matrix_cases': 324, 'internal_prefix_cases': 9, 'duplicate': 1, 'readonly': 1, 'actual_question_callers': 2, 'null_context_callers': 1, 'unused_instance_poison': 1, 'same_service_metadata_output': 1, 'sparse_rejection': 1, 'stdout': 'LAYOUT header=12 record=10 service=248 instance=16 serviceName=49 message=64\nMATRIX324 NULL_INTERFACE324 INDEPENDENT_SERIALIZER324\nVALID_PREFIX_CAPACITY9\nDUPLICATE_SCRATCH1 INDEPENDENT_DECODE1\nREADONLY_SERVICE1\nACTUAL_QUESTION_CALLERS2 UNUSED_NULL_CALLER1\nUNUSED_INSTANCE_POISON1\nSAME_SERVICE_METADATA_OUTPUT1 CAPTURED_ABI_ONLY1\nINVALID_NAME_SPARSE12_UNCHANGED1 NATIVE_POISON_NOT_UNINITIALIZED1\n', 'log_sha256': '3f1f42ee7e2fb472054ffee72f1045f09b1e41a3593b8e03d65ae4fd22ee7cfc'}, 'case-repaired-sanitized-0': {'layout': [12, 10, 248, 16, 49, 64], 'matrix_cases': 324, 'internal_prefix_cases': 9, 'duplicate': 1, 'readonly': 1, 'actual_question_callers': 2, 'null_context_callers': 1, 'unused_instance_poison': 1, 'same_service_metadata_output': 1, 'sparse_rejection': 1, 'stdout': 'LAYOUT header=12 record=10 service=248 instance=16 serviceName=49 message=64\nMATRIX324 NULL_INTERFACE324 INDEPENDENT_SERIALIZER324\nVALID_PREFIX_CAPACITY9\nDUPLICATE_SCRATCH1 INDEPENDENT_DECODE1\nREADONLY_SERVICE1\nACTUAL_QUESTION_CALLERS2 UNUSED_NULL_CALLER1\nUNUSED_INSTANCE_POISON1\nSAME_SERVICE_METADATA_OUTPUT1 CAPTURED_ABI_ONLY1\nINVALID_NAME_SPARSE12_UNCHANGED1 NATIVE_POISON_NOT_UNINITIALIZED1\n', 'log_sha256': '3f1f42ee7e2fb472054ffee72f1045f09b1e41a3593b8e03d65ae4fd22ee7cfc'}, 'case-scoped-plain-0': {'layout': [12, 10, 248, 16, 49, 64], 'matrix_cases': 324, 'internal_prefix_cases': 9, 'duplicate': 1, 'readonly': 1, 'actual_question_callers': 2, 'null_context_callers': 1, 'unused_instance_poison': 1, 'same_service_metadata_output': 1, 'sparse_rejection': 1, 'stdout': 'LAYOUT header=12 record=10 service=248 instance=16 serviceName=49 message=64\nMATRIX324 NULL_INTERFACE324 INDEPENDENT_SERIALIZER324\nVALID_PREFIX_CAPACITY9\nDUPLICATE_SCRATCH1 INDEPENDENT_DECODE1\nREADONLY_SERVICE1\nACTUAL_QUESTION_CALLERS2 UNUSED_NULL_CALLER1\nUNUSED_INSTANCE_POISON1\nSAME_SERVICE_METADATA_OUTPUT1 CAPTURED_ABI_ONLY1\nINVALID_NAME_SPARSE12_UNCHANGED1 NATIVE_POISON_NOT_UNINITIALIZED1\n', 'log_sha256': '3f1f42ee7e2fb472054ffee72f1045f09b1e41a3593b8e03d65ae4fd22ee7cfc'}, 'case-scoped-sanitized-0': {'layout': [12, 10, 248, 16, 49, 64], 'matrix_cases': 324, 'internal_prefix_cases': 9, 'duplicate': 1, 'readonly': 1, 'actual_question_callers': 2, 'null_context_callers': 1, 'unused_instance_poison': 1, 'same_service_metadata_output': 1, 'sparse_rejection': 1, 'stdout': 'LAYOUT header=12 record=10 service=248 instance=16 serviceName=49 message=64\nMATRIX324 NULL_INTERFACE324 INDEPENDENT_SERIALIZER324\nVALID_PREFIX_CAPACITY9\nDUPLICATE_SCRATCH1 INDEPENDENT_DECODE1\nREADONLY_SERVICE1\nACTUAL_QUESTION_CALLERS2 UNUSED_NULL_CALLER1\nUNUSED_INSTANCE_POISON1\nSAME_SERVICE_METADATA_OUTPUT1 CAPTURED_ABI_ONLY1\nINVALID_NAME_SPARSE12_UNCHANGED1 NATIVE_POISON_NOT_UNINITIALIZED1\n', 'log_sha256': '3f1f42ee7e2fb472054ffee72f1045f09b1e41a3593b8e03d65ae4fd22ee7cfc'}}`; 45 controls. Source-bound fault categories/geometry are in the native audit.
Policy31 and feature15 tests passed with separate contemporaneous captures. Counts: `{'assets': 9542, 'raw': 9218, 'input_manifests': 41, 'closed_manifests': 41, 'reports': 57, 'prior_verified': 195255}`.

# EnumPTR source and theorem scope

One selected function: dnsSdResponderFormatServiceEnumPtrRecord, current feature-enabled no-RTOS profile. DNS-SD and additional records are enabled; absent trace macros are not explicit zero definitions. Interface and instanceName are unused by this target. It forms header+length before checking capacity, writes scratch data before duplicate detection, rereads message.length/header in the nonduplicate branch, writes packed fields/counters and then length. General pointer formation, unsigned sums, source/output and descriptor aliases, storage/lifetime and partial writes remain unresolved.

Matched private C/H post-only candidate adds no entry requirements, bounded assigns/From or termination guarantee. Refinement1 checks four variable-service encoder returns and expands the result set from two codes to three. Two constant-owner calls remain unchanged; their helper obligations are not presumed proved. Existing reached capacity guards retain local order, but a new earlier INVALID_NAME may preempt a later original capacity error. A writer failure may retain partial bytes. All helper C/H/loop clauses are unchanged. The actual registration regression admits malformed services . and _x.; original returns52-byte success with zero rdlength, latter retaining three trailing bytes. A malformed instance a. with valid _x is ignored and formats62 bytes. Native outcomes must be read from their own raw logs; no PTR witness transfer.

Callee-first independent and fresh Eva→WP final modes use one frozen source/config snapshot. Modular WP is default; actual endian, encoder, parser, comparison and duplicate bodies remain for Eva/From. Standard libc contracts, recursive/default fallback and packed Typed pointer hypotheses remain explicit. Open helpers qualify consumer goals even if selected posts are green. Primary full/RTE/frames/calls, helper clauses, real caller obligations and finite contexts are separate; overlapping schedules are not a partition or certificate. The return-set selected schedule has zero RTE. Empty, failed, timeout and missing reports are nonpositive. Literal seven-field CSV keeps physical continuations and duplicates. False-post efficacy requires its own non-bottom exit, named alarm/source, and no earlier invalid pruning. Missing initialization/separation controls can be masked by retained helper invariants.

Finite native independent serialization covers324matrix/9host-prefix/duplicate/readonly/two actual ParseQuestion calls and unused-instance poison per positive run. Host-representation builder counts are not a complete network-order wire theorem. Same-service metadata destination is a captured compiler ABI/effective-type observation with names disjoint, not portable provenance closure. Sparse12-byte invalid-name native uses poison-initialized bytes; Eva leaves unused header/instance fields uninitialized. Invalid memory/lifetime controls are not excluded by an unconditional target requirement, which does not exist. Source-bound sanitizer categories/geometry are preserved, including serviceName UAF offset49 and first allocation-boundary unterminated read248 after earlier member extent82.

Actual RegisterService/StartProbing/no-RTOS lock bodies are retained in a separate finite regression; an exact-typed abort-only Goodbye link exclusion has direct/reached controls. It is not production callback or lifecycle closure. No successful provider or memory-initialization bridge. Actual Send/Delete/Create bodies present in the ordinary translation unit still have unresolved declaration-only UDP/NetBuffer dependencies, so SendAnnouncement/Goodbye obligations do not establish allocation/network closure or delivery.

The original15-second diagnostic baseline saves its own fresh generated-entry Eva state and loads exactly that state for its diagnostic combined attempt. Substantive assessment and final modes do not load/save states. No historical state imported; no Bytes or inlining in substantive runs. All751 installed-share files and resolved tools/config/project inputs are captured; native actual-M headers are consumed dependencies, not exhaustive SDK or runtime identity. Private resolve/materialize/effective-consumption current/stale/dropped tests do not publish into a central shared catalog; candidate revision and reverse consumers request coordinator publication/invalidation. Shared/source files remain immutable; repair exists only in private views/fixes record. reviewed/accepted/certified=false.


Use the portable-driver/replay.py entrypoint with explicit --tools, --baseline, --assets, --views, --headers, --preflight, --consumption, --native-assets, --native-headers, --decision and a fresh --out; select --phase independent or combined. Both final modes must use identical frozen inputs. Generate a fresh local baseline/profile and actual-M/strict/parsed-consumption setup, rather than replaying absolute worker paths. The original run maps preserve actual argv and dependency paths.

The read-only validate.py accepts explicit final phase directories, original expected manifest, native driver and fresh output. It verifies source/config/provider/share hashes, exact plans, goal identities/strict verdicts, all seven raw CSV fields, sanitizer source/geometry and helper/caller/control distinctions. Genuine solver-result variance is reported; failed/missing exports remain diagnostic. materialize.py and setup_portable.py regenerate exact views; reuse_materialize/reuse_portable/reuse_audit check current/stale/dropped imports. These adapters do not publish centrally or certify the candidate. Final handoff/manifests bind exact versions and every retained failure.

