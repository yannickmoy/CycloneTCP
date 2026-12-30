# DNS-SD additional records handoff

Matched C/H candidate with six guarded initial-field requirements and two early no-write behaviors. No substantive refinement or body/helper change. Later records/services/output safety, helper/caller/frame/dependency/termination remain unresolved.

Reviewed, accepted and certified are false.
Result `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/result-dns-sd-additional-records.json` SHA256 `a19c8a9fbf1b990e98649db9a5e6df000957afa856fcc96917a9d1a835bcf655`.
Annotation-only candidate patch SHA256 `d72da6dd2d27dc41b72f81f6fd08d09cac004cecf50e0133665f303183b79c7a`.

| Final phase / schedule | Completed | Valid / goals | RTE valid / goals |
|---|---:|---:|---:|
| independent/helper-swapInt16 | True | 2/2 | 0/0 |
| independent/helper-swapInt32 | True | 2/2 | 0/0 |
| independent/helper-dnsEncodeName | True | 80/83 | 37/37 |
| independent/helper-mdnsEncodeName | False | incomplete/empty; announced 59 | not established |
| independent/helper-dnsParseName | True | 60/72 | 24/30 |
| independent/helper-mdnsCompareName | False | incomplete/empty; announced 131 | not established |
| independent/helper-mdnsCheckDuplicateRecord | False | incomplete/empty; announced 102 | not established |
| independent/helper-dnsSdResponderFormatSrvRecord | False | incomplete/empty; announced 72 | not established |
| independent/helper-dnsSdResponderFormatTxtRecord | False | incomplete/empty; announced 62 | not established |
| independent/helper-rte-dnsParseName | True | 24/30 | 24/30 |
| independent/helper-frames-dnsParseName | True | 24/24 | 0/0 |
| independent/helper-rte-mdnsCheckDuplicateRecord | False | incomplete/empty; announced 92 | not established |
| independent/helper-frames-mdnsCheckDuplicateRecord | False | incomplete/empty; announced  | not established |
| independent/helper-rte-dnsSdResponderFormatSrvRecord | False | incomplete/empty; announced 70 | not established |
| independent/helper-frames-dnsSdResponderFormatSrvRecord | False | incomplete/empty; announced  | not established |
| independent/helper-rte-dnsSdResponderFormatTxtRecord | False | incomplete/empty; announced 57 | not established |
| independent/helper-frames-dnsSdResponderFormatTxtRecord | False | incomplete/empty; announced  | not established |
| independent/helper-false | True | 0/1 | 0/0 |
| independent/target-original | False | incomplete/empty; announced 123 | not established |
| independent/target-full | False | incomplete/empty; announced 211 | not established |
| independent/target-posts | False | incomplete/empty; announced  | not established |
| independent/target-frames | True | 88/88 | 0/0 |
| independent/target-rte | False | incomplete/empty; announced 119 | not established |
| independent/target-calls | True | 0/2 | 0/0 |
| independent/target-false | True | 0/1 | 0/0 |
| independent/target-no_context | True | 44/44 | 0/0 |
| independent/target-has_questions | True | 44/44 | 0/0 |
| independent/target-missingcontextinit | False | incomplete/empty; announced 119 | not established |
| independent/target-missingquestioninit | False | incomplete/empty; announced 119 | not established |
| independent/caller-mdnsResponderProcessQuery-original | False | incomplete/empty; announced 218 | not established |
| independent/caller-mdnsResponderProcessQuery-scoped | False | incomplete/empty; announced 230 | not established |
| independent/caller-mdnsResponderProcessQuery-requires | False | incomplete/empty; announced 17 | not established |
| independent/caller-mdnsResponderTick-original | False | incomplete/empty; announced 112 | not established |
| independent/caller-mdnsResponderTick-scoped | False | incomplete/empty; announced 124 | not established |
| independent/caller-mdnsResponderTick-requires | False | incomplete/empty; announced 12 | not established |
| independent/fixture-additionalNull | True | 6/9 | 0/0 |
| independent/fixture-additionalQuestions | False | incomplete/empty; announced  | not established |
| independent/fixture-additionalZero | False | incomplete/empty; announced  | not established |
| independent/fixture-additionalPtr | True | 10/23 | 4/12 |
| combined/combined-scoped-parserRoot | True | 10/10 | 0/0 |
| combined/combined-scoped-parserDepth | True | 6/6 | 0/0 |
| combined/combined-scoped-additionalNull | True | 143/149 | 0/0 |
| combined/combined-scoped-additionalQuestions | False | incomplete/empty; announced  | not established |
| combined/combined-scoped-additionalZero | False | incomplete/empty; announced  | not established |
| combined/combined-scoped-additionalInvalidName | True | 167/173 | 0/0 |
| combined/combined-scoped-additionalTruncatedRecord | True | 167/173 | 0/0 |
| combined/combined-scoped-additionalTruncatedData | True | 163/169 | 0/0 |
| combined/combined-scoped-additionalNoServices | True | 163/169 | 0/0 |
| combined/combined-scoped-additionalEmptyInstance | True | 163/169 | 0/0 |
| combined/combined-scoped-additionalEmptyService | True | 163/169 | 0/0 |
| combined/combined-scoped-additionalWrongType | True | 163/169 | 0/0 |
| combined/combined-scoped-additionalWrongClass | True | 163/169 | 0/0 |
| combined/combined-scoped-additionalPtr | True | 117/121 | 0/0 |
| combined/combined-scoped-additionalSrv | True | 117/121 | 0/0 |
| combined/combined-scoped-additionalTruncatedDataFilled | True | 165/171 | 0/0 |
| combined/combined-scoped-additionalNoServicesFilled | True | 165/171 | 0/0 |
| combined/combined-scoped-additionalEmptyInstanceFilled | True | 165/171 | 0/0 |
| combined/combined-scoped-additionalEmptyServiceFilled | True | 165/171 | 0/0 |
| combined/combined-scoped-additionalWrongTypeFilled | True | 165/171 | 0/0 |
| combined/combined-scoped-additionalWrongClassFilled | True | 165/171 | 0/0 |

Finite From statuses below use each context’s Eva export once; helper requirements, inactive behavior and nonterminating/pruned outcomes qualify them.

- independent-Eva/eva-scoped-parserRoot: `{'dnsParseName': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 2; nonterminating text False.
- independent-Eva/eva-scoped-parserDepth: `{'dnsParseName': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 2; nonterminating text False.
- independent-Eva/eva-scoped-additionalNull: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 53; nonterminating text False.
- independent-Eva/eva-scoped-additionalQuestions: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 53; nonterminating text False.
- independent-Eva/eva-scoped-additionalZero: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 53; nonterminating text False.
- independent-Eva/eva-scoped-additionalInvalidName: `{'dnsParseName': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 51; nonterminating text False.
- independent-Eva/eva-scoped-additionalTruncatedRecord: `{'dnsParseName': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 51; nonterminating text False.
- independent-Eva/eva-scoped-additionalTruncatedData: `{'dnsParseName': {'Dead': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 53; nonterminating text True.
- independent-Eva/eva-scoped-additionalNoServices: `{'dnsParseName': {'Dead': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 53; nonterminating text True.
- independent-Eva/eva-scoped-additionalEmptyInstance: `{'dnsParseName': {'Dead': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 53; nonterminating text True.
- independent-Eva/eva-scoped-additionalEmptyService: `{'dnsParseName': {'Dead': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 53; nonterminating text True.
- independent-Eva/eva-scoped-additionalWrongType: `{'dnsParseName': {'Dead': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 53; nonterminating text True.
- independent-Eva/eva-scoped-additionalWrongClass: `{'dnsParseName': {'Dead': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 53; nonterminating text True.
- independent-Eva/eva-scoped-additionalMissingContext: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 55; nonterminating text True.
- independent-Eva/eva-scoped-additionalMissingQuestion: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 55; nonterminating text True.
- independent-Eva/eva-scoped-additionalPtr: `{'dnsEncodeName': {'Valid': 3}, 'dnsParseName': {'Valid': 1}, 'swapInt16': {'Valid': 1}, 'swapInt32': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 10; nonterminating text False.
- independent-Eva/eva-scoped-additionalSrv: `{'dnsEncodeName': {'Valid': 3}, 'dnsParseName': {'Valid': 1}, 'swapInt16': {'Valid': 1}, 'swapInt32': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 8; nonterminating text False.
- independent-Eva/eva-scoped-additionalTruncatedDataFilled: `{'dnsParseName': {'Valid': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 51; nonterminating text False.
- independent-Eva/eva-scoped-additionalNoServicesFilled: `{'dnsParseName': {'Valid': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 51; nonterminating text False.
- independent-Eva/eva-scoped-additionalEmptyInstanceFilled: `{'dnsParseName': {'Valid': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 51; nonterminating text False.
- independent-Eva/eva-scoped-additionalEmptyServiceFilled: `{'dnsParseName': {'Valid': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 51; nonterminating text False.
- independent-Eva/eva-scoped-additionalWrongTypeFilled: `{'dnsParseName': {'Valid': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 51; nonterminating text False.
- independent-Eva/eva-scoped-additionalWrongClassFilled: `{'dnsParseName': {'Valid': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 51; nonterminating text False.
- independent-Eva/eva-false-additionalNull: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 53; nonterminating text True.
- independent-Eva/eva-false-additionalQuestions: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 53; nonterminating text True.
- independent-Eva/eva-false-additionalZero: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 53; nonterminating text True.
- independent-Eva/eva-helperfalse-parserRoot: `{'dnsParseName': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 2; nonterminating text True.
- independent-Eva/eva-missingcontextinit-additionalMissingContext: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 61; nonterminating text True.
- independent-Eva/eva-missingquestioninit-additionalMissingQuestion: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 53; nonterminating text True.
- combined-Eva/combined-scoped-parserRoot: `{'dnsParseName': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 2; nonterminating text False.
- combined-Eva/combined-scoped-parserDepth: `{'dnsParseName': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 2; nonterminating text False.
- combined-Eva/combined-scoped-additionalNull: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 53; nonterminating text False.
- combined-Eva/combined-scoped-additionalQuestions: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 53; nonterminating text False.
- combined-Eva/combined-scoped-additionalZero: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 53; nonterminating text False.
- combined-Eva/combined-scoped-additionalInvalidName: `{'dnsParseName': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 51; nonterminating text False.
- combined-Eva/combined-scoped-additionalTruncatedRecord: `{'dnsParseName': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 51; nonterminating text False.
- combined-Eva/combined-scoped-additionalTruncatedData: `{'dnsParseName': {'Dead': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 53; nonterminating text True.
- combined-Eva/combined-scoped-additionalNoServices: `{'dnsParseName': {'Dead': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 53; nonterminating text True.
- combined-Eva/combined-scoped-additionalEmptyInstance: `{'dnsParseName': {'Dead': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 53; nonterminating text True.
- combined-Eva/combined-scoped-additionalEmptyService: `{'dnsParseName': {'Dead': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 53; nonterminating text True.
- combined-Eva/combined-scoped-additionalWrongType: `{'dnsParseName': {'Dead': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 53; nonterminating text True.
- combined-Eva/combined-scoped-additionalWrongClass: `{'dnsParseName': {'Dead': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 53; nonterminating text True.
- combined-Eva/combined-scoped-additionalPtr: `{'dnsEncodeName': {'Valid': 3}, 'dnsParseName': {'Valid': 1}, 'swapInt16': {'Valid': 1}, 'swapInt32': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 10; nonterminating text False.
- combined-Eva/combined-scoped-additionalSrv: `{'dnsEncodeName': {'Valid': 3}, 'dnsParseName': {'Valid': 1}, 'swapInt16': {'Valid': 1}, 'swapInt32': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 8; nonterminating text False.
- combined-Eva/combined-scoped-additionalTruncatedDataFilled: `{'dnsParseName': {'Valid': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 51; nonterminating text False.
- combined-Eva/combined-scoped-additionalNoServicesFilled: `{'dnsParseName': {'Valid': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 51; nonterminating text False.
- combined-Eva/combined-scoped-additionalEmptyInstanceFilled: `{'dnsParseName': {'Valid': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 51; nonterminating text False.
- combined-Eva/combined-scoped-additionalEmptyServiceFilled: `{'dnsParseName': {'Valid': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 51; nonterminating text False.
- combined-Eva/combined-scoped-additionalWrongTypeFilled: `{'dnsParseName': {'Valid': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 51; nonterminating text False.
- combined-Eva/combined-scoped-additionalWrongClassFilled: `{'dnsParseName': {'Valid': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 51; nonterminating text False.

Completed combined goals are split by function and behavior. Overlap is recorded, never summed into a certificate.
Observed native positive runs: `{'case-original-plain-0': {'layout': [12, 10, 16, 248, 56, 7736], 'matrix_cases': 192, 'duplicate_repeats': 192, 'capacity_cases': 12, 'srv_failure_txt_success': 1, 'early_cases': 7, 'stdout': 'LAYOUT header=12 record=10 srv=16 service=248 context=56 iface=7736\nMATRIX192 INDEPENDENT_SERIALIZER192 REPEATED_DUPLICATE192\nCAPACITY12 SRV_FAILURE_TXT_SUCCESS1 FULL_PARTIAL_TAIL12\nEARLY7 UNUSED_POISON_FIELDS NO_HELPER_PROVIDER\n', 'log_sha256': '1f24fa3ec4e775602a203d8ed633933ab95b483204d54acc426b9638b499dfe3'}, 'case-original-sanitized-0': {'layout': [12, 10, 16, 248, 56, 7736], 'matrix_cases': 192, 'duplicate_repeats': 192, 'capacity_cases': 12, 'srv_failure_txt_success': 1, 'early_cases': 7, 'stdout': 'LAYOUT header=12 record=10 srv=16 service=248 context=56 iface=7736\nMATRIX192 INDEPENDENT_SERIALIZER192 REPEATED_DUPLICATE192\nCAPACITY12 SRV_FAILURE_TXT_SUCCESS1 FULL_PARTIAL_TAIL12\nEARLY7 UNUSED_POISON_FIELDS NO_HELPER_PROVIDER\n', 'log_sha256': '1f24fa3ec4e775602a203d8ed633933ab95b483204d54acc426b9638b499dfe3'}, 'case-scoped-plain-0': {'layout': [12, 10, 16, 248, 56, 7736], 'matrix_cases': 192, 'duplicate_repeats': 192, 'capacity_cases': 12, 'srv_failure_txt_success': 1, 'early_cases': 7, 'stdout': 'LAYOUT header=12 record=10 srv=16 service=248 context=56 iface=7736\nMATRIX192 INDEPENDENT_SERIALIZER192 REPEATED_DUPLICATE192\nCAPACITY12 SRV_FAILURE_TXT_SUCCESS1 FULL_PARTIAL_TAIL12\nEARLY7 UNUSED_POISON_FIELDS NO_HELPER_PROVIDER\n', 'log_sha256': '1f24fa3ec4e775602a203d8ed633933ab95b483204d54acc426b9638b499dfe3'}, 'case-scoped-sanitized-0': {'layout': [12, 10, 16, 248, 56, 7736], 'matrix_cases': 192, 'duplicate_repeats': 192, 'capacity_cases': 12, 'srv_failure_txt_success': 1, 'early_cases': 7, 'stdout': 'LAYOUT header=12 record=10 srv=16 service=248 context=56 iface=7736\nMATRIX192 INDEPENDENT_SERIALIZER192 REPEATED_DUPLICATE192\nCAPACITY12 SRV_FAILURE_TXT_SUCCESS1 FULL_PARTIAL_TAIL12\nEARLY7 UNUSED_POISON_FIELDS NO_HELPER_PROVIDER\n', 'log_sha256': '1f24fa3ec4e775602a203d8ed633933ab95b483204d54acc426b9638b499dfe3'}}`; 30 controls. Source-bound fault categories/geometry are in the native audit.
Policy31 and feature15 tests passed with separate contemporaneous captures. Counts: `{'assets': 4415, 'raw': 4134, 'input_manifests': 28, 'closed_manifests': 28, 'reports': 49, 'prior_verified': 204897}`.

# Additional record generation: source and theorem scope

The primary identity is dns_sd/dns_sd_responder_misc.c:dnsSdResponderGenerateAdditionalRecords:1 in the measured enabled DNS-SD, additional-record and mDNS/no-RTOS profile. AdditionalRecords caches interface->dnsSdResponderContext before inspecting response. A NULL cached context returns without response access; nonzero qdcount returns before reading context fields. Otherwise it reads context TTL, selects legacy cap/cache-flush behavior, caches the original host-representation answer count, scans only those answers and appends records. It forms the packed record pointer before the fixed-header extent check. The service loop reads instanceName[0] then serviceName[0] and does not check service state. A matching PTR invokes actual SRV then TXT even if SRV fails; matching SRV invokes TXT. All formatter statuses are ignored. Record rdlength, live descriptor/header pointers and service fields are reread after helper calls. Final arcount uses the live answer count minus the cached count, then ancount is restored through a reread header pointer. No lifetime, source-output alias or callback-preservation bridge is assumed.

The matched C/H candidate adds six guarded initial-field readability/initialization requirements and two early no-write behaviors, no_context and has_questions. It does not claim complete/disjoint behaviors, a bounded general assigns/From, a result-set postcondition or termination. Later context TTL, answer/counter accesses, services, packed records, formatting and writable output remain outside this partial contract's established safety domain. Therefore an undersized/freed context, NULL service list or readonly output is not excluded by an unconditional candidate entry requirement. Zero answers still read TTL and update counters; length and service storage can remain unused. Full-target RTE/calls/loop/frame outcomes must remain separate from selected early behavior/frame results.

Preparation revision01 was rejected for requires after exits before any scheduled goal. Revision02 reorders exactly the same intended clauses in C/H; helpers, executable bodies and fixtures remain unchanged. The failed20-command setup and fresh115-command successful setup remain distinct. This is a pre-analysis placement correction, not a substantive proof refinement or parsed-equivalence claim for the failed draft. Auxiliary direct-heredoc count/SyntaxError failures are recorded without reconstructing a contemporaneous standalone producer. No substantive refinement or production fix is selected in this batch.

Eight actual formal translation units include endian, encoder/parser, mdns name/duplicate/formatting and ordinary ProcessQuery/Tick bodies. Six native units retain real target/helper bodies with no wrappers or successful providers. All helper C/H/loop clauses are unchanged, including stronger parser payload-initialization requirements that may prune legitimate sparse storage contexts. Fully initialized packet counterparts are separate finite examples, not stronger target requirements. Standard libc contracts and recursive/default specification fallback remain explicit assumptions. Declaration-only UDP/NetBuffer, lock, network and other ordinary caller dependencies do not establish lifecycle or delivery closure. Prior private formatter repairs remain absent; prior results are historical, not imported certificates.

Final modular independent WP and fresh Eva-to-WP modes must use identical frozen source/config inputs; no load/save, inlining or Bytes in substantive modes. The original15-second diagnostic baseline alone saves its own freshly generated Eva state and loads exactly that state for its diagnostic combined attempt. Only completed rc0/no-timeout nonempty real exports receive strict goal accounting. Missing, timeout, model-failed and empty exports remain diagnostic. Exact goal/behavior/function/property identities and all seven literal CSV fields, continuations and duplicates are retained. Overlapping selected schedules are not disjoint partitions or a whole-function certificate. From statuses retain active/inactive behaviors, helper preconditions and surviving-path qualifications. False-post efficacy requires exact named source/alarm, own non-bottom endpoint evidence and no earlier invalid pruning; an empty void block or caller exit alone is insufficient. Missing initialization controls are evaluated separately from insensitive selected WP results.

The finite native fixture independently serializes PTR/SRV-triggered additions, compares the full backing array including partial tails, repeats duplicate checks, exercises valid-prefix capacity boundaries and early unused-field cases. A source-derived capacity case starts at1200: SRV can write a partial record and fail its host target extent, after which TXT can still succeed, yielding length1224 and one additional record. The real native oracle confirmed this ordering; it is not a network-delivery result or a newly inferred defect. The closed130-command native batch observed four positive runs, each192matrix/192duplicate repeats/12capacity/7early cases, plus18 memory and12 false controls. Source-bound faults include qdcount READ2 at offset4 in a one-byte/freed1240-byte allocation; TTL READ4 at36 in a one-byte/freed56-byte context; NULL-member faults for interface/message/service; readonly append WRITE-SEGV with no reported width; and direct encoder overlap WRITE1 past16 bytes. Original versus scoped target source lines differ only by annotation insertion. Native poison is initialized data, not Eva uninitialized storage. Packed objects, integer-converted freed-pointer controls and allocation geometry are captured compiler/ABI observations, not portable effective-type/provenance or general ownership theorems. Direct dnsEncodeName overlap is a separate helper control. There is no native ordinary-caller claim.

All751 installed-share files and resolved tools/config/project inputs are captured. Actual GCC-M native headers are consumed dependencies, not exhaustive SDK or runtime-library identity. Canonical source resolution, candidate revision, materialization and effective parsed C/H checks are recorded, with two current/stale/dropped header-only consumers per selected boundary. These private checks do not publish a reusable accepted contract centrally; the reverse-consumer request remains for coordinator publication/invalidation. Shared source/model/tool files remain unchanged. reviewed/accepted/certified=false.

The initial21-command assessment exported12 nonempty schedules, with7 timeouts and2 Typed undefined-array-size failures. Its no_context/has_questions schedules each proved44 frame parts, zero RTE. These are historical assessment outcomes; final modes are reported separately and never substitute or aggregate verdicts. Native01 remains the exact unchanged final original/scoped source/annotation/profile fixture, with its own closed8585-input capture; final formal captures have a different explicit metadata input set. Both capture families preserve all751 installed-share files.

The actual baseline front contains no generated callee-contracts.c translation unit. The private source set removes exactly three proof strategy units: proof/frama-c/codebase/strategies/dns_parse.c, proof/frama-c/strategies.c, proof/frama-c/core/strategies.c. This source-set choice and the eight actual units are recorded in each phase profile; no generated interface removal is inferred. Actual caller consumers are ProcessQuery at its legacy/immediate branches and Tick at its two pending queues, four call sites total. Their new candidate requirements need separate revalidation if published.


Generate a fresh local diagnostic baseline/profile and actual-M/strict/parsed-consumption setup. Use the bundled contracts and captured C/H with materialize.py; all generated views must match the bundled hashes. setup_portable.py accepts an explicit --materialization path and retains identical analyzer argv while avoiding worker-specific historical metadata roots. reuse_materialize/reuse_portable/reuse_audit regenerate current/stale/dropped two-caller header checks.

The byte-identical portable-driver/replay.py accepts explicit --tools, --baseline, --assets, --views, --headers, --preflight, --consumption, --native-assets, --native-headers, --decision and a fresh --out. Run --phase independent and --phase combined on the same frozen inputs. Native native.py accepts its explicit actual fixture/assets and dependency capture. Never replay historical absolute paths or saved states in a new checkout. The original maps remain immutable actual-command evidence.

The read-only validate.py accepts explicit final phase directories, original expected manifest, native driver and fresh output. It verifies source/config/provider/share hashes, exact plans, successful export identities/strict verdicts, all seven raw CSV fields, native source/geometry and helper/caller/control distinctions. Genuine solver-result variance is reported, not replaced with old outcomes. history.py separately verifies preparation failures, initial assessment and baseline fresh-state scope. Captured self-checks, portable setup checks and31policy/15feature tests are separate from proof. Local sealing records exact sources/assets/raw/input/prior manifests with reviewed/accepted/certified=false; central publication and acceptance remain separate.

