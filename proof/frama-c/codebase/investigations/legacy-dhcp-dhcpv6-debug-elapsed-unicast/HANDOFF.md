# DHCPv6 Elapsed Time and Server Unicast logging investigation

Both targets remain `investigate`, with `reviewed=false`, `accepted=false` and `certified=false`. This is source-bound functional logging/return/memory/frame evidence, not acceptance of an arbitrary-callback API. No production executable, installed model, shared feature configuration or earlier sealed artifact was changed.

The task directory is `tmp/dhcpv6-debug-elapsed-unicast`. Selected private assets are `primary`; dirty-baseline original and candidate C/H views have executable-token identity. Only both target contracts and actual empty no-RTOS suspend/resume contracts change, matched in C/H/private declarations. All endian, IPv6 formatter, array logger and dispatcher contracts/statements remain unchanged and independently qualified. Direct native extraction preserves exact original preamble/includes, feature guard, prefix initializer and complete target definition spans in source order. It does not repair or bypass the full-TU caller's format failures as evidence of caller correctness.

## Exact theorem candidates and source order

Both functions always require readable/initialized `option->length` and an object pointer. Only raw length `HTONS(2)` for Elapsed or `HTONS(16)` for Unicast requires reached payload storage and `level < 7`. Rejected lengths preserve unused code, payload and arbitrary indentation values, including sparse length-only and readonly objects. Their candidate behavior claims no writes, termination, no exits, and `ERROR_INVALID_OPTION`. Raw/network equivalence is separately attempted with actual `ntohs`/`swapInt16`, not inherited from the earlier zero/byte options.

Elapsed requires its actual packed `uint16_t` payload field readable/initialized. The body reads it, calls `ntohs`, and evaluates promoted `int * 10` into `uint32_t` **before the first logging call**. In the measured 32-bit-int profile, the maximum 655350 is representable. The first header still rereads option length while preparing `fprintf` arguments; after that logging call, the direct target does not read option storage again. The independent scale oracle concerns this arithmetic expression only. Its result does not supply an initialization or endian-model bridge.

Unicast requires the actual eight IPv6 word fields readable/initialized at entry. It caches the address pointer, logs the header, then calls the real `ipv6AddrToString` while preparing the second logging call. First logging callbacks can change or free the storage before those word reads. Entry initialization is conservative for callback-initialized/nonreturning first calls and does not establish lifetime preservation. The admitted first-cookie-free control therefore differs from the direct Elapsed free observation. No callback-stability, separation, initialized-return-string or successful stdio provider is assumed.

Both accepted-entry behaviors assert only `NO_ERROR` on normal return, allow arbitrary effects/exits, and make no termination claim. Prefix bounds are conservative if logging never returns. Existing model cuts remain; no contract is promoted because a native fixture passes. Actual TRACE calls execute no-RTOS suspend, real `fprintf(stderr,...)`, and resume. Native versus Frama `PRIu16`/`PRIx16` spellings, static formatter buffer, union/packed reads, returned-pointer initialization and caller frames remain explicit boundaries.

The actual dispatcher checks bounds and dispatches codes 8 and 12, then rereads **live** option length after successful return. A direct Elapsed first-cookie-free success does not establish dispatcher lifetime safety. Depth-six logging/array and level-seven prefix-index boundaries are separately scoped. Its weak inherited clauses do not validate modular return assertions.

## Independent schedules and controls

Counts below use successful, nonempty exported JSON only: exact `(goal, behavior, property, function)` keys, unique `(goal, behavior)`, boolean passed flags and Valid agreement. Console Terminating/Unreachable categories are kept separately. Interrupted/error exports are hash-bound diagnostics even if they contain rows; missing/empty reports are nonpositive. No timeout increases, repeated schedules, source/model fixes or domain refinements were made.

| Schedule | Valid / exported goals | RTE Valid / goals |
|---|---:|---:|
| formal/address-helper | 23/50 | 21/47 |
| formal/admitted-options-level | 0/2 | 0/0 |
| formal/array-logger | 7/16 | 5/9 |
| formal/elapsed-scale-oracle | 10/10 | 2/2 |
| formal/endian-helper | 2/2 | 0/0 |
| formal/false-post-dhcpv6DumpElapsedTimeOption | 0/1 | 0/0 |
| formal/false-post-dhcpv6DumpServerUnicastOption | 0/1 | 0/0 |
| formal/independent-dhcpv6DumpElapsedTimeOption | 30/45 | 11/17 |
| formal/independent-dhcpv6DumpServerUnicastOption | 22/41 | 8/13 |
| formal/network-sixteen-oracle | 5/6 | 0/0 |
| formal/network-two-oracle | 5/6 | 0/0 |
| formal/proofElapsed | 3/7 | 0/0 |
| formal/proofFormatter | 2/3 | 0/0 |
| formal/proofOptionsDepthSix | 2/3 | 0/0 |
| formal/proofOptionsEmpty | 2/3 | 0/0 |
| formal/proofOptionsPair | 2/3 | 0/0 |
| formal/proofOptionsTruncated | 2/3 | 0/0 |
| formal/proofReadonlyPayload | 3/7 | 0/0 |
| formal/proofUnicast | 3/7 | 0/0 |
| formal/scheduler-helper | 2/2 | 0/0 |

- formal/missing-Elapsed: {"exit": 1}; nonpositive incomplete_attempts.
- formal/missing-Unicast: {"exit": 1}; nonpositive incomplete_attempts.
- formal/ordinary-options: {"wall_timeout": 120}; nonpositive incomplete_attempts.
- formal/proofReadonlyRejected: {"exit": 1}; nonpositive incomplete_attempts.
- formal/proofRejectedSparse: {"exit": 1}; nonpositive incomplete_attempts.
- native/candidate-caller-run: {"not_run": true, "positive_evidence": false, "reason": "Strict whole-TU build failed; caller runtime/symbol/link/controls not run and nonpositive."}; nonpositive native_skipped.
- native/original-caller-run: {"not_run": true, "positive_evidence": false, "reason": "Strict whole-TU build failed; caller runtime/symbol/link/controls not run and nonpositive."}; nonpositive native_skipped.

Global false posts are placed after termination/exits and before all behaviors; each is a weak negative control, not a model-consistency proof. Missing-requirement fixtures separately omit length storage/initialization, payload storage/initialization or reached prefix bounds. Named requirement results remain explicit; Valid on an intended missing clause is an ineffective control. The weak dispatcher level-seven fixture is admitted, not an excluded target input.

| Finite actual-body fixture | Selected statuses | From statuses |
|---|---|---|
| formal/proofElapsed | {"Dead": 150, "Valid": 48} | {"Valid": 1} |
| formal/proofFormatter | {"Dead": 145, "Valid": 42} | {} |
| formal/proofOptionsDepthSix | {"Dead": 164, "Valid": 25} | {} |
| formal/proofOptionsEmpty | {"Dead": 177, "Valid": 10} | {} |
| formal/proofOptionsPair | {"Dead": 55, "Unknown": 3, "Valid": 138} | {"Valid": 1} |
| formal/proofOptionsTruncated | {"Dead": 173, "Valid": 14} | {} |
| formal/proofReadonlyPayload | {"Dead": 107, "Unknown": 9, "Valid": 82} | {"Valid": 1} |
| formal/proofReadonlyRejected | {"Dead": 174, "Valid": 32} | {"Valid": 1} |
| formal/proofRejectedSparse | {"Dead": 174, "Valid": 32} | {"Valid": 1} |
| formal/proofUnicast | {"Dead": 110, "Unknown": 3, "Valid": 85} | {"Valid": 1} |

Actual-body Eva/From is finite. Full seven-column CSV reconstruction preserves literal multiline continuations and duplicate rows. RTE, assigns, From and Dead/invalid/unreachable successors are not interchangeable; Dead successors are not caller coverage. The formatter caller's literal `::` assertion is an open conjecture over its real body and existing weak contract.

Full command warning matrix includes failed and successful stages.

- formal/address-helper: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "union_unsoundness": 4, "variadic_type_warnings": 2}
- formal/admitted-options-level: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/array-logger: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/elapsed-scale-oracle: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/endian-helper: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/false-post-dhcpv6DumpElapsedTimeOption: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/false-post-dhcpv6DumpServerUnicastOption: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "union_unsoundness": 2, "variadic_type_warnings": 2}
- formal/independent-dhcpv6DumpElapsedTimeOption: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/independent-dhcpv6DumpServerUnicastOption: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "union_unsoundness": 2, "variadic_type_warnings": 2}
- formal/missing-Elapsed: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/missing-Unicast: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "union_unsoundness": 2, "variadic_type_warnings": 2}
- formal/network-sixteen-oracle: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/network-two-oracle: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/ordinary-options: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "union_unsoundness": 2, "variadic_type_warnings": 2}
- formal/parse: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/parse-callers.c: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/parse-false-dhcpv6DumpElapsedTimeOption: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/parse-false-dhcpv6DumpServerUnicastOption: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/parse-negative.c: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/proofElapsed: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/proofElapsed-eva: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/proofFormatter: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "union_unsoundness": 1, "variadic_type_warnings": 2}
- formal/proofFormatter-eva: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/proofOptionsDepthSix: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/proofOptionsDepthSix-eva: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/proofOptionsEmpty: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/proofOptionsEmpty-eva: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/proofOptionsPair: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/proofOptionsPair-eva: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/proofOptionsTruncated: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/proofOptionsTruncated-eva: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/proofReadonlyPayload: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "union_unsoundness": 2, "variadic_type_warnings": 2}
- formal/proofReadonlyPayload-eva: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/proofReadonlyRejected: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "union_unsoundness": 2, "variadic_type_warnings": 2}
- formal/proofReadonlyRejected-eva: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/proofRejectedSparse: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "union_unsoundness": 2, "variadic_type_warnings": 2}
- formal/proofRejectedSparse-eva: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/proofUnicast: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "union_unsoundness": 2, "variadic_type_warnings": 2}
- formal/proofUnicast-eva: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/scheduler-helper: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- parse/parse: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- parse/parse-callers.c: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- parse/parse-false-dhcpv6DumpElapsedTimeOption: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- parse/parse-false-dhcpv6DumpServerUnicastOption: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- parse/parse-negative.c: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}

## Native scope and real library boundaries

- native: {"accepted": 67428, "checks": 1003940, "elapsed_entries": 131120, "elapsed_free_positive": 1, "formatter_entries": 1852, "mutation_callbacks": 4, "real_stdio_errors": 2, "rejected": 131074, "resumes": 134870, "suspends": 134870, "unicast_entries": 67389}

Both original and annotated direct views use the original no-RTOS, endian and IPv6 formatter bodies, strict diagnostics, ASan/UBSan, real libc and entry-only instrumentation. Elapsed's finite matrix covers all 65536 values at level zero and seven named boundary values at each remaining level; this is not the full Cartesian product. Unicast covers 264 distinct address literals at seven levels, with expected strings independently generated by pinned Python `ipaddress`, including zero-run ties and width/address boundaries. Generator module/executable hashes and the exact literal header are retained; the production formatter is not its own oracle.

Sparse frames inspect initialized length/payload only. Actual mmap/mprotect readonly pages, read-only stream errors, exact output, entry/lock/formatter counts and cookie behavior are finite observations. No uninitialized code/padding frame is read. The candidate-only ten excluded controls are NULL, short header, short payload, level seven and UINT_MAX for each target; their actual sanitizer attribution remains separate from formal exclusion evidence.

Two Elapsed first-cookie mutations change payload/header but the second line uses the old cached scalar. Its additional successful first-cookie-free case makes no post-free option read or second free in the fixture. Two Unicast mutations affect the later formatter input. The one admitted Unicast free control starts with valid initialized 20-byte storage and frees it in first logging; attribution must identify the actual formatter's later word read. Neither a forced abort nor cleanup double-free can count as the control. No external/network reachability is claimed.

The unchanged complete debug TU retains original `PRIuSIZE` unsigned-int format versus 64-bit `size_t` errors. Frama inserts casts in those calls. Strict full-TU/caller build failure means all executable-dependent caller runs, symbols and controls stay skipped/nonpositive; direct native observations cannot replace them. The dispatcher free fixture is only conditional and is not reported as a runtime witness when its strict build fails.

## Provenance and replay

Fresh diagnostic baseline limits are 15 seconds; both target timeouts are diagnostics, not certificates. Its SDK fingerprint is empty. Each separate parse, formal and native phase is wrapped from its start by the full 751 installed-file and 32376 SDK/toolchain capture. The inherited `no_retroactive_primary_or_parse_capture` flag is historical schema; it does not mean these separate phases lacked capture. Full source/header/config/Why3/resolved-tool/actual-command inputs are retained. This is not whole-host, arbitrary Python-module or dynamic-library hermeticity.

All postprocessing readers are mapped before execution and record exact argv, reader/Python bytes and before/after task hashes. Four preflight reader histories include the closed-map producer; final validation, archive, checks and render are separate. The hash-only raw-map writer has its own capture and does not validate reports or become an extra read-only reader. Full raw files and source-bound failures remain preserved.

Replay from a private `CycloneTCP` snapshot with sibling `Common` using `run_baseline.py --assets ASSETS --out FRESH_BASELINE` (direct output root, no appended `run`). Use the mapped `capture_native_sdk.py` wrapper around `primary/run_elapsed_unicast.py --run FRESH_BASELINE --assets PROFILE --out FRESH_PHASE --phase parse|all`, then `primary/run_native.py` only after stable closure and pin rehash. Keep 120-second substantive wall, one-second prover and one prover/process. Exact commands are in `intended-argv.json` and the captured argv files.

Portable read-only validation is `validate_replay.py --assets ASSETS --baseline FRESH --phase NAME=OUTPUT --phase-assets NAME=PROFILE --outer NAME=SDK_OUTPUT --out FRESH_OUTSIDE_INPUTS`. It writes a new summary without rerunning proofs/native/tests or checking the main queue; solver-result variation is allowed. Historical seals/current-source checks remain in `audit_archive.py`. The annotated patch is against captured dirty originals, not upstream. Four historical common C/H annotation differences are reported separately from main-tree bytes.

The annotation-only patch passes dry-run against the captured dirty originals. The31 policy and15 feature tests pass with stable inputs. These checks do not close target/model/helper/caller/domain gaps; target remains unaccepted.

Final report, qualification, raw captures, exact source hashes and manifest remain worker-local. Coordinator alone handles integration; no target acceptance or new lease is implied by publication.
