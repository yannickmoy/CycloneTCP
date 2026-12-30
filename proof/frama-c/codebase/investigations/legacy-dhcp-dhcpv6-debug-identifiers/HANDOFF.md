# DHCPv6 identifier logging investigation

Targets: `dhcpv6/dhcpv6_debug.c:dhcpv6DumpClientIdOption:1` and `dhcpv6DumpServerIdOption:1`. Both remain **investigate**, with `reviewed=false`, `accepted=false`, `certified=false`. This is a source-bound functional logging/memory investigation, not DUID decoding or a security claim. Captured production executable bodies and installed models are unchanged. No completed diagnostic is an accepted helper/provider.

## Exact source and candidate scope

Both functions always perform header logging, then call the actual byte-array logger and return `NO_ERROR` if execution returns normally. There is no wrong-length rejection. Entry code is unused. Each first logging expression reads `prefix[level]` and the network length before the real `fprintf` call. The array logging expression subsequently rereads the live network length and uses `prefix[level+1]` and the flexible-array payload pointer. The actual no-RTOS suspend/resume bodies are retained. Evaluation order among arguments is not invented.

The matched C/H/private candidate requires an object pointer, readable initialized length, `level<7`, and readable initialized entry payload only when entry network length is nonzero. Its zero/nonempty behaviors partition entry raw length and conjecture only normal-return `NO_ERROR`. It allows arbitrary writes/exits and does not promise termination, even for entry zero. Zero still logs, reaches both prefixes, rereads length and enters the array helper. No code initialization, whole-object writability, blanket separation or maximal allocation is required.

Entry payload initialization is conservative for legitimate callbacks that initialize/shrink before use, and insufficient for callbacks that free or grow storage. These are explicit admitted-domain holes, not rejected-precondition successes. No logging preservation/initialization bridge is added. The exact clauses and source order are in `initial-domain-map.json`, `source-order.json`, `primary/*.acsl` and the parsed contract archive.

The actual `debugDisplayArray` caches its pointer and size_t length. It logs a prefix before reading the first byte; each byte argument is read before that byte's logging callback. Subsequent logging uses the current global `stderr`, although the helper received a stream argument. Header changes during the helper do not alter its cached length. Target-derived lengths fit uint_t in this measured profile; the general helper's arbitrary size_t counter-wrap/termination boundary remains open. Actual endian/array/IPv6 formatter/dispatcher clauses are unchanged, and their fresh selected-body diagnostics do not close target call requirements.

## Evidence and model boundaries

| Schedule | Valid / exported goals | RTE Valid / goals |
|---|---:|---:|
| formal/address-helper | 23/50 | 21/47 |
| formal/admitted-options-level | 0/2 | 0/0 |
| formal/array-logger | 7/16 | 5/9 |
| formal/endian-helper | 2/2 | 0/0 |
| formal/false-post-dhcpv6DumpClientIdOption | 0/1 | 0/0 |
| formal/false-post-dhcpv6DumpServerIdOption | 0/1 | 0/0 |
| formal/independent-dhcpv6DumpClientIdOption | 14/19 | 8/11 |
| formal/independent-dhcpv6DumpServerIdOption | 14/19 | 8/11 |
| formal/length-counter-oracle | 9/9 | 1/1 |
| formal/missing-Client | 13/30 | 0/0 |
| formal/missing-Server | 13/30 | 0/0 |
| formal/network-length-oracle | 6/7 | 0/0 |
| formal/proofArrayZero | 3/4 | 0/0 |
| formal/proofClientBytes | 4/7 | 0/0 |
| formal/proofOptionsDepthSix | 2/3 | 0/0 |
| formal/proofOptionsEmpty | 2/3 | 0/0 |
| formal/proofOptionsPair | 2/3 | 0/0 |
| formal/proofOptionsTruncated | 2/3 | 0/0 |
| formal/proofReadonlyBytes | 4/7 | 0/0 |
| formal/proofReadonlyZero | 9/12 | 0/0 |
| formal/proofServerBytes | 4/7 | 0/0 |
| formal/proofZeroSparse | 9/12 | 0/0 |
| formal/scheduler-helper | 2/2 | 0/0 |

- formal/ordinary-options: {"wall_timeout": 120}; nonpositive incomplete_attempts.
- native/candidate-caller-run: {"not_run": true, "positive_evidence": false, "reason": "Strict whole-TU build failed; caller runtime/symbol/link/controls not run and nonpositive."}; nonpositive native_skipped.
- native/original-caller-run: {"not_run": true, "positive_evidence": false, "reason": "Strict whole-TU build failed; caller runtime/symbol/link/controls not run and nonpositive."}; nonpositive native_skipped.

Only successful, nonempty exports with unique two-field/four-field goal keys and consistent boolean `passed`/verdict values enter the table. Failed/interrupted exports remain hash-bound diagnostics. Console Terminating/Unreachable categories, if present, remain distinct from exported IDs. False-post and named missing-requirement controls are reported per exact clause; a Valid missing requirement is an ineffective exclusion control. No weakening/repair follows a failed control.

Full command warning matrix includes failed and successful stages.

- formal/address-helper: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "union_unsoundness": 4, "variadic_type_warnings": 2}
- formal/admitted-options-level: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/array-logger: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/endian-helper: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/false-post-dhcpv6DumpClientIdOption: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/false-post-dhcpv6DumpServerIdOption: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/independent-dhcpv6DumpClientIdOption: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/independent-dhcpv6DumpServerIdOption: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/length-counter-oracle: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/missing-Client: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "unsized_array_validity": 2, "variadic_type_warnings": 2}
- formal/missing-Server: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "unsized_array_validity": 2, "variadic_type_warnings": 2}
- formal/network-length-oracle: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/ordinary-options: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/parse: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/parse-callers.c: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/parse-false-dhcpv6DumpClientIdOption: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/parse-false-dhcpv6DumpServerIdOption: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/parse-negative.c: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/proofArrayZero: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/proofArrayZero-eva: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/proofClientBytes: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/proofClientBytes-eva: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/proofOptionsDepthSix: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/proofOptionsDepthSix-eva: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/proofOptionsEmpty: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/proofOptionsEmpty-eva: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/proofOptionsPair: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/proofOptionsPair-eva: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/proofOptionsTruncated: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/proofOptionsTruncated-eva: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/proofReadonlyBytes: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/proofReadonlyBytes-eva: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/proofReadonlyZero: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "unsized_array_validity": 4, "variadic_type_warnings": 2}
- formal/proofReadonlyZero-eva: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/proofServerBytes: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/proofServerBytes-eva: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/proofZeroSparse: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "unsized_array_validity": 4, "variadic_type_warnings": 2}
- formal/proofZeroSparse-eva: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/scheduler-helper: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- parse/parse: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- parse/parse-callers.c: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- parse/parse-false-dhcpv6DumpClientIdOption: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- parse/parse-false-dhcpv6DumpServerIdOption: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- parse/parse-negative.c: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}

The actual whole-TU `dhcpv6DumpMessage` and Authentication option PRIuSIZE `u` arguments are size_t64 on the captured native ABI and fail unchanged strict native compilation. Frama inserts unsigned-int casts. Whole-TU dispatcher WP/Eva is translated-call evidence, and native caller execution/symbol/negative-control stages are skipped after strict failure. Direct native units reconstruct the exact source preamble/global prefix and complete target definition spans in original order. Native/private/direct/whole body token checks require successful preprocessing. This does not establish native/Frama variadic-library equivalence. Actual stdio, weak array contracts, Typed packed/array initialization and any union/formatter warnings remain qualified.

## Finite callers, dependencies and native observations

| Finite actual-body fixture | Selected statuses | From statuses |
|---|---|---|
| formal/proofArrayZero | {"Dead": 159, "Valid": 10} | {} |
| formal/proofClientBytes | {"Dead": 124, "Valid": 56} | {"Valid": 1} |
| formal/proofOptionsDepthSix | {"Dead": 146, "Valid": 25} | {} |
| formal/proofOptionsEmpty | {"Dead": 159, "Valid": 10} | {} |
| formal/proofOptionsPair | {"Dead": 79, "Valid": 99} | {"Valid": 1} |
| formal/proofOptionsTruncated | {"Dead": 155, "Valid": 14} | {} |
| formal/proofReadonlyBytes | {"Dead": 124, "Valid": 56} | {"Valid": 1} |
| formal/proofReadonlyZero | {"Dead": 123, "Valid": 64} | {"Valid": 1} |
| formal/proofServerBytes | {"Dead": 124, "Valid": 56} | {"Valid": 1} |
| formal/proofZeroSparse | {"Dead": 123, "Valid": 64} | {"Valid": 1} |

Full seven-column CSVs retain multiline continuation text and duplicate records. Finite From/assigns rows, RTE, Unknown, Dead/unreachable and native observations remain separate. The actual empty array helper caller has unused NULL stream/prefix/data, but its modular frame/termination obligations are not supplied by an invented callee guarantee. Sparse/readonly direct callers and actual DumpOptions pair/empty/truncated/depth-six paths do not establish arbitrary dispatcher validity or callback preservation.

- native: {"array_entries": 134721, "checks": 710204, "client_entries": 67360, "header_shrink_callbacks": 131072, "mutation_cases": 6, "ordinary": 3638, "real_stdio_errors": 2, "redirect_cases": 2, "resumes": 579460, "server_entries": 67360, "suspends": 579460}

Both-view direct native positives use actual libc, no-RTOS/endian/array bodies, entry-only instrumentation and an independent uppercase hex/space/CRLF oracle. Ordinary cases cover all 256 one-byte values at seven levels, row and maximal-length boundaries at levels 0/6, actual mmap/mprotect readonly zero/17-byte objects, sparse zero headers, and real output-stream errors. All 65,536 header lengths per target use actual allocated and initialized 65,535-byte capacity and a real first-header shrink-to-zero callback. This is finite live-reread coverage, not unchanged-length payload logging for all lengths.

Six mutation cases distinguish header growth within capacity, helper-prefix payload mutation, and first-byte callback mutation after that byte argument was already read. Two real stderr-redirection cases distinguish the cached helper stream argument from later live global accesses. Frames inspect initialized length/payload only; code is inspected only after a callback initializes it. Exact source-predicted counters are checked against actual runs, not silently corrected.

Ten candidate-only excluded sanitizer controls cover NULL, short header, missing payload and prefix levels 7/UINT_MAX. Six separately classified admitted controls cover first-header freeing of a zero-length header (later target READ2), helper-prefix freeing of a one-byte payload (helper READ1), and header growth beyond the actual allocation (helper READ1). Actual source/width/region signatures, status and raw logs are preserved; a setup failure or unrelated assertion is not a successful witness. No ordinary caller/network/external reachability claim follows these controlled callbacks. In particular, the prior Elapsed direct-free survival does not transfer to these targets.

## Reproduction and integrity

`run_baseline.py --assets ASSETS --out FRESH_BASELINE` generates a fresh measured diagnostic profile. Both captured original baseline attempts timed out at 15 seconds and carry no native SDK fingerprint. Every separate parse/formal/native phase starts inside the full installed-share/native-SDK wrapper; all 751 installed files and 32,376 SDK files are captured. The legacy wrapper field is preserved literally and does not erase the actual per-phase capture. This is not whole-host/dynamic-library/Python-module hermeticity.

Use the explicit argv in `intended-argv.json`, replacing worker roots with fresh baseline/assets/output paths. Formal: `primary/run_identifiers.py --assets PROFILE --run FRESH_BASELINE --out FRESH_FORMAL --phase all`. Native: `primary/run_native.py --assets PROFILE --run FRESH_BASELINE --out FRESH_NATIVE`. Wrap each with `capture_native_sdk.py --baseline FRESH_BASELINE --assets PROFILE --child-out OUTPUT --out FRESH_SDK -- python3 DRIVER ...`. Limits remain 120-second command wall, one-second prover, one Frama-C/prover process. Do not reuse stale outputs or fabricate missing reports.

The read-only `validate_replay.py` accepts explicit `--baseline`, `--assets`, repeated `--phase NAME=OUTPUT`, `--phase-assets NAME=PROFILE`, `--outer NAME=SDK_OUTPUT`, and fresh external `--out`. It checks actual ordered argv, schema, goal identity, native evidence, full CSVs and stable captures without rerunning analysis/tests or enforcing historical solver numerators. Historical source/queue/seal checks are separate. Every evidence reader is mapped and recorded before invocation with `run_reader.py`; draft predecessor bytes and exact diffs remain archived. The closed-map/raw-map writers only pin hashes, not prove report correctness.

The dirty-baseline annotation patch and exact source/dependency hashes are in the archive and final manifest. The prior 38,261-file guard remains intact, including the preceding sealed Elapsed/Unicast bundle and external records. Historical four common C/H annotation differences from main remain explicit; they are not executable fixes or borrowed proof providers.

The annotation-only patch passes dry-run against the captured dirty originals. The31 policy and15 feature tests pass with stable inputs. These checks do not close target/model/helper/caller/domain gaps; target remains unaccepted.
