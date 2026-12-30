# DHCPv6 IA_NA / IA_TA logging investigation

Targets: `dhcpv6/dhcpv6_debug.c:dhcpv6DumpIaNaOption:1` and `dhcpv6DumpIaTaOption:1`. Both remain **investigate**, with `reviewed=false`, `accepted=false`, `certified=false`. Production executable bodies and installed models are unchanged. This is functional field/logging/memory/frame work, with no DUID decoding, authentication or cryptographic objective. No earlier helper report is transferred as an accepted provider.

## Source order and exact candidate domain

Each target first checks the actual `ntohs(option->length)` against its packed fixed payload size: 12 bytes for IA_NA, 4 for IA_TA. A short length returns `ERROR_INVALID_OPTION` before prefix or payload access. Accepted branches cache only the payload pointer. Header logging precedes the IA ID read; IA_NA subsequently reads and logs T1 and T2 in separate statements. Each field read follows earlier real logging callbacks. The nested call then reads the live outer length again, subtracts the fixed size in size_t arithmetic and passes `level+1`. The nested return value is ignored. The outer normal-return result is `NO_ERROR` only if execution reaches that return.

Matched C/H/private clauses require an object pointer and readable initialized length globally. Accepted entry requires readable initialized fixed payload and `level<6`. Nonempty trailing storage is required readable/initialized only when the outer level is 5, or when there are at least four trailing bytes. At levels 0–4, one to three trailing bytes reach the actual nested header-size rejection before any trailing-byte read; those cases retain fixed-only storage. The full trailing extent/init requirement for longer options is conservative, not a minimal parser theorem. Fixed entry initialization is likewise conservative for callbacks that initialize data before its later read.

Conditional termination/exits and the rejected behavior's `assigns nothing`/error result use the entry raw-NTOHS predicate. The accepted behavior conjectures only normal-return zero, with arbitrary effects/exits and no termination guarantee. Actual endian/macro and width arithmetic are independently scheduled. Their correspondence is not assumed proved. No code initialization, whole-object writable requirement, blanket separation or callback preservation is imposed.

`level<6` is a proposed restricted domain, not a closed recursive-depth guarantee. Accepted outer level 6 would send nested level 7 to an actual dispatcher branch that evaluates `prefix[8]`, even with zero trailing length. Actual recursive paths, alias/lifetime changes and stdio behavior remain open. Callback shrink can make the live length smaller than the fixed size and produce a defined unsigned wrap in the subsequent size_t subtraction. Entry length/payload clauses cannot prevent that later mutation. Callback freeing can invalidate the next fixed-field read or final header read. These admitted-domain holes are distinct from rejected-precondition controls.

## Formal and caller evidence

| Schedule | Valid / exported goals | RTE Valid / goals |
|---|---:|---:|
| formal/address-helper | 23/50 | 21/47 |
| formal/admitted-options-level | 2/2 | 0/0 |
| formal/array-logger | 7/16 | 5/9 |
| formal/endian-helper | 4/4 | 0/0 |
| formal/nested-level-oracle | 2/2 | 0/0 |
| formal/network-length-oracle | 8/8 | 0/0 |
| formal/proofOptionsEmpty | 2/3 | 0/0 |
| formal/proofOptionsPair | 2/3 | 0/0 |
| formal/scheduler-helper | 2/2 | 0/0 |
| formal/shrink-wrap-oracle | 2/2 | 0/0 |
| formal/trailing-na-oracle | 7/7 | 0/0 |
| formal/trailing-ta-oracle | 7/7 | 0/0 |

- formal/false-post-dhcpv6DumpIaNaOption: {"exit": 4}; nonpositive incomplete_attempts.
- formal/false-post-dhcpv6DumpIaTaOption: {"exit": 4}; nonpositive incomplete_attempts.
- formal/independent-dhcpv6DumpIaNaOption: {"exit": 4}; nonpositive incomplete_attempts.
- formal/independent-dhcpv6DumpIaTaOption: {"exit": 4}; nonpositive incomplete_attempts.
- formal/missing-Na: {"exit": 4}; nonpositive incomplete_attempts.
- formal/missing-Ta: {"exit": 4}; nonpositive incomplete_attempts.
- formal/ordinary-options: {"exit": 4}; nonpositive incomplete_attempts.
- formal/proofDepthFive: {"exit": 4}; nonpositive incomplete_attempts.
- formal/proofNaFixed: {"exit": 4}; nonpositive incomplete_attempts.
- formal/proofNestedError: {"exit": 4}; nonpositive incomplete_attempts.
- formal/proofReadonlyFixed: {"exit": 4}; nonpositive incomplete_attempts.
- formal/proofReadonlyRejected: {"exit": 4}; nonpositive incomplete_attempts.
- formal/proofRejectedSparse: {"exit": 4}; nonpositive incomplete_attempts.
- formal/proofShortTrailingNa: {"exit": 4}; nonpositive incomplete_attempts.
- formal/proofShortTrailingTa: {"exit": 4}; nonpositive incomplete_attempts.
- formal/proofTaFixed: {"exit": 4}; nonpositive incomplete_attempts.
- formal/proofOptionsPair-eva: {"exit": 1}; nonpositive eva_incomplete_attempts.
- native/candidate-caller-run: {"not_run": true, "positive_evidence": false, "reason": "Strict whole-TU build failed; caller runtime/symbol/link/controls not run and nonpositive."}; nonpositive native_skipped.
- native/original-caller-run: {"not_run": true, "positive_evidence": false, "reason": "Strict whole-TU build failed; caller runtime/symbol/link/controls not run and nonpositive."}; nonpositive native_skipped.

Both independent initial target attempts aborted during WP translation with duplicate `IsInit` symbol definitions after unsized-array diagnostics, without exported target goals. These are model/translation failures, not zero-goal successes or body certificates. Other failed/interrupted exports remain hash-bound diagnostics. Successful nonempty schedules require unique two-field/four-field keys and consistent boolean `passed`/verdict values. Console termination/unreachable categories remain separate from exported goals.

Full command warning matrix includes failed and successful stages.

- formal/address-helper: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "union_unsoundness": 4, "variadic_type_warnings": 2}
- formal/admitted-options-level: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/array-logger: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/endian-helper: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/false-post-dhcpv6DumpIaNaOption: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2, "wp_duplicate_definitions": ["Definitions.Symbol:IsInit_S181"], "wp_internal_abort": true}
- formal/false-post-dhcpv6DumpIaTaOption: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2, "wp_duplicate_definitions": ["Definitions.Symbol:IsInit_S182"], "wp_internal_abort": true}
- formal/independent-dhcpv6DumpIaNaOption: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2, "wp_duplicate_definitions": ["Definitions.Symbol:IsInit_S181"], "wp_internal_abort": true}
- formal/independent-dhcpv6DumpIaTaOption: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2, "wp_duplicate_definitions": ["Definitions.Symbol:IsInit_S182"], "wp_internal_abort": true}
- formal/missing-Na: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2, "wp_duplicate_definitions": ["Definitions.Symbol:IsInit_S181"], "wp_internal_abort": true}
- formal/missing-Ta: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2, "wp_duplicate_definitions": ["Definitions.Symbol:IsInit_S182"], "wp_internal_abort": true}
- formal/nested-level-oracle: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/network-length-oracle: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/ordinary-options: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2, "wp_duplicate_definitions": ["Definitions.Symbol:IsInit_S181"], "wp_internal_abort": true}
- formal/parse: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/parse-callers.c: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/parse-false-dhcpv6DumpIaNaOption: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/parse-false-dhcpv6DumpIaTaOption: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/parse-negative.c: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/proofDepthFive: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2, "wp_duplicate_definitions": ["Definitions.Symbol:IsInit_S182"], "wp_internal_abort": true}
- formal/proofDepthFive-eva: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/proofNaFixed: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2, "wp_duplicate_definitions": ["Definitions.Symbol:IsInit_S181"], "wp_internal_abort": true}
- formal/proofNaFixed-eva: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/proofNestedError: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2, "wp_duplicate_definitions": ["Definitions.Symbol:IsInit_S182"], "wp_internal_abort": true}
- formal/proofNestedError-eva: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/proofOptionsEmpty: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/proofOptionsEmpty-eva: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/proofOptionsPair: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/proofOptionsPair-eva: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/proofReadonlyFixed: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2, "wp_duplicate_definitions": ["Definitions.Symbol:IsInit_S181"], "wp_internal_abort": true}
- formal/proofReadonlyFixed-eva: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/proofReadonlyRejected: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2, "wp_duplicate_definitions": ["Definitions.Symbol:IsInit_S182"], "wp_internal_abort": true}
- formal/proofReadonlyRejected-eva: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/proofRejectedSparse: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2, "wp_duplicate_definitions": ["Definitions.Symbol:IsInit_S182"], "wp_internal_abort": true}
- formal/proofRejectedSparse-eva: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/proofShortTrailingNa: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2, "wp_duplicate_definitions": ["Definitions.Symbol:IsInit_S181"], "wp_internal_abort": true}
- formal/proofShortTrailingNa-eva: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/proofShortTrailingTa: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2, "wp_duplicate_definitions": ["Definitions.Symbol:IsInit_S182"], "wp_internal_abort": true}
- formal/proofShortTrailingTa-eva: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/proofTaFixed: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2, "wp_duplicate_definitions": ["Definitions.Symbol:IsInit_S182"], "wp_internal_abort": true}
- formal/proofTaFixed-eva: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/scheduler-helper: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/shrink-wrap-oracle: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/trailing-na-oracle: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/trailing-ta-oracle: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- parse/parse: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- parse/parse-callers.c: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- parse/parse-false-dhcpv6DumpIaNaOption: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- parse/parse-false-dhcpv6DumpIaTaOption: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- parse/parse-negative.c: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}

The actual array, endian, formatter, dispatcher and no-RTOS bodies are separately scheduled with their existing qualifications. Helper proof results do not close target call requirements. False-post and missing-clause controls remain per-clause evidence: an unexpectedly Valid missing requirement is an ineffective exclusion, and an absent or failed export is nonpositive. There is no model/source/contract retry or initialization bridge.

| Finite actual-body fixture | Selected statuses | From statuses |
|---|---|---|
| formal/proofDepthFive | {"Dead": 147, "Valid": 87} | {"Valid": 2} |
| formal/proofNaFixed | {"Dead": 155, "Valid": 79} | {"Valid": 2} |
| formal/proofNestedError | {"Dead": 158, "Unknown": 12, "Valid": 65} | {"Valid": 2} |
| formal/proofOptionsEmpty | {"Dead": 207, "Valid": 12} | {} |
| formal/proofReadonlyFixed | {"Dead": 155, "Valid": 79} | {"Valid": 2} |
| formal/proofReadonlyRejected | {"Dead": 204, "Valid": 36} | {"Valid": 1} |
| formal/proofRejectedSparse | {"Dead": 204, "Valid": 36} | {"Valid": 1} |
| formal/proofShortTrailingNa | {"Dead": 151, "Valid": 83} | {"Valid": 2} |
| formal/proofShortTrailingTa | {"Dead": 173, "Valid": 61} | {"Valid": 2} |
| formal/proofTaFixed | {"Dead": 177, "Valid": 57} | {"Valid": 2} |

Of eleven planned Eva invocations, ten complete. The ordinary proofOptionsPair-eva run exits1 after deferred warning-as-error assigns:missing for recursive dhcpv6DumpOptions without assigns, then aborts with invalid user input. Its post-error CSV/full/selected exports are absent; console From text is diagnostic only, not completed caller/dependency coverage. No assigns/provider specification or recursion-limit change and no rerun.

The ten completed finite actual-body Eva/From runs include sparse and readonly rejection, fixed/readonly payloads, short trailing data, outer depth five, nested rejection ignored by the target, and the empty ordinary dispatcher fixture. The pair fixture remains the failed run described above. Full seven-column CSVs retain multiline continuation text and duplicates. From, assigns, RTE, Unknown, Dead/unreachable and native observations stay separate. A failed model translation or Dead successor is not ordinary caller coverage.

## Strict native boundary and finite observations

The actual dispatcher itself has the unchanged PRIuSIZE `u` / size_t64 mismatch at its max-depth logging call. The whole TU also retains the Authentication-option mismatch. Both original/candidate full-TU and source-exact dispatcher-plus-target extractions fail strict native format checks. Frama inserts casts; whole-TU WP/Eva remains translated-call evidence. No warning suppression, format fix or successful dispatcher substitute is used. Full caller programs and their executable-dependent controls are skipped when the strict build fails.

Unexpected original/candidate formal callers.c strict syntax fails at UINT_MAX (missing limits.h), separately from expected PRIuSIZE whole-TU/dispatcher failures. These stages remain nonpositive; separately compiled native.c finite returns/prefixes cannot repair caller syntax or native equivalence. No source/include fix or rerun. The exact error locations are callers.c:8:28 and callers.c:17:36 in proofRejectedSparse and proofReadonlyRejected; both logs and captured source/argv are retained. The wrapper completed and closed its capture after recording these failures; its exit 0 does not imply every stage passed.

Direct native units retain exact original preamble, prefix initializer and complete target definition spans. They link actual no-RTOS/endian/libc bodies and a separately named **abort-only nested-dispatch exclusion**. That exclusion never returns success. The direct `dhcpv6DumpOptions` symbol is this boundary, not the actual dispatcher. Its received arguments and initialized frame are checked before setting a shared handshake and aborting. The parent must observe both that handshake and SIGABRT; an unrelated setup/assertion abort is not a successful prefix observation. The final reader binds the exact boundary body, compile inputs, assertion linkage and fixture protocol.

- native: {"abort_boundaries": 106, "checks": 3730, "excluded_depth_observations": 2, "mutation_cases": 8, "na_entries": 91, "prefix_observations": 106, "real_rejections": 50, "resumes": 320, "suspends": 320, "swap16": 368, "swap32": 214, "ta_entries": 65}

Only the 50 planned rejected-length calls can supply real target-return observations: 48 sparse cases across levels 0/7/UINT_MAX, plus two actual mmap/mprotect readonly short headers. Accepted-prefix observations, when their runs succeed, end at the exclusion. The planned 106 prefixes include scalar vectors at levels 0–5, trailing-length boundaries through 65535, readonly fixed payloads, fixed-only storage with three trailing bytes, eight real callback mutations, and two explicitly outside-candidate outer-level-six cases. Source-predicted counters are checked against actual runs rather than silently corrected. Shared counter updates occur in the child before waitpid returns to parent checks.

The independent scalar text oracle uses literal labels/indentation and unsigned-long formatting of explicitly selected 32-bit values. Child frames compare complete initialized bytes after intended mutation; parent frames check original fields in private mappings. Header/IAID/T1 callback mutation exposes the next field's read order. Final-field shrink and header growth are recorded only as live arguments reaching the abort boundary. Neither is an actual dispatcher execution, depth/OOB diagnosis, underflow-safety result or accepted normal-return theorem.

Ten candidate-only excluded controls cover NULL, short header, fixed payload one byte short, level 7 and UINT_MAX. Six admitted freeing controls target the actual next IAID/T1/T2 read or final live header read before the exclusion. Each outcome is bound to the exact expected source hash/literal/line, actual top ASan fault frame or first UBSan diagnostic, width and allocation region. A target name merely appearing elsewhere in a stack is insufficient. Mismatches and assertion/boundary/setup failures remain nonpositive. No callback or external/network reachability theorem follows these finite controls.

## Integrity and replay

The fresh original baseline uses fixed 15-second diagnostic limits and timed out for both targets; its native SDK fingerprint is empty. Separate parse/formal/native phases start inside full 751-file installed-share and 32,376-file native SDK captures. The historical wrapper flag is retained literally without retroactively claiming baseline SDK capture. This is not whole-host/dynamic-library/Python-module hermeticity.

Reproduce the measured profile using `run_baseline.py --assets ASSETS --out FRESH_BASELINE`. Use the explicit mapped argv in `intended-argv.json`, replacing worker roots with fresh paths. Formal: `primary/run_ia.py --assets PROFILE --run FRESH_BASELINE --out FRESH_FORMAL --phase all`. Native: `primary/run_native.py --assets PROFILE --run FRESH_BASELINE --out FRESH_NATIVE`. Each is wrapped by `capture_native_sdk.py --baseline FRESH_BASELINE --assets PROFILE --child-out OUTPUT --out FRESH_SDK -- python3 DRIVER ...`. Limits remain 120-second command wall, one-second prover and one Frama-C/prover process. Whole/dispatcher strict failures and executable-dependent skips are expected nonpositive outputs, not permissions to weaken compilation.

`validate_replay.py` is read-only with explicit `--baseline`, `--assets`, repeated `--phase NAME=OUTPUT`, `--phase-assets NAME=PROFILE`, `--outer NAME=SDK_OUTPUT`, and fresh external `--out`. It checks actual ordered argv, report identity/schema, source-bound native outcomes and full CSVs without rerunning analysis/tests or requiring historical solver numerators. Historical source/seal checks are separate. Every evidence reader is mapped and recorded before invocation. Validator v1 remains preserved; v2 strengthens actual fault-site attribution. V3 separately classifies the unexpected caller syntax failures and uses numeric read-start, width and [base,end) geometry. For four overflow controls the load starts inside storage, while ASan reports the first invalid address at end; those addresses are recorded separately. No native/source control is rerun or repaired. An unexecuted draft lineage JSON's literal trailing escape and its corrected serialization are preserved separately; this was not an evidence-reader execution or an analysis retry.

The 39,755-file prior guard includes the sealed Identifier bundle and its external records. Exact source/dependency hashes, dirty-baseline annotation patch, original/candidate/direct/dispatcher identities and complete tool predecessor/diff history are archived. Historical four common C/H annotation differences from main remain explicit. No production executable/model bytes changed.

The annotation-only patch passes dry-run against the captured dirty originals. The31 policy and15 feature tests pass with stable inputs. These checks do not close target/model/helper/caller/domain gaps; target remains unaccepted.
