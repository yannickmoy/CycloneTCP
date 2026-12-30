# DNS-SD next tiebreaker record handoff

General readonly and borrowed-pointer candidate with guarded metadata only. One checked helper-frame/loop refinement; no executable change or added entry/helper requirements. Full safety/helper/caller/dependency/termination remain unresolved.

Reviewed, accepted and certified are false.
Result `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/result-dns-sd-next-tiebreaker.json` SHA256 `64bb9e46e3a6c987b2f57659c12af50ba3244cd1dbda3fc9a03fc3cae13e7f3e`.
Annotation-only candidate patch SHA256 `a6ae1377e735d17241aeb7ce33f4bf6e9b23a893b5fc7fa99c1f97ea018302a7`.

| Final phase / schedule | Completed | Valid / goals | RTE valid / goals |
|---|---:|---:|---:|
| independent/helper-swapInt16 | True | 2/2 | 0/0 |
| independent/helper-dnsParseName | True | 60/72 | 24/30 |
| independent/helper-dnsCompareEncodedName | False | incomplete/empty; announced 133 | not established |
| independent/helper-mdnsCompareName | False | incomplete/empty; announced 131 | not established |
| independent/helper-mdnsCompareRecord | False | incomplete/empty; announced 104 | not established |
| independent/helper-rte-dnsParseName | True | 24/30 | 24/30 |
| independent/helper-frames-dnsParseName | True | 24/24 | 0/0 |
| independent/helper-rte-mdnsCompareRecord | False | incomplete/empty; announced 59 | not established |
| independent/helper-frames-mdnsCompareRecord | True | 39/39 | 0/0 |
| independent/helper-false | True | 0/1 | 0/0 |
| independent/target-original | True | 27/51 | 25/47 |
| independent/target-full | True | 75/91 | 34/47 |
| independent/target-posts | True | 2/2 | 0/0 |
| independent/target-frames | True | 30/30 | 0/0 |
| independent/target-loop-flow | True | 7/8 | 0/0 |
| independent/target-rte | True | 34/47 | 34/47 |
| independent/target-calls | True | 0/2 | 0/0 |
| independent/target-false | True | 0/1 | 0/0 |
| independent/target-missingcountinit | True | 33/47 | 33/47 |
| independent/target-missinglengthinit | True | 34/47 | 34/47 |
| independent/helper-missingpacketinit | True | 24/30 | 24/30 |
| independent/caller-ns-original | True | 19/44 | 17/42 |
| independent/caller-ns-scoped | False | incomplete/empty; announced 56 | not established |
| independent/caller-ns-requires | True | 0/12 | 0/0 |
| independent/fixture-selectZero | False | incomplete/empty; announced  | not established |
| independent/fixture-selectOne | True | 3/11 | 0/1 |
| independent/fixture-callerLower | True | 1/4 | 0/0 |
| combined/combined-scoped-swapSmall | True | 2/2 | 0/0 |
| combined/combined-scoped-parserDepth | True | 6/6 | 0/0 |
| combined/combined-scoped-parserGuard | True | 10/10 | 0/0 |
| combined/combined-scoped-nameNull | True | 3/4 | 0/0 |
| combined/combined-scoped-recordClass | True | 50/55 | 0/0 |
| combined/combined-scoped-recordType | True | 50/55 | 0/0 |
| combined/combined-scoped-encodedDepth | True | 3/4 | 0/0 |
| combined/combined-scoped-selectZero | False | incomplete/empty; announced  | not established |
| combined/combined-scoped-selectGuard | False | incomplete/empty; announced  | not established |
| combined/combined-scoped-selectExhausted | False | incomplete/empty; announced  | not established |
| combined/combined-scoped-selectShortTag | True | 146/155 | 0/0 |
| combined/combined-scoped-selectShortRecord | True | 146/155 | 0/0 |
| combined/combined-scoped-selectPayloadReject | True | 148/159 | 0/0 |
| combined/combined-scoped-selectOne | True | 111/119 | 0/0 |
| combined/combined-scoped-selectThreshold | True | 72/79 | 0/0 |
| combined/combined-scoped-selectEqual | True | 72/80 | 0/0 |
| combined/combined-scoped-callerNull | True | 2/4 | 0/0 |
| combined/combined-scoped-callerZero | True | 173/182 | 0/0 |
| combined/combined-scoped-callerLower | True | 117/124 | 0/0 |
| combined/combined-scoped-callerHigher | True | 117/125 | 0/0 |

Finite From statuses below use each context’s Eva export once; helper requirements, inactive behavior and nonterminating/pruned outcomes qualify them.

- independent-Eva/eva-scoped-swapSmall: `{'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 0; nonterminating text False.
- independent-Eva/eva-scoped-parserDepth: `{'dnsParseName': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 2; nonterminating text False.
- independent-Eva/eva-scoped-parserGuard: `{'dnsParseName': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 2; nonterminating text False.
- independent-Eva/eva-scoped-nameNull: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 8; nonterminating text False.
- independent-Eva/eva-scoped-recordClass: `{'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 4; nonterminating text False.
- independent-Eva/eva-scoped-recordType: `{'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 4; nonterminating text False.
- independent-Eva/eva-scoped-encodedDepth: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 0; nonterminating text False.
- independent-Eva/eva-scoped-selectZero: `{'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 16; nonterminating text False.
- independent-Eva/eva-scoped-selectGuard: `{'dnsParseName': {'Valid': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 14; nonterminating text False.
- independent-Eva/eva-scoped-selectExhausted: `{'dnsParseName': {'Valid': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 14; nonterminating text False.
- independent-Eva/eva-scoped-selectShortTag: `{'dnsParseName': {'Valid': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 14; nonterminating text False.
- independent-Eva/eva-scoped-selectShortRecord: `{'dnsParseName': {'Valid': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 14; nonterminating text False.
- independent-Eva/eva-scoped-selectPayloadReject: `{'dnsParseName': {'Valid': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 16; nonterminating text False.
- independent-Eva/eva-scoped-selectOne: `{'dnsParseName': {'Valid': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 16; nonterminating text False.
- independent-Eva/eva-scoped-selectThreshold: `{'dnsParseName': {'Valid': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 16; nonterminating text False.
- independent-Eva/eva-scoped-selectEqual: `{'dnsParseName': {'Valid': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 12; nonterminating text False.
- independent-Eva/eva-scoped-selectMissingCount: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 18; nonterminating text True.
- independent-Eva/eva-scoped-selectMissingLength: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 18; nonterminating text True.
- independent-Eva/eva-scoped-selectMissingPacket: `{'dnsParseName': {'Dead': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 16; nonterminating text True.
- independent-Eva/eva-scoped-callerNull: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 12; nonterminating text False.
- independent-Eva/eva-scoped-callerZero: `{'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 34; nonterminating text False.
- independent-Eva/eva-scoped-callerLower: `{'dnsParseName': {'Valid': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 34; nonterminating text False.
- independent-Eva/eva-scoped-callerHigher: `{'dnsParseName': {'Valid': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 34; nonterminating text False.
- independent-Eva/eva-false-selectZero: `{'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 16; nonterminating text True.
- independent-Eva/eva-false-selectOne: `{'dnsParseName': {'Valid': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 16; nonterminating text True.
- independent-Eva/eva-false-selectThreshold: `{'dnsParseName': {'Valid': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 16; nonterminating text True.
- independent-Eva/eva-helperfalse-recordClass: `{'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 4; nonterminating text True.
- independent-Eva/eva-helperfalse-recordType: `{'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 4; nonterminating text True.
- independent-Eva/eva-missingcountinit-selectMissingCount: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 18; nonterminating text True.
- independent-Eva/eva-missinglengthinit-selectMissingLength: `{'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 16; nonterminating text True.
- independent-Eva/eva-missingpacketinit-selectMissingPacket: `{'dnsParseName': {'Dead': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 13; nonterminating text True.
- combined-Eva/combined-scoped-swapSmall: `{'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 0; nonterminating text False.
- combined-Eva/combined-scoped-parserDepth: `{'dnsParseName': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 2; nonterminating text False.
- combined-Eva/combined-scoped-parserGuard: `{'dnsParseName': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 2; nonterminating text False.
- combined-Eva/combined-scoped-nameNull: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 8; nonterminating text False.
- combined-Eva/combined-scoped-recordClass: `{'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 4; nonterminating text False.
- combined-Eva/combined-scoped-recordType: `{'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 4; nonterminating text False.
- combined-Eva/combined-scoped-encodedDepth: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 0; nonterminating text False.
- combined-Eva/combined-scoped-selectZero: `{'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 16; nonterminating text False.
- combined-Eva/combined-scoped-selectGuard: `{'dnsParseName': {'Valid': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 14; nonterminating text False.
- combined-Eva/combined-scoped-selectExhausted: `{'dnsParseName': {'Valid': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 14; nonterminating text False.
- combined-Eva/combined-scoped-selectShortTag: `{'dnsParseName': {'Valid': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 14; nonterminating text False.
- combined-Eva/combined-scoped-selectShortRecord: `{'dnsParseName': {'Valid': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 14; nonterminating text False.
- combined-Eva/combined-scoped-selectPayloadReject: `{'dnsParseName': {'Valid': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 16; nonterminating text False.
- combined-Eva/combined-scoped-selectOne: `{'dnsParseName': {'Valid': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 16; nonterminating text False.
- combined-Eva/combined-scoped-selectThreshold: `{'dnsParseName': {'Valid': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 16; nonterminating text False.
- combined-Eva/combined-scoped-selectEqual: `{'dnsParseName': {'Valid': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 12; nonterminating text False.
- combined-Eva/combined-scoped-callerNull: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 12; nonterminating text False.
- combined-Eva/combined-scoped-callerZero: `{'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 34; nonterminating text False.
- combined-Eva/combined-scoped-callerLower: `{'dnsParseName': {'Valid': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 34; nonterminating text False.
- combined-Eva/combined-scoped-callerHigher: `{'dnsParseName': {'Valid': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 34; nonterminating text False.

Completed combined goals are split by function and behavior. Overlap is recorded, never summed into a certificate.
Observed native positive runs: `{'case-original-plain-0': {'layout': [12, 10, 248, 64, 8, 16], 'matrix_lists': 96, 'matrix_calls': 864, 'early': 6, 'caller': 4, 'readonly': 1, 'stdout': 'LAYOUT header=12 record=10 service=248 message=64 nscount=8 instance=16\nMATRIX lists=96 calls=864\nEARLY cases=6 native_unused_poison_not_Eva_uninitialized\nCALLER cases=4 actual_ParseNsRecords_NULL_zero_A_AAAA\nREADONLY cases=1\n', 'log_sha256': '90b1a26ca959ed39b54ed4c50eb6ff6ead5bb14b0633364faeadbc8c959f201a'}, 'case-original-sanitized-0': {'layout': [12, 10, 248, 64, 8, 16], 'matrix_lists': 96, 'matrix_calls': 864, 'early': 6, 'caller': 4, 'readonly': 1, 'stdout': 'LAYOUT header=12 record=10 service=248 message=64 nscount=8 instance=16\nMATRIX lists=96 calls=864\nEARLY cases=6 native_unused_poison_not_Eva_uninitialized\nCALLER cases=4 actual_ParseNsRecords_NULL_zero_A_AAAA\nREADONLY cases=1\n', 'log_sha256': '90b1a26ca959ed39b54ed4c50eb6ff6ead5bb14b0633364faeadbc8c959f201a'}, 'case-scoped-plain-0': {'layout': [12, 10, 248, 64, 8, 16], 'matrix_lists': 96, 'matrix_calls': 864, 'early': 6, 'caller': 4, 'readonly': 1, 'stdout': 'LAYOUT header=12 record=10 service=248 message=64 nscount=8 instance=16\nMATRIX lists=96 calls=864\nEARLY cases=6 native_unused_poison_not_Eva_uninitialized\nCALLER cases=4 actual_ParseNsRecords_NULL_zero_A_AAAA\nREADONLY cases=1\n', 'log_sha256': '90b1a26ca959ed39b54ed4c50eb6ff6ead5bb14b0633364faeadbc8c959f201a'}, 'case-scoped-sanitized-0': {'layout': [12, 10, 248, 64, 8, 16], 'matrix_lists': 96, 'matrix_calls': 864, 'early': 6, 'caller': 4, 'readonly': 1, 'stdout': 'LAYOUT header=12 record=10 service=248 message=64 nscount=8 instance=16\nMATRIX lists=96 calls=864\nEARLY cases=6 native_unused_poison_not_Eva_uninitialized\nCALLER cases=4 actual_ParseNsRecords_NULL_zero_A_AAAA\nREADONLY cases=1\n', 'log_sha256': '90b1a26ca959ed39b54ed4c50eb6ff6ead5bb14b0633364faeadbc8c959f201a'}}`; 28 controls. Source-bound fault categories/geometry are in the native audit.
Policy31 and feature15 tests passed with separate contemporaneous captures. Counts: `{'assets': 5947, 'raw': 5625, 'input_manifests': 37, 'closed_manifests': 37, 'reports': 53, 'prior_verified': 178338}`.

# DNS-SD next tiebreaker record scope

The selected target is `dns_sd/dns_sd_responder_misc.c:dnsSdResponderGetNextTiebreakerRecord:1`. Original executable bodies and enabled features are unchanged. The matched C/H candidate requires readability and initialization only of query->dnsHeader and its nscount, with query->length guarded by nonzero count. It attempts no writes, a NULL result on entry zero count, and a NULL or same-base borrowed packet pointer. No global service, threshold, payload, full-object initialization, ownership or separation requirement is fabricated. General memory/call safety, precise returned-pointer dependencies, sortedness and termination remain open. `terminates false` and `exits true` do not establish termination or normal return.

Source order matters: loop conditions reread nscount through actual swapInt16; zero count avoids length/service/threshold. Nonzero count reads length before dnsParseName, even when offset is below the header. Parser failure exits before service access. The record pointer is formed before the fixed-header extent check, and rdlength is reread for subsequent checks and advancement. Unsigned arithmetic is not globally assumed nonwrapping. Matching uses instance/service/.local, then a strict greater-than threshold and the first minimum; equal duplicates retain the earlier candidate. Readonly threshold pointers can alias the query packet. The candidate does not enforce general service lifetime, so NULL/freed service controls are reached invalid-memory observations, not exclusions proved by unconditional entry requirements.

The sole substantive refinement adds `assigns nothing` to the actual mdnsCompareRecord C/H contract and a checked target loop with iteration range, empty-prefix and borrowed-prefix invariants, loop frame and variant. Target requirements/posts and all helper requirements are unchanged. Actual helper checks, invariant establishment/preservation, loop frame and variant remain obligations. The helper uses class/type early returns, raw memcmp sign semantics, and same-object pointer subtraction on name-typed record branches. Existing name/parser and libc contracts remain explicit dependencies. The exact affected consumer list requests coordinator publication/invalidation; private materialization and current/stale/dropped header checks are not shared publication. Other mDNS consumers outside this primary lease are not independently replayed here.

Independent WP is modular and fresh. Combined contexts execute actual helper bodies under Eva then run WP on the selected chain. Each combined JSON is split by function and behavior; a helper selected in WP may never have reached its body under that finite Eva context. Recursive parser/name calls may use default specifications, and bodyless strcpy/strlen/memchr/strncasecmp/memcmp/memcpy/memset semantics are assumptions. In particular strcpy model imprecision can leave the selector's own final result as NULL or a record, while a later fixture assertion narrows the surviving path; the latter does not prove a universal or positive successful path. Sparse initial Typed `Undefined array-size (uint8[])` failures belong to the selected chain with unresolved exact causal location. No Bytes, inlining, provider or initialization bridge is used in substantive runs.

The ordinary actual caller is dnsSdResponderParseNsRecords, including context-NULL, zero-count and type-order finite cases. General caller/helper/payload/cache and tieBreakLost effects remain separately open. Finite From rows are reported by function and exact status with nonvalid/Dead call requirements and surviving-path qualification; the target has no precise returned-pointer From clause. False controls require their exact named source post/alarm and own non-bottom return, not merely caller exit. Removed initialization requirements retain other clauses and parser loop initialization invariants, which can mask controls. Missing or zero-goal reports and unsupported checks are diagnostics; selected frame/post/loop schedules overlap and cannot be summed into a certificate.

Native original/candidate plain/sanitized builds use actual endian/parser/name/record/selector/caller units, with no wrappers or substitute providers. The independent serializer/decoder and ordering oracle check exact borrowed addresses, packet/query/service byte frames, equal duplicate tie order, in-packet thresholds, external class-only thresholds and a read-only mapping. These are captured compiler/ABI observations, including packed/flexible-array and struct-padding comparisons. The matrix uses two-byte rdata even for A/AAAA tags: it is structurally bounded generic or malformed/type-order evidence, not a valid address-record packet suite. Direct service strings do not establish registration/RFC validation. Unused native poison bytes differ from Eva uninitialized storage. Sanitizer controls bind their actual first fault, source/hash, reported operation width and allocation geometry; no exploit, network reachability, portable provenance/effective-type or ownership claim follows.

Earlier setup failures are preserved: unused assertion-only locals; native unistd macro/header order and one-byte typed allocation strict warning; and a literal normalized-contract mismatch caused by parsed parameter alpha-renaming. Corrections live in new fixtures/readers and exact lineages. Successful historical preparation commands are explicitly reused only where mapped; refined final readiness uses fresh actual view paths. All source/config/project model inputs, all 751 installed share files and resolved executables are frozen before and after each substantive phase. Native header scope is actual GCC -M dependencies, not all SDK/toolchain files or a libc runtime identity theorem. Historical baseline and assessment results are not final results. Reviewed, accepted and certified remain false.

The frozen producer counters use the narrow substring `_assert_rte_` and can omit a raw goal ending exactly `_assert_rte`. The final reader preserves and verifies those producer counters, then separately classifies explicit runtime properties and matches the raw goal boundary. Corrections identify each missed goal and report hash; total schedules/verdicts are unchanged. The supplementary frozen LEANin checker shares the old substring and is qualified. No shared tool, historical package or analyzer result is rewritten. Selected zero-RTE frame/post/loop results remain separate from runtime cuts and helper closure.

The measured profile has DNS_SD_RESPONDER_SUPPORT, MDNS_RESPONDER_SUPPORT, IPv4 and IPv6 enabled; recursion4, service/instance lengths32 and maximum message1232. NET_RTOS_SUPPORT is DISABLED and USE_NO_RTOS is present. Trace macros are absent, not explicit zero definitions. Typed logs also warn about the compiled MDNS_IPV6_MULTICAST_ADDR union at mdns_common.c:59; this does not mean the selected selector executes IPv6 address handling. Preserve that source-scoped model warning and Stronger/Degenerated hypotheses. Native ASCII case tests use the process default locale and do not close arbitrary locale/library-global semantics.


# Portable replay and read-only validation

Run from a matching CycloneTCP snapshot with sibling Common/CycloneCRYPTO/CycloneSSL and the captured tools/models. Use fresh output directories. `candidate03-assets` supplies captured C/H, generator and formal contexts; `views02` supplies expected generated bytes; `tools02` supplies shared runner primitives; `formal-source03` supplies the exact final independent/combined schedules; `native-source02` supplies the corrected unchanged native fixture and real-body driver. Final-tools contains portable materialization/readiness/consumption adapters and a read-only validator. No old saved state is loaded. Replayed results may differ; missing/timeouts/model errors remain local outcomes.

1. Generate a fresh matching diagnostic baseline for the exact primary identity using the recorded baseline recipe and feature configuration (15-second diagnostics, one job, one-second prover). Keep its actual profile and Why3 configuration. The baseline is not a certificate. Do not copy absolute main-tree commands from historical artifacts.
2. `materialize.py --assets ASSETS --expected-views BUNDLED_VIEWS --out VIEWS` checks all current source C/H against captured bytes, regenerates all seven views, and verifies token and exact generated-view hashes. Apply no changes to production files. `setup_portable.py` accepts `--tools TOOLS --baseline BASELINE --assets ASSETS --views VIEWS --materialization VIEWS/MATERIALIZED.json --out OUT --phase discover|headers|preflight`; the last two take `--headers` pointing to the immediately preceding closed dependency phase. This reproduces49 actual-M sets and106 zero-goal/strict/preprocessing checks with explicit current inputs.
3. `reuse_materialize.py --assets ASSETS --views VIEWS --out REUSE` creates two header-only callers for the selector, swapInt16, dnsParseName and mdnsCompareRecord under current/stale/dropped interfaces. `reuse_portable.py` uses `--tools --baseline --reuse --preflight --headers --out --phase discover|check` and `--discovery` for check. `reuse_audit.py --tools TOOLS --preflight PREFLIGHT --reuse REUSE_CHECK --out CONSUMPTION_AUDIT` compares exact clauses after positional parameter renaming derived from complete type-checked signatures. These are consumption checks, not independent proofs or central publication.
4. `native_readiness.py --tools TOOLS --baseline BASELINE --assets NATIVE_ASSETS --views VIEWS --out OUT --phase discover|check` (with `--discovery` for check) binds all28 actual-M sets and84 strict/preprocessing checks to the actual fixture and new view paths. No native program executes here. Preserve every diagnostic; no warning allowance is used.
5. The final `formal-source03/replay.py` accepts `--tools --baseline --assets --views --headers --preflight --consumption CONSUMPTION_AUDIT/CONSUMPTION.json --native-assets --native-headers --decision DECISION.json --out --phase independent|combined`. Run independent then combined in distinct fresh directories without changing any input. The reviewed final decision file binds the one helper-frame/loop refinement; both modes retain all original target requirements. Schedules are27 independent WP plus31 Eva, then20 fresh Eva→WP. Limits are90 seconds per command,1 second per prover, one prover. `--emit-plan PATH` emits exact argv without running analyses.
6. Run `native-source02/native.py --tools TOOLS --baseline BASELINE --assets NATIVE_ASSETS --views VIEWS --headers NATIVE_HEADERS --out NATIVE_OUT`. The128-command sequence rebuilds original/candidate plain/sanitized executables, hashes real consumed headers before/after, then executes finite positive and negative controls. Generic two-byte payloads with A/AAAA tags are malformed/type-order tests, not valid address payloads. Runtime counts and fault categories must come from this fresh run.
7. `validate.py` is read-only except its fresh `--out`. Supply explicit `--tools --baseline --assets --native-assets --native-headers --native-driver --views --headers --preflight --consumption --decision --independent --combined --native --expected --driver-dir --check-wp --out`. `--expected` is the published matched-source expectation record, not a substitute for fresh reports. It verifies source/profile/tool/model/header hashes, actual argv, exact nonempty completed schedules, unique goal/behavior plus function/property identities, strict passed/Valid consistency, all seven literal TSV fields and duplicate multiplicity, exact control sources and native evidence. Partial/failed exports remain diagnostic bytes, and solver verdict/export variance is reported. Independent completed inventories must match the source-bound expectation; combined inventories can change with Eva/prover outcomes.

`capture_expect.py`, `history.py`, `selfcheck.py`, `portable_selfcheck.py` and `run_tests.py` create separately captured evidence. History, tests, sealing and worker queue metadata are not performed by the fresh-output validator. Synthetic reader tests are explicitly labeled and never count as analyzer evidence. Captured policy31 and feature15 tests are tooling regressions, not function proofs. Prior source-bound packages and initial preparation failures remain immutable.

