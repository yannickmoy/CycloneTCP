# DHCPv6 IA Address option investigation

The sole target is `dhcpv6/dhcpv6_debug.c:dhcpv6DumpIaAddrOption:1`. Reviewed, accepted and certified remain false. This is source-bound functional memory/contract evidence, not general callback, recursion, library or caller closure. Production executable bodies and installed models are unchanged.

Both historical formal outer `inputs-after.json` and `sdk-after.json` were found truncated after the application restart. Their original bytes and historical stable status are preserved. Intact inner formal/model pairs may be analyzed, but full contemporaneous outer/SDK equality cannot be replay-verified. Failed recovery gate01 remains nonpositive; gate02 verifies current input identity at that later moment only. It does not reconstruct either file or retroactively close formal provenance. Native ran once afterward with its own complete contemporaneous capture.

## Candidate domain and actual source order

Every call reads the network-order length; lengths below 24 reject before payload, logging or level use. The candidate requires only an object pointer and readable initialized length for this branch, keeps arbitrary unused level/payload, and proposes conditional termination, no exits, no writes and ERROR_INVALID_OPTION. Actual ntohs versus the NTOHS specification macro has its own schedule.

The accepted branch caches a payload pointer. The header log precedes the real IPv6 formatter, which reads address words while finding its zero run and then formats to the actual shared static 40-byte buffer. Separate preferred-lifetime and valid-lifetime reads follow earlier logging callbacks. The final live option length is reread and reduced by 24 using size_t arithmetic before nested dispatch at level+1; its result is ignored. C argument evaluation order within a logging call is not strengthened.

Accepted entry requires readable initialized address, preferred lifetime and valid lifetime fields separately, rather than initialization of the flexible-array payload object. These requirements remain conservative: earlier callbacks can initialize fields, free them or change values. Entry initialization is not preservation. Reached trailing range/init is required only for nonempty trailing bytes when outer level is 5 or trailing size is at least four. Short trailing 1..3 at levels 0..4 reaches the actual nested header-size rejection before trailing data reads; full longer ranges remain conservative and not callback-stable.

Accepted level<6 is restricted, not recursive depth closure. Outer 5 sends nested 6 to prefix 6/7; outer 6 can send nested 7 to prefix 8 even with zero trailing length. Accepted normal-return NO_ERROR is only a conjecture if execution returns; no accepted termination, finite frame or successful provider is assumed. Code initialization, blanket writability/separation and output stability are not added.

## Formal, helper and ordinary caller evidence

| Schedule | Valid / exported goals | RTE Valid / goals |
|---|---:|---:|
| formal/address-helper | 23/50 | 21/47 |
| formal/admitted-options-level | 2/2 | 0/0 |
| formal/array-logger | 7/16 | 5/9 |
| formal/endian-helper | 4/4 | 0/0 |
| formal/false-post-dhcpv6DumpIaAddrOption | 0/1 | 0/0 |
| formal/independent-dhcpv6DumpIaAddrOption | 58/75 | 20/29 |
| formal/nested-level-oracle | 2/2 | 0/0 |
| formal/network-length-oracle | 7/7 | 0/0 |
| formal/proofAddressFixed | 3/10 | 0/0 |
| formal/proofDepthFive | 3/10 | 0/0 |
| formal/proofNestedError | 3/10 | 0/0 |
| formal/proofOptionsAddress | 2/3 | 0/0 |
| formal/proofOptionsEmpty | 2/3 | 0/0 |
| formal/proofReadonlyFixed | 3/10 | 0/0 |
| formal/proofShortTrailing | 3/10 | 0/0 |
| formal/scheduler-helper | 2/2 | 0/0 |
| formal/shrink-wrap-oracle | 2/2 | 0/0 |
| formal/trailing-oracle | 7/7 | 0/0 |

- formal/missing-Address: {"exit": 1}; nonpositive incomplete_attempts.
- formal/ordinary-options: {"wall_timeout": 120}; nonpositive incomplete_attempts.
- formal/proofReadonlyRejected: {"exit": 1}; nonpositive incomplete_attempts.
- formal/proofRejectedSparse: {"exit": 1}; nonpositive incomplete_attempts.
- formal/proofOptionsAddress-eva: {"exit": 1}; nonpositive eva_incomplete_attempts.
- native/candidate-caller-run: {"not_run": true, "positive_evidence": false, "reason": "Strict whole-TU build failed; caller runtime/symbol/link/controls not run and nonpositive."}; nonpositive native_skipped.
- native/original-caller-run: {"not_run": true, "positive_evidence": false, "reason": "Strict whole-TU build failed; caller runtime/symbol/link/controls not run and nonpositive."}; nonpositive native_skipped.

Only exit-0 nonempty strict exports contribute report inventories. Every historical formal inventory retains the lost outer/SDK provenance qualification; schema success is not a fully replay-verified certificate. Goal identities include function/property/goal/behavior, with unique goal/behavior and Boolean passed consistent with Valid. Translation aborts, incomplete exports, missing/empty reports and controls remain nonpositive. Successful diagnostic helper or modular caller schedules do not install successful providers. Actual no-RTOS, endian, IPv6 formatter, array logger and dispatcher bodies are separately selected under their existing model/interface qualifications.

| Finite actual-body fixture | Selected statuses | From statuses |
|---|---|---|
| formal/proofAddressFixed | {"Dead": 80, "Unknown": 7, "Valid": 114} | {"Valid": 2} |
| formal/proofDepthFive | {"Dead": 59, "Valid": 142} | {"Valid": 2} |
| formal/proofNestedError | {"Dead": 68, "Unknown": 16, "Valid": 118} | {"Valid": 2} |
| formal/proofOptionsEmpty | {"Dead": 175, "Valid": 9} | {} |
| formal/proofReadonlyFixed | {"Dead": 89, "Valid": 112} | {"Valid": 2} |
| formal/proofReadonlyRejected | {"Dead": 174, "Valid": 24} | {"Valid": 1} |
| formal/proofRejectedSparse | {"Dead": 174, "Valid": 24} | {"Valid": 1} |
| formal/proofShortTrailing | {"Dead": 85, "Valid": 116} | {"Valid": 2} |

Completed finite Eva/From is distinct from failed attempts and console dependency text. The ordinary Address and Empty fixtures use real DumpOptions; recursive missing-assigns errors, if encountered, remain failed caller runs with missing post-error exports, not closure. All seven CSV fields and multiline continuations/duplicates are retained. Dead or invalid/unreachable successors are not caller coverage. New formal callers and negative fixtures explicitly include limits.h and pass both-view strict GCC preflight; this does not repair the prior sealed IA_NA/TA fixture failures.

Full command warning matrix includes failed and successful stages.

- formal/address-helper: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "union_unsoundness": 4, "variadic_type_warnings": 2}
- formal/admitted-options-level: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/array-logger: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/endian-helper: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/false-post-dhcpv6DumpIaAddrOption: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "union_unsoundness": 1, "variadic_type_warnings": 2}
- formal/independent-dhcpv6DumpIaAddrOption: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "union_unsoundness": 1, "variadic_type_warnings": 2}
- formal/missing-Address: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "union_unsoundness": 1, "variadic_type_warnings": 2}
- formal/nested-level-oracle: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/network-length-oracle: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/ordinary-options: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "union_unsoundness": 1, "variadic_type_warnings": 2}
- formal/parse: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/parse-callers.c: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/parse-false-dhcpv6DumpIaAddrOption: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/parse-negative.c: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/proofAddressFixed: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "union_unsoundness": 1, "variadic_type_warnings": 2}
- formal/proofAddressFixed-eva: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/proofDepthFive: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "union_unsoundness": 1, "variadic_type_warnings": 2}
- formal/proofDepthFive-eva: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/proofNestedError: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "union_unsoundness": 1, "variadic_type_warnings": 2}
- formal/proofNestedError-eva: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/proofOptionsAddress: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/proofOptionsAddress-eva: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/proofOptionsEmpty: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/proofOptionsEmpty-eva: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/proofReadonlyFixed: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "union_unsoundness": 1, "variadic_type_warnings": 2}
- formal/proofReadonlyFixed-eva: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/proofReadonlyRejected: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "union_unsoundness": 1, "variadic_type_warnings": 2}
- formal/proofReadonlyRejected-eva: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/proofRejectedSparse: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "union_unsoundness": 1, "variadic_type_warnings": 2}
- formal/proofRejectedSparse-eva: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/proofShortTrailing: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "union_unsoundness": 1, "variadic_type_warnings": 2}
- formal/proofShortTrailing-eva: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/scheduler-helper: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/shrink-wrap-oracle: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/trailing-oracle: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- parse/parse: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- parse/parse-callers.c: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- parse/parse-false-dhcpv6DumpIaAddrOption: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- parse/parse-negative.c: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}

## Strict native boundary and finite observations

Whole-TU and source-exact dispatcher PRIuSIZE u / size_t64 failures remain unsuppressed. Frama inserts casts at those statements; corresponding whole-TU formal results are translated-call diagnostics. Failed actual caller builds skip their runtime, symbol and control stages. The direct extraction retains the exact original preamble, global prefix and complete target definition; the actual IPv6 formatter, endian and no-RTOS source bodies are compiled alongside it.

A separate named `native_boundary.c` calls the observer then aborts unconditionally for excluded nested dispatch. It is not a successful provider and is absent from formal units. Accepted prefixes require a shared flag set only after observer checks, plus SIGABRT; setup/assertion aborts do not satisfy that handshake. Both native views observed 73 rejected-length returns and 54 abort-handshake prefixes before dispatcher execution, including one outside-candidate level-six case, with 2159 checks each. Independent complete native capture does not repair formal provenance.

- native: {"abort_boundaries": 54, "checks": 2159, "excluded_depth_observations": 1, "formatter_entries": 54, "mutation_cases": 5, "prefix_observations": 54, "real_rejections": 73, "resumes": 216, "suspends": 216, "swap16": 509, "swap32": 108, "target_entries": 127}

Six literal IPv6 vectors and independent unsigned-long lifetime formatting check actual cookie output. Three scalar mutations after the header/address/preferred logs discriminate cached-pointer versus live-field reads; final shrink and earlier growth inspect the actual wrapped remaining-length argument. Readonly and fixed-only short-trailing cases remain scoped observations. Parent MAP_PRIVATE field checks and child initialized-byte comparisons are finite frame observations, not arbitrary alias/lifetime theorems.

Six excluded controls (NULL, short header, short address, short final lifetime storage, level seven and UINT_MAX) are separate from four admitted-entry callback frees. Header-free and short-address observations must bind the actual formatter zero-run READ2, not merely a target stack frame. Address/preferred/final frees must bind subsequent target lifetime READ4 or header READ2. Current/captured source hashes, literal lines, first reported fault, widths and numerical allocation intervals are retained. Load start and region-description address are distinct for cross-boundary reads; any mismatch stays nonpositive. No external reachability claim follows.

## Capture, replay and checks

The original fixed-15-second baseline is diagnostic and has no SDK fingerprint. Every separate parse/formal/native phase started full 751-share and 32,376-SDK/toolchain capture. Parse and native retain complete pairs; formal retains intact inner/model pairs but lost two outer/SDK after files. Original small stable statuses remain historical evidence only. Both losses, failed gate01, successful current-identity gate02 and independently closed native remain separately hash-bound. The legacy wrapper flag is retained literally; there is no retroactive baseline capture claim or all-host/dynamic-library/Python-module hermeticity. Historical common C/H annotation differences remain source-qualified. Prior 41,266 files and previous seals are preserved.

Use the explicit `intended-argv.json` with fresh roots and outputs. The substantive drivers are `primary/run_ia_address.py --assets PROFILE --run BASELINE --out OUTPUT --phase all` and `primary/run_native.py --assets PROFILE --run BASELINE --out OUTPUT`, wrapped by `capture_native_sdk.py`. Limits remain 120-second command wall, one-second prover and one job. There is no substantive retry/refinement or installed/production change.

The read-only `validate_replay.py` takes explicit --baseline, --assets, repeated --phase NAME=OUTPUT, --phase-assets NAME=PROFILE, --outer NAME=SDK_OUTPUT and fresh external --out. It checks ordered argv, report schema/identity, source-bound native/control evidence and full CSVs without rerunning proofs or tests or enforcing historical solver numerators. Default fresh replay requires intact after manifests. The explicit `--recovery formal=GATE02` option accepts only these exact historical loss hashes and preserves the provenance qualification; it never manufactures an after capture. Historical source/seal checks are separate. Every evidence reader is mapped and recorded before invocation. Draft predecessor/diffs, including the unexecuted inherited trailing-oracle-name correction, are preserved.

The annotation-only patch passes dry-run against the captured dirty originals. The31 policy and15 feature tests pass with stable inputs. These checks do not close target/model/helper/caller/domain gaps; target remains unaccepted.

The first checks reader (`checks-01`) exited 2 before argument parsing completed: the mapped command omitted required `--validation`. Its exact argv, log, unchanged-input capture and absent patch/test outputs remain preserved. The fresh `checks-02` uses the unchanged driver with that argument and supplies the first actual 31 policy and 15 feature tests. Validation/archive were not repeated; no proof/native rerun occurred.
