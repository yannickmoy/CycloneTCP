# DHCPv6 zero-length option logging investigation

Both `dhcpv6DumpRapidCommitOption` and `dhcpv6DumpReconfAcceptOption` remain **investigate**; `reviewed`, `accepted`, and `certified` are false. This is a source-bound partial functional/memory investigation, not an accepted API/provider certificate. No production executable, installed model, shared feature configuration or central queue was changed. Raw failures, nonpositive controls and model/library boundaries are retained.

## Exact guarded candidate and source ordering

The captured profile enables IPv6 and DHCPV6 DEBUG (`DHCPV6_TRACE_LEVEL=5`), with actual no-RTOS helpers. Disabled or absent bodies are not the theorem. Both functions first read `option->length`, apply actual `ntohs`/`swapInt16`, and reject nonzero network length before accessing the eight-element `prefix` table or logging. The candidate requires only an object pointer and readable, initialized length field. It imposes `level<8` only when entry raw length is zero. It imposes no code/payload initialization, payload extent, writability, whole-object validity or separation. Arbitrary unused levels, including `UINT_MAX`, remain in the nonzero branch.

The rejected behavior proposes `ERROR_INVALID_OPTION`, no writes, termination and no exit. The zero behavior proposes only `NO_ERROR` on normal return, with logging effects, exits and termination left open. These clauses depend on the exact byte-swap helper and zero-equivalence arithmetic; finite exhaustive native length observations are not an independent mathematical proof. The technical object-pointer/entry-initialization premises remain explicit.

For zero length, actual `osSuspendAllTasks` runs before evaluation of `prefix[level]` and the fresh length read used as `fprintf` arguments. Argument evaluation order is unspecified; all arguments are evaluated before the real stream callback. The target does not read the option after `fprintf`; it resumes tasks then returns. No stdio success, callback-preservation, lifetime or frame theorem is assumed. The two empty no-RTOS helpers receive exactly matched C/H/private contracts and are independently scheduled. Existing endian/logger/IPv6 formatter/dispatcher contracts remain unchanged and retain their own limitations.

Actual `dhcpv6DumpOptions` is a distinct boundary. Its `level>=6` path uses both `prefix[level]` and `prefix[level+1]` before returning, including when data length is zero; level seven reaches index eight. Otherwise it checks the option header and payload bounds, reads code, dispatches, propagates helper errors, and rereads the live option length after successful return to advance. No general callback stability, lifetime, recursion or unsigned loop closure is inferred from the direct target. Its inherited weak modular contract is not an accepted provider for the caller result assertions.

## Independent, helper and caller evidence

Counts below refer to nonempty exported JSON schedules from successful commands only. Four-field identities `(goal, behavior, property, function)` and unique `(goal, behavior)` keys are preserved. Console termination/unreachable extras are recorded separately and never synthesized as exported goals. An empty, missing, malformed or failed-command export is nonpositive even if some diagnostic rows say Valid. Solver-result variance is allowed by the portable validator.

| Schedule | Valid / exported goals | RTE Valid / goals |
|---|---:|---:|
| formal/address-helper | 23/50 | 21/47 |
| formal/admitted-options-level | 0/2 | 0/0 |
| formal/array-logger | 7/16 | 5/9 |
| formal/endian-helper | 2/2 | 0/0 |
| formal/false-post-dhcpv6DumpRapidCommitOption | 0/1 | 0/0 |
| formal/false-post-dhcpv6DumpReconfAcceptOption | 0/1 | 0/0 |
| formal/independent-dhcpv6DumpRapidCommitOption | 18/25 | 5/7 |
| formal/independent-dhcpv6DumpReconfAcceptOption | 18/25 | 5/7 |
| formal/missing-Accept | 8/15 | 0/0 |
| formal/missing-Rapid | 8/15 | 0/0 |
| formal/network-zero-oracle | 5/6 | 0/0 |
| formal/proofOptionsDepthSix | 2/3 | 0/0 |
| formal/proofOptionsEmpty | 2/3 | 0/0 |
| formal/proofOptionsPair | 2/3 | 0/0 |
| formal/proofOptionsTruncated | 2/3 | 0/0 |
| formal/proofReadonlyRejected | 8/15 | 0/0 |
| formal/proofRejectedSparse | 10/17 | 0/0 |
| formal/proofZeroAccept | 6/6 | 0/0 |
| formal/proofZeroByteView | 3/6 | 0/0 |
| formal/proofZeroRapid | 6/6 | 0/0 |
| formal/scheduler-helper | 2/2 | 0/0 |

- formal/ordinary-options: {"wall_timeout": 120}; nonpositive incomplete_attempts.
- native/candidate-caller-run: {"not_run": true, "positive_evidence": false, "reason": "Strict whole-TU build failed; caller runtime/symbol/link/controls not run and nonpositive."}; nonpositive native_skipped.
- native/original-caller-run: {"not_run": true, "positive_evidence": false, "reason": "Strict whole-TU build failed; caller runtime/symbol/link/controls not run and nonpositive."}; nonpositive native_skipped.

False-post controls insert an exact global false ensures after terminates/exits and before behaviors, without changing body tokens. Missing-requirement controls distinguish NULL, uninitialized length and reached invalid level. A Valid expected-missing requirement is an ineffective exclusion control; an unproved false post alone is only a weak consistency check. The admitted dispatcher-level control has no target storage-exclusion claim. Exact goal rows, RTE counts, failure statuses and source hashes remain machine-readable.

| Finite actual-body fixture | Selected statuses | From statuses |
|---|---|---|
| formal/proofOptionsDepthSix | {"Dead": 132, "Valid": 23} | {} |
| formal/proofOptionsEmpty | {"Dead": 145, "Valid": 8} | {} |
| formal/proofOptionsPair | {"Dead": 97, "Valid": 65} | {"Valid": 1} |
| formal/proofOptionsTruncated | {"Dead": 141, "Valid": 12} | {} |
| formal/proofReadonlyRejected | {"Dead": 142, "Valid": 28} | {"Valid": 1} |
| formal/proofRejectedSparse | {"Dead": 142, "Valid": 28} | {"Valid": 1} |
| formal/proofZeroAccept | {"Dead": 134, "Valid": 29} | {"Valid": 1} |
| formal/proofZeroByteView | {"Dead": 134, "Valid": 29} | {"Valid": 1} |
| formal/proofZeroRapid | {"Dead": 134, "Valid": 29} | {"Valid": 1} |

Actual-body finite Eva/From is separate from independent WP and modular caller evidence. Seven-column CSVs retain literal multiline continuation text and duplicate rows, with full/raw/selected representations bound. `From`, assigns, RTE, Unknown, Invalid/unreachable and Dead properties remain distinct; Dead successors are not caller coverage. No missing function-pointer or alignment check becomes a positive theorem.

Full command warning matrix includes failed and successful stages.

- formal/address-helper: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "union_unsoundness": 4, "variadic_type_warnings": 2}
- formal/admitted-options-level: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/array-logger: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/endian-helper: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/false-post-dhcpv6DumpRapidCommitOption: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/false-post-dhcpv6DumpReconfAcceptOption: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/independent-dhcpv6DumpRapidCommitOption: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/independent-dhcpv6DumpReconfAcceptOption: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/missing-Accept: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/missing-Rapid: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/network-zero-oracle: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/ordinary-options: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/parse: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/parse-callers.c: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/parse-false-dhcpv6DumpRapidCommitOption: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/parse-false-dhcpv6DumpReconfAcceptOption: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/parse-negative.c: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/proofOptionsDepthSix: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/proofOptionsDepthSix-eva: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/proofOptionsEmpty: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/proofOptionsEmpty-eva: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/proofOptionsPair: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/proofOptionsPair-eva: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/proofOptionsTruncated: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/proofOptionsTruncated-eva: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/proofReadonlyRejected: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/proofReadonlyRejected-eva: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/proofRejectedSparse: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/proofRejectedSparse-eva: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/proofZeroAccept: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/proofZeroAccept-eva: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/proofZeroByteView: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/proofZeroByteView-eva: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/proofZeroRapid: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/proofZeroRapid-eva: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/scheduler-helper: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- parse/parse: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- parse/parse-callers.c: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- parse/parse-false-dhcpv6DumpRapidCommitOption: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- parse/parse-false-dhcpv6DumpReconfAcceptOption: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- parse/parse-negative.c: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}

## Native extraction, formatting and boundaries

The original complete debug translation unit fails strict native formatting in this measured profile: `PRIuSIZE="u"`, `sizeof(size_t)=8`, and the actual `DumpOptions` line 232 and unrelated logging line 789 pass `size_t` where `%u` expects `unsigned int`. Both original and candidate failures are preserved without warning suppression or a production fix. Frama inserts unsigned-int casts in these calls, so full-TU caller WP/Eva remains translated-call diagnostics. Native `PRIu16` expands to `u`, while the printed Frama target call uses `hu`; native/model formatting equivalence is not assumed.

Direct native observations instead compile a separately mapped unit containing the exact source preamble/declarations/feature guard, complete `prefix[8]` initializer, and both complete target definition spans in original source order. The original and candidate extracted units retain actual no-RTOS/endian bodies and libc, with strict diagnostics. No logging/provider replacement exists. Literal/comment-aware successful preprocessing compares native/private bodies and both extracted definitions against the full translation unit; source-span and raw byte hashes are retained. This is not whole-TU runtime closure or general equivalence across all address/alias contexts.

- native: {"accept_entries": 65549, "callbacks": 4, "checks": 262380, "rapid_entries": 65549, "real_stdio_errors": 2, "rejected": 131074, "resumes": 24, "suspends": 24, "zero": 18}

Planned positive direct checks cover every nonzero 16-bit raw length for both targets with unused `UINT_MAX` level, readonly and sparse rejected storage, zero at all levels zero through seven, readonly zero, real stream errors, and actual libc cookies that mutate length/code or free the option during output. Sparse frames inspect initialized length only, never uninitialized code bytes. Independent expected text, entry counts and lock counts discriminate execution. Direct callback-freeing observations do not cover the dispatcher's later length reread. Six candidate-only NULL/short-field/level controls are separate from both-view positive observations; sanitizer output is finite runtime evidence, not formal model validation.

Whole-TU caller native execution, symbol checks and level-seven/callback-free controls are conditional on the unchanged strict build. If that build fails they remain skipped/nonpositive, with no claimed caller runtime witness. No external/network reachability is claimed.

## Capture, preparation and replay

The automatic baseline is a fresh diagnostic run with 15-second limits; both targets timed out and its SDK fingerprint is empty. Every separate parse/formal/native phase starts under full capture of all 751 installed share files and 32,376 SDK/toolchain files, including `.drv`/`.gen`, actual generated config/Why3 inputs, source/header/driver bytes and resolved tools. Three inner and three outer captures plus the baseline are retained. This is not whole-host/dynamic-library/Python-module hermeticity.

A preparation assertion caught a stale inherited Eva-directory literal before any driver invocation. Exact rejected generator and partial driver bytes remain preserved, with the corrected preparation generator and map. No frozen execution record is invented for preparation. The two initial postprocessing readers and every final reader are mapped before invocation and captured contemporaneously; draft tool lineage is retained separately. The initial candidate was not refined or substantively retried.

Run from the snapshot's CycloneTCP directory. `run_baseline.py --assets ASSETS --out FRESH_BASELINE` creates its profile directly at that output. For fresh diagnostic/formal replay, use `capture_native_sdk.py --baseline BASELINE --assets PROFILE --child-out OUTPUT --out SDK_OUTPUT -- python3 PROFILE/run_zero.py --assets PROFILE --run BASELINE --out OUTPUT --phase parse` or `--phase all`. Native uses the same wrapper with `PROFILE/run_native.py`, without a phase switch. Substantive limits remain 120-second wall, one-second prover, one Frama-C/prover job. Use new output directories and current explicit baseline paths.

`validate_replay_final.py` is a read-only validator with explicit baseline/assets/phase/phase-assets/outer/output arguments. It emits a fresh summary without rerunning proofs/tests or checking central history/queue state. Separate archive tools check historical/current source lineage and preservation. Map readers before invocation with `run_reader.py`; copy only closed outputs with `copy_reader_output.py`. Exact intended and actual argv, wrapper/tool hashes, selected contracts, annotation patch against the captured dirty originals and all failure records are retained.

The annotation-only patch passes dry-run against the captured dirty originals. The31 policy and15 feature tests pass with stable inputs. These checks do not close target/model/helper/caller/domain gaps; target remains unaccepted.

The first final validator (final-validation-01) exited 1 with unchanged task inputs, reader and map. Its expected WP source list omitted the two strategy C units already present in the captured baseline/actual driver command. That failed reader and its partial outputs remain nonpositive. The fresh validator reconstructs the exact baseline C list using the actual callee-interface removal and target-replacement rules, checks both captured strategy files, and retains ordered argv comparison; it runs separately as final-validation-02. No proof/native execution was repeated, and no archive/check/test/render ran before this reader failure. Exact failure/tool hashes and continuation are in validator-correction.json and validator-correction-plan.json.
