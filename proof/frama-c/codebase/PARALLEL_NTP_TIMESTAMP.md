# Parallel NTP timestamp and structural extension dumping

The coordinator replayed `ntpDumpTimestamp` and `ntpDumpNtsAeadExtension` with guarded private input contracts, matched annotations for actual empty no-RTOS helpers, and original source bodies. Both remain reviewed=false, accepted=false and certified=false. This checks formatting, memory and call contracts; it performs no cryptographic operation. Exact fresh outcomes follow below.

Timestamp requires readable initialized seconds/fraction fields separately, but fraction is read after intervening logging. It promises no output frame, termination or equality to entry values under logging aliases. Structural extension dumping returns without access below length8. At length>=8 it reads only nonceLength/ciphertextLength, then returns without logging if the argument is below8+decoded sum. Type and encoded extension length remain unused. Payload requirements apply only after the actual combined-size guard and cover exactly decoded bytes, not unused argument tails. Sparse malformed storage, unaligned packed objects and tiny payloads with SIZE_MAX arguments remain represented.

The measured size_t64/uint16 profile bounds the combined size by131078; each actual array length is at most65535. Length locals are saved before logging, while payload reads occur later. These arithmetic facts do not close generic array/stdio obligations or establish payload preservation. No new stream-alias scenario was executed, and earlier packet/extension observations remain context only.

Worker independent results were timestamp6/9 (runtime3/4), short40/40 (runtime15/15), quiet38/40 (runtime13/15) and field-domain15/22 (runtime12/15). Exact endian and empty OS helpers each close4 goals. The standalone array helper7/16 uses original no-frame OS contracts; refined array obligations appear only in the separate combined chain28/44. Timestamp combined12/15 remains separate too. Actual packet requirements time out without JSON; extension target-call cuts remain0/1,0/3,0/4. General logging, helper and ordinary caller closure remain open. Short/quiet scopes cannot be installed on ordinary well-formed payload calls.

The sole helper refinement annotates actual empty osSuspendAllTasks/osResumeAllTasks C/H bodies with no effects, termination and no exits. It applies only to the selected no-RTOS backend. The forced private os_port.h profile prevents quoted includes bypassing those declarations. All48 generated C/H token identities,24 formal preprocessing comparisons and25 native comparisons match within that explicit profile. Against the fresh baseline, four TUs differ in declaration/include order; only endian preprocessing is identical. Exact differences and12 selected function parameter/body-token checks are retained. This is not whole-preprocessor or all-function equivalence.

Finite From groups contain no target clauses. Helper totals are short0, quiet2, direct timestamp1, direct structural payload4, actual packet2 and actual extension6. The last group uses Frama-C transformed stdio and reaches the earlier native size_t/PRIu8 mismatch in the ordinary extension logger; it is not validation of defined original-C caller executions. False-post, missing-field, bad-domain and fault-pruned contexts remain separate. Typed packed-pointer limitations, skipped alignment/function-pointer checks and standard libc assumptions remain explicit.

Each of five native views checks50 direct timestamps,8 NULL short calls,4 sparse malformed exits,76 payload outputs and two ordinary caller calls, with four storage controls that abort under ASan/UBSan. Expected decimal values, decoded lengths, all hex bytes and16-byte output boundaries match original output. Finite checks do not prove initialization or scoped caller preconditions. Twenty of25 strict builds pass; all five debug builds retain the prior unrelated format mismatch. Diagnostic builds explicitly demote format warnings and disable unused-parameter warnings. No target/helper provider is substituted, and no native32 execution is claimed.

Historical candidate01 with original scheduler contracts and native01's missing-limits.h compile failure are preserved without aggregation. Fresh phases freeze source, headers, scripts, profiles, executable resolutions and all751 installed share files; native dependencies are re-enumerated. The coordinator adapter captures the actual shared baseline selection instead of assuming the worker directory layout. Historical SNTP annotation differences remain explicit and unconsumed. All31 policy and15 feature tests pass after import; production C/H stay unchanged.

See the [worker handoff](parallel-ntp-timestamp/WORKER_HANDOFF.md), [coordinator audit](parallel-ntp-timestamp/coordinator-review.json) and [machine record](parallel-ntp-timestamp-results.json). Replay the supplied formal coordinator adapter and native driver into fresh outputs under `model_freeze_all.py`, then run both read-only output/header auditors and the summary adapter. Historical `seal.py` depends on worker history and must not be used as a portable coordinator recorder.

The first coordinator summary stopped on a file-versus-directory argument error after the proof/native phases had completed. Its partial output is preserved; fresh summary02 uses the corrected audit directory and the same completed evidence. No proof or native replay was repeated for this correction.

The forced-header audit preserves a separate cross-workspace qualification: the three native fixture functions have different raw token hashes because six __assert_fail filename strings contain their respective workspace paths. Exact token comparison verifies those are the only differences in both caller preprocessing profiles. All production selected-function hashes and other audit fields match. Within each workspace, the baseline/forced-header selected definitions remain exactly equal; no cross-workspace raw caller identity is claimed.

| Schedule | Coordinator result | Runtime checks Valid/total |
|---|---:|---:|
| independent-timestamp-fields | 6/9 | 3/4 |
| independent-aead-short | 40/40 | 15/15 |
| independent-aead-quiet | 38/40 | 13/15 |
| independent-aead-fields | 15/22 | 12/15 |
| helper-endian | 4/4 | 0/0 |
| helper-array | 7/16 | 5/9 |
| helper-empty-locks | 4/4 | 0/0 |
| false-timestamp-fields-posts | 0/1 | 0/0 |
| false-aead-short-posts | 0/1 | 0/0 |
| false-aead-quiet-posts | 0/1 | 0/0 |
| caller-timestamp-fields-timestampValues | 2/4 | 0/0 |
| caller-aead-short-aeadShort | 3/3 | 0/0 |
| caller-aead-quiet-aeadMalformed | 8/10 | 3/5 |
| caller-aead-fields-aeadPayload | 5/11 | 3/5 |
| caller-aead-short-aeadBadShort | 5/8 | 3/5 |
| caller-aead-quiet-aeadBadQuiet | 7/10 | 3/5 |
| caller-timestamp-fields-actualPacket | 9/19 | 9/17 |
| caller-aead-fields-actualExtension | 4/9 | 4/7 |
| caller-aead-short-actualExtensionShort | 2/5 | 2/3 |
| caller-aead-quiet-actualExtensionMalformed | 4/9 | 4/7 |
| general-timestamp | 2/8 | 0/4 |
| general-aead | 9/21 | 7/15 |
| timestamp-real-helper-chain | 12/15 | 3/4 |
| aead-real-helper-chain | 28/44 | 17/24 |
| affected-packet-requirements | No JSON; announced 43 | Unavailable |
| affected-extension-aead-short-requirements | 4/10 | 0/0 |
| affected-extension-aead-quiet-requirements | 4/12 | 0/0 |
| affected-extension-aead-fields-requirements | 4/13 | 0/0 |

Each timestamp, short, quiet and payload-field scope remains separate. Empty helper schedules and missing reports supply no independent certificate.

Goal outcome differences: {}

Stage status differences: {}

Warning differences: {}
