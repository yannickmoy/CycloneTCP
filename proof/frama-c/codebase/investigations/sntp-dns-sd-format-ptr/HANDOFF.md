# DNS-SD PTR formatter handoff

General post-only return-set candidate with six encoder failure checks in the private target body. One body refinement, no added entry/helper requirements. Full safety/helper/caller/frame/dependency/termination remain unresolved.

Reviewed, accepted and certified are false.
Result `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/result-dns-sd-format-ptr.json` SHA256 `da38883f8341676d5ab6cce2a8762a687c5c64a12d4a8c9c33b0746ec94569e5`.
Body and contract candidate patch SHA256 `73546dfc4daea00dd6c4e1b3ba151803c548d5f8e5bb417a8b4d173db2adb570`.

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
| independent/target-original | False | incomplete/empty; announced 62 | not established |
| independent/target-repaired | False | incomplete/empty; announced 69 | not established |
| independent/target-full | False | incomplete/empty; announced 70 | not established |
| independent/target-posts | True | 1/1 | 0/0 |
| independent/target-frames | False | incomplete/empty; announced  | not established |
| independent/target-rte | False | incomplete/empty; announced 67 | not established |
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
| independent/fixture-fmtPtrOwnerReject | True | 4/17 | 4/13 |
| independent/fixture-fmtPtrDuplicate | True | 4/21 | 4/14 |
| independent/fixture-fmtPtrInvalidSparseHeader | True | 0/5 | 0/1 |
| independent/fixture-callerQuestionPtr | False | incomplete/empty; announced  | not established |
| combined/combined-scoped-swapSmall | True | 2/2 | 0/0 |
| combined/combined-scoped-dnsMeasure | True | 18/18 | 0/0 |
| combined/combined-scoped-encodeEmpty | True | 21/22 | 0/0 |
| combined/combined-scoped-encodeMeasure | True | 19/20 | 0/0 |
| combined/combined-scoped-encodeRejected | True | 19/20 | 0/0 |
| combined/combined-scoped-parserDepth | True | 6/6 | 0/0 |
| combined/combined-scoped-nameNull | True | 3/4 | 0/0 |
| combined/combined-scoped-duplicateZero | False | incomplete/empty; announced  | not established |
| combined/combined-scoped-fmtPtrOwnerReject | True | 93/99 | 0/0 |
| combined/combined-scoped-fmtPtrHeaderReject | True | 86/92 | 0/0 |
| combined/combined-scoped-fmtPtrPayloadReject | True | 84/90 | 0/0 |
| combined/combined-scoped-fmtPtrSuccess | True | 82/88 | 0/0 |
| combined/combined-scoped-fmtPtrExactFit | True | 82/88 | 0/0 |
| combined/combined-scoped-fmtPtrDuplicate | True | 25/30 | 0/0 |
| combined/combined-scoped-fmtPtrRejectedName | True | 93/99 | 0/0 |
| combined/combined-scoped-fmtPtrInvalidSparseHeader | True | 93/99 | 0/0 |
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
- independent-Eva/eva-scoped-fmtPtrSuccess: `{'dnsEncodeName': {'Valid': 3}, 'swapInt16': {'Valid': 1}, 'swapInt32': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 18; nonterminating text False.
- independent-Eva/eva-scoped-fmtPtrExactFit: `{'dnsEncodeName': {'Valid': 3}, 'swapInt16': {'Valid': 1}, 'swapInt32': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 18; nonterminating text False.
- independent-Eva/eva-scoped-fmtPtrOwnerReject: `{'dnsEncodeName': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 30; nonterminating text False.
- independent-Eva/eva-scoped-fmtPtrHeaderReject: `{'dnsEncodeName': {'Valid': 3}}`; nonvalid/inactive preconditions (including Dead unused calls) 18; nonterminating text False.
- independent-Eva/eva-scoped-fmtPtrPayloadReject: `{'dnsEncodeName': {'Valid': 3}, 'swapInt32': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 18; nonterminating text False.
- independent-Eva/eva-scoped-fmtPtrDuplicate: `{'dnsEncodeName': {'Valid': 3}, 'dnsParseName': {'Valid': 1}, 'swapInt16': {'Valid': 1}, 'swapInt32': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 6; nonterminating text False.
- independent-Eva/eva-scoped-fmtPtrRejectedName: `{'dnsEncodeName': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 36; nonterminating text False.
- independent-Eva/eva-scoped-fmtPtrMissingName: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 48; nonterminating text True.
- independent-Eva/eva-scoped-fmtPtrMissingLength: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 48; nonterminating text True.
- independent-Eva/eva-scoped-callerQuestionNull: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 0; nonterminating text False.
- independent-Eva/eva-scoped-callerQuestionPtr: `{'dnsEncodeName': {'Valid': 3}, 'swapInt16': {'Valid': 1}, 'swapInt32': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 10; nonterminating text False.
- independent-Eva/eva-scoped-dnsMissingInit: `{'dnsEncodeName': {'Dead': 3}}`; nonvalid/inactive preconditions (including Dead unused calls) 2; nonterminating text True.
- independent-Eva/eva-scoped-dnsOverlap: `{'dnsEncodeName': {'Dead': 3}}`; nonvalid/inactive preconditions (including Dead unused calls) 2; nonterminating text True.
- independent-Eva/eva-scoped-fmtPtrInvalidSparseHeader: `{'dnsEncodeName': {'Unknown': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 42; nonterminating text False.
- independent-Eva/eva-false-fmtPtrOwnerReject: `{'dnsEncodeName': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 30; nonterminating text True.
- independent-Eva/eva-false-fmtPtrSuccess: `{'dnsEncodeName': {'Valid': 3}, 'swapInt16': {'Valid': 1}, 'swapInt32': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 18; nonterminating text True.
- independent-Eva/eva-false-fmtPtrDuplicate: `{'dnsEncodeName': {'Valid': 3}, 'swapInt16': {'Valid': 1}, 'swapInt32': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 18; nonterminating text True.
- independent-Eva/eva-false-fmtPtrInvalidSparseHeader: `{'dnsEncodeName': {'Unknown': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 42; nonterminating text True.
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
- combined-Eva/combined-scoped-fmtPtrOwnerReject: `{'dnsEncodeName': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 30; nonterminating text False.
- combined-Eva/combined-scoped-fmtPtrHeaderReject: `{'dnsEncodeName': {'Valid': 3}}`; nonvalid/inactive preconditions (including Dead unused calls) 18; nonterminating text False.
- combined-Eva/combined-scoped-fmtPtrPayloadReject: `{'dnsEncodeName': {'Valid': 3}, 'swapInt32': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 18; nonterminating text False.
- combined-Eva/combined-scoped-fmtPtrSuccess: `{'dnsEncodeName': {'Valid': 3}, 'swapInt16': {'Valid': 1}, 'swapInt32': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 18; nonterminating text False.
- combined-Eva/combined-scoped-fmtPtrExactFit: `{'dnsEncodeName': {'Valid': 3}, 'swapInt16': {'Valid': 1}, 'swapInt32': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 18; nonterminating text False.
- combined-Eva/combined-scoped-fmtPtrDuplicate: `{'dnsEncodeName': {'Valid': 3}, 'dnsParseName': {'Valid': 1}, 'swapInt16': {'Valid': 1}, 'swapInt32': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 6; nonterminating text False.
- combined-Eva/combined-scoped-fmtPtrRejectedName: `{'dnsEncodeName': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 36; nonterminating text False.
- combined-Eva/combined-scoped-fmtPtrInvalidSparseHeader: `{'dnsEncodeName': {'Unknown': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 42; nonterminating text False.
- combined-Eva/combined-scoped-callerQuestionNull: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 0; nonterminating text False.
- combined-Eva/combined-scoped-callerQuestionPtr: `{'dnsEncodeName': {'Valid': 3}, 'swapInt16': {'Valid': 1}, 'swapInt32': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 10; nonterminating text False.

Actual malformed-registration original/repaired comparisons and preserved failed-oracle chronology: /home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/tmp/dns-sd-format-ptr/malformed-audit01/result.json

Completed combined goals are split by function and behavior. Overlap is recorded, never summed into a certificate.
Observed native positive runs: `{'case-original-plain-0': {'layout': [12, 10, 248, 16, 49, 64], 'matrix_cases': 324, 'internal_prefix_cases': 9, 'duplicate': 1, 'readonly': 1, 'actual_question_callers': 2, 'null_context_callers': 1, 'same_service_metadata_output': 1, 'sparse_rejection': 0, 'stdout': 'LAYOUT header=12 record=10 service=248 instance=16 serviceName=49 message=64\nMATRIX324 NULL_INTERFACE324 INDEPENDENT_SERIALIZER324\nVALID_PREFIX_CAPACITY9\nDUPLICATE_SCRATCH1 INDEPENDENT_DECODE1\nREADONLY_SERVICE1\nACTUAL_QUESTION_CALLERS2 UNUSED_NULL_CALLER1\nSAME_SERVICE_METADATA_OUTPUT1 CAPTURED_ABI_ONLY1\n', 'log_sha256': '52454face582a8fb432740eeee240ca47dfa3401e285c3dc85161a61a721f905'}, 'case-original-sanitized-0': {'layout': [12, 10, 248, 16, 49, 64], 'matrix_cases': 324, 'internal_prefix_cases': 9, 'duplicate': 1, 'readonly': 1, 'actual_question_callers': 2, 'null_context_callers': 1, 'same_service_metadata_output': 1, 'sparse_rejection': 0, 'stdout': 'LAYOUT header=12 record=10 service=248 instance=16 serviceName=49 message=64\nMATRIX324 NULL_INTERFACE324 INDEPENDENT_SERIALIZER324\nVALID_PREFIX_CAPACITY9\nDUPLICATE_SCRATCH1 INDEPENDENT_DECODE1\nREADONLY_SERVICE1\nACTUAL_QUESTION_CALLERS2 UNUSED_NULL_CALLER1\nSAME_SERVICE_METADATA_OUTPUT1 CAPTURED_ABI_ONLY1\n', 'log_sha256': '52454face582a8fb432740eeee240ca47dfa3401e285c3dc85161a61a721f905'}, 'case-repaired-plain-0': {'layout': [12, 10, 248, 16, 49, 64], 'matrix_cases': 324, 'internal_prefix_cases': 9, 'duplicate': 1, 'readonly': 1, 'actual_question_callers': 2, 'null_context_callers': 1, 'same_service_metadata_output': 1, 'sparse_rejection': 1, 'stdout': 'LAYOUT header=12 record=10 service=248 instance=16 serviceName=49 message=64\nMATRIX324 NULL_INTERFACE324 INDEPENDENT_SERIALIZER324\nVALID_PREFIX_CAPACITY9\nDUPLICATE_SCRATCH1 INDEPENDENT_DECODE1\nREADONLY_SERVICE1\nACTUAL_QUESTION_CALLERS2 UNUSED_NULL_CALLER1\nSAME_SERVICE_METADATA_OUTPUT1 CAPTURED_ABI_ONLY1\nINVALID_NAME_SPARSE12_UNCHANGED1 NATIVE_POISON_NOT_UNINITIALIZED1\n', 'log_sha256': 'a9e79cc54f5bfa6cc11dad5f4ffbd0dc657d469ac27d465f6956a316406f5caa'}, 'case-repaired-sanitized-0': {'layout': [12, 10, 248, 16, 49, 64], 'matrix_cases': 324, 'internal_prefix_cases': 9, 'duplicate': 1, 'readonly': 1, 'actual_question_callers': 2, 'null_context_callers': 1, 'same_service_metadata_output': 1, 'sparse_rejection': 1, 'stdout': 'LAYOUT header=12 record=10 service=248 instance=16 serviceName=49 message=64\nMATRIX324 NULL_INTERFACE324 INDEPENDENT_SERIALIZER324\nVALID_PREFIX_CAPACITY9\nDUPLICATE_SCRATCH1 INDEPENDENT_DECODE1\nREADONLY_SERVICE1\nACTUAL_QUESTION_CALLERS2 UNUSED_NULL_CALLER1\nSAME_SERVICE_METADATA_OUTPUT1 CAPTURED_ABI_ONLY1\nINVALID_NAME_SPARSE12_UNCHANGED1 NATIVE_POISON_NOT_UNINITIALIZED1\n', 'log_sha256': 'a9e79cc54f5bfa6cc11dad5f4ffbd0dc657d469ac27d465f6956a316406f5caa'}, 'case-scoped-plain-0': {'layout': [12, 10, 248, 16, 49, 64], 'matrix_cases': 324, 'internal_prefix_cases': 9, 'duplicate': 1, 'readonly': 1, 'actual_question_callers': 2, 'null_context_callers': 1, 'same_service_metadata_output': 1, 'sparse_rejection': 1, 'stdout': 'LAYOUT header=12 record=10 service=248 instance=16 serviceName=49 message=64\nMATRIX324 NULL_INTERFACE324 INDEPENDENT_SERIALIZER324\nVALID_PREFIX_CAPACITY9\nDUPLICATE_SCRATCH1 INDEPENDENT_DECODE1\nREADONLY_SERVICE1\nACTUAL_QUESTION_CALLERS2 UNUSED_NULL_CALLER1\nSAME_SERVICE_METADATA_OUTPUT1 CAPTURED_ABI_ONLY1\nINVALID_NAME_SPARSE12_UNCHANGED1 NATIVE_POISON_NOT_UNINITIALIZED1\n', 'log_sha256': 'a9e79cc54f5bfa6cc11dad5f4ffbd0dc657d469ac27d465f6956a316406f5caa'}, 'case-scoped-sanitized-0': {'layout': [12, 10, 248, 16, 49, 64], 'matrix_cases': 324, 'internal_prefix_cases': 9, 'duplicate': 1, 'readonly': 1, 'actual_question_callers': 2, 'null_context_callers': 1, 'same_service_metadata_output': 1, 'sparse_rejection': 1, 'stdout': 'LAYOUT header=12 record=10 service=248 instance=16 serviceName=49 message=64\nMATRIX324 NULL_INTERFACE324 INDEPENDENT_SERIALIZER324\nVALID_PREFIX_CAPACITY9\nDUPLICATE_SCRATCH1 INDEPENDENT_DECODE1\nREADONLY_SERVICE1\nACTUAL_QUESTION_CALLERS2 UNUSED_NULL_CALLER1\nSAME_SERVICE_METADATA_OUTPUT1 CAPTURED_ABI_ONLY1\nINVALID_NAME_SPARSE12_UNCHANGED1 NATIVE_POISON_NOT_UNINITIALIZED1\n', 'log_sha256': 'a9e79cc54f5bfa6cc11dad5f4ffbd0dc657d469ac27d465f6956a316406f5caa'}}`; 45 controls. Source-bound fault categories/geometry are in the native audit.
Policy31 and feature15 tests passed with separate contemporaneous captures. Counts: `{'assets': 10781, 'raw': 10384, 'input_manifests': 45, 'closed_manifests': 45, 'reports': 55, 'prior_verified': 184362}`.

PTR formatter: one source-bound private body repair and matched C/H post-only candidate. The original implementation forms header+length before checking capacity, measures/writes the instance/service/local name, writes temporary payload before duplicate detection, then owner/PTR header/payload and counters. Six encoder results were unchecked. Actual RegisterService admits the finite malformed pairs (a., _x) and (a, .); original formatter returns NO_ERROR with lengths32 and22, zero rdlength, and partial tail bytes. This is a functional formatting defect in initialized API-admitted fixtures, not a network reachability, delivery, authenticity or general lifecycle claim.

The private repair checks all six encoder results and returns ERROR_INVALID_NAME on zero. Each new measurement-zero check follows its corresponding existing capacity guard. This preserves that local guard order, not global precedence across the original execution: an early INVALID_NAME now preempts later capacity checks. The native1233 logical-length control checks only the first capacity guard. The owner writer now stores its actual return before advancing offset, equal for stable successful names. Writer failures may leave partial output; no rollback promise. Target guarantee expands from two to three result constants, without entry requirements, bounded assigns/From, or termination guarantees. General pointer formation, unsigned sums, source/output aliases, changed names between reads, caller ownership/lifetime and helper closure remain unresolved. No stronger helper assumptions, successful providers or fabricated initialization bridges. Original/repaired/scoped runs refer to different source sets; results are not transferred or summed. One substantive refinement used, of at most two.

Actual endian, encoder, parser, case/name comparison and duplicate-check bodies are available. Original helper C/H and loop contracts are retained, except deliberately isolated negative requirement/post controls. Their independent open obligations qualify modular uses. libc string/memory specifications and recursive fallback remain assumptions. Typed packed/flexible-array translation and pointer/initialization limitations are explicit. General Announcement/Goodbye diagnostics retain actual Create/Send/Delete bodies but only declarations for downstream UDP/NetBuffer dependencies, not allocator/network closure. Exact three omitted baseline strategy units are reported from argv; no silently imported callee-contract unit or inline provider. No Bytes or saved-state reuse in this batch.

The sparse final error fixture initializes only message header/length and a malformed instance. It leaves serviceName and header counters unread/uninitialized if rejection is reached; one-past12-byte pointer formation is preserved. Native counterpart poison-initializes unused fields, which is not an Eva uninitialized-storage test. Own target end states, helper preconditions, inactive/Dead rows and surviving paths must qualify every combined/From result. A false-post alarm is effective only with its exact named/source-bound row, own non-bottom return and no earlier invalid pruning. Missing JSON, interrupted/error exports and zero goals are diagnostics, not certificates. Selected function/helper/caller/RTE/frame schedules overlap; no synthetic aggregate proof count.

Native comparison uses actual original/repaired/scoped bodies and independent byte serialization/decoding oracles. The324-case matrix includes direct empty names and zero-count logical gaps; these do not establish registration validity or a serialized preceding message. Nine root-TXT-prefix capacity cases use host-representation builder counters, not a wholly network-order packet. Duplicate checks may write scratch bytes beyond logical end; exact full-buffer oracles retain them. Real ParseQuestion callers exercise legacy/nonlegacy TTL and sharedRecordCount updates; NULL context returns before query reads. Same-service metadata destination keeps the actual source name fields disjoint but shares the enclosing object: captured compiler ABI/effective-type observation, not portable provenance or all-alias proof. Readonly services and output lifetime controls remain separate. The post-only candidate has no global entry storage condition, so NULL/tiny/freed controls are not claimed excluded by an invented precondition. Direct dnsEncodeName overlap ends in a forward-write stack overflow, not memcpy-param-overlap. Unterminated serviceName crosses its semantic field/string boundary before the eventual allocation-end ASan read.

The first actual-registration supplement failed a full-byte oracle after121commands: the second malformed case retained a NUL at offset24 that the expected buffer omitted. Its raw failure stays unchanged. A separate eight-command diagnosis retained the assertion and found only actual0 versus0xA5 at24. Corrected source02 changes only that expected byte and reruns the original four builds; the final original/repaired/scoped supplement reuses the corrected fixture unchanged. Registration uses actual no-RTOS locks/StartProbing and an exact-typed abort-only Goodbye link exclusion. Direct/reached controls check that exclusion; positive old-name-empty registration does not call it. This is not production Goodbye identity or general initialization/probing closure.

Canonical lookup, private publication request, exact materialization and current/stale/dropped header-only consumption checks are recorded for target/swap/encoder. No shared catalog/status adapter publishes these private changes; coordinator publication and affected-caller invalidation remain separate. The explicit body-only patch lives in worker fixes/dns-sd-ptr-encoder-error; worker/shared production sources remain unchanged. Other private TXT/SRV/NSEC and selector-helper changes are not installed in these PTR views. Prior source-bound seals remain historical. Final independent and fresh Eva→WP passes use identical frozen inputs; initial and final helper counts remain separate.

Every phase captures project/sibling inputs, task scripts/configs/views and all751 installed share files plus eight resolved tools; native coverage is the actual GCC-M consumed system headers before/after, not an exhaustive SDK or runtime-library identity theorem. Raw seven-column TSV bytes, continuations and duplicate multiplicity are preserved. Current RTE producer uses the corrected terminal-goal boundary; previous selector counter evidence remains immutable. Tests31+15 use contemporaneous captures. All published reviewed/accepted/certified flags remain false. Raw tool/strict/oracle failures and any solver variance are retained with exact argv/status/hash; no result is inferred from missing reports.


Run from a compatible CycloneTCP snapshot whose actual C/H match the bundled captured baseline. Use a fresh local15s diagnostic baseline for dnsSdResponderFormatPtrRecord, original enabled profile, and explicit paths. Do not copy old absolute command paths or load saved states. The private candidate contains complete source-bound repair text in contracts.py; materialize.py requires current sources to match captured-* and generates all105 exact views.

Formal setup: setup_portable.py accepts --tools --baseline --assets --views --materialization --out, with discover→headers→preflight phases and explicit --headers. --materialization points to the fresh materialize.py output/MATERIALIZED.json. It checks mapped primary-body differences and identical other units/preprocessing. Reuse_materialize.py plus reuse_portable.py discover/check and reuse_audit.py verify exact signature/parameter-normalized current/stale/dropped imports for the target, swapInt16 and dnsEncodeName. No private copy is treated as central publication or helper proof.

Native readiness source02/readiness.py accepts explicit --tools --baseline --assets --views --out, discover then check with --discovery. Its assets must be the final native-source02 directory, never the older fixture. Original/repaired/scoped source preprocessing differs only for the target C body; repaired/scoped match. Native source02/native.py then accepts those paths plus --headers and fresh --out. Planned195commands must actually complete; original and final native results are distinct. Source-bound controls require actual diagnostics rather than expected labels.

For formal replay, use final-tools/portable-driver/replay.py with --tools --baseline --assets --views --headers --preflight --consumption --native-assets --native-headers --decision --phase independent|combined --out. All paths are explicit. The portable copy removes only historical fix-record/materialization metadata capture roots, retaining complete assets/contracts.py and all actual C/H/model/header inputs; its emitted analyzer argv is checked against the frozen substantive driver. Preserve fresh identical input sets for both final modes; fixed90s wall,1s solver,par1. No caller/interface success is inherited. Emit-plan is preparation only.

The actual registration supplement has its own replay.py/diagnostic.c, with --tools --baseline --assets --views --old-headers --assessment --out --phase discover|check|native --kinds original,repaired,scoped --fixed-kinds repaired,scoped. Supply discovery via --headers and strict preparation via --preflight for native. It uses actual original extra responder/net units and an abort-only Goodbye boundary. Keep this explicit source profile separate from the main native fixture.

Read-only validate.py accepts explicit final phase, source, header, native-driver, baseline, expected and driver-dir paths; driver-dir can be the portable-driver directory. It regenerates exact plans, checks source/model/config/provider identities, raw schedules/CSV/negative-control/native facts and records solver/export differences without substituting historical verdicts. expect.py/capture_expect.py can create matched fresh expectations; historical expectations compare exact independent inventories only when both reports completed. history.py audits historical captures separately; it is not required for consuming fresh outputs. Do not overwrite any historical output. Captured selfcheck, portable regeneration, malformed audit and31policy/15feature tests are separate from mathematical proof evidence.

