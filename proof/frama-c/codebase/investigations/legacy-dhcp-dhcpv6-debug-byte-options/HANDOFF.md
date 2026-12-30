# DHCPv6 Preference / Reconfigure Message option investigation

Both targets remain `investigate`, with `reviewed=false`, `accepted=false`, and `certified=false`. This is a source-bound partial investigation of `dhcpv6DumpPreferenceOption` and `dhcpv6DumpReconfMessageOption`, under the measured IPv6-enabled, DHCPv6 DEBUG, no-RTOS profile. No executable production statement, feature, installed model or helper implementation was changed. No earlier helper or zero-option result is accepted as a provider here.

The actual functions reject any network length other than the one-byte payload structure size before reading a prefix or payload or logging. Accepted calls cache the payload pointer, log the header, then read the byte as an argument to a second logging call. The byte is not cached before the first call. Both `prefix[level]` and `prefix[level+1]` are reached; the array contains eight entries. `uint_t` addition wraps, and the candidate guards accepted entries with `level<7`. The Reconfigure Message byte is arbitrary, including values outside DHCPv6 message-type enumerators. Direct targets never read `option.code`.

The entry-only candidate requires `object_pointer(option)` and readable/initialized length on all calls. Only raw `HTONS(1)` entries require one readable/initialized payload byte and `level<7`. Rejected entries permit sparse/read-only storage and arbitrary unused code, payload and level, including `UINT_MAX`. Their contract proposes termination, no exits, no writes and `ERROR_INVALID_OPTION`. Accepted entries propose only `NO_ERROR` on normal return, with effects/exits unconstrained and no termination guarantee. Exact clauses are matched at C definition, public declaration and private prototype; see `initial-domain-map.json` and the selected `.acsl` files.

Entry payload initialization is conservative: it excludes otherwise legitimate execution that initializes the byte in the first logging callback or exits before the later read. It also fails to preserve lifetime across a returning callback. Freeing valid initialized entry storage during the first `fprintf` is admitted by all candidate preconditions; the subsequent cached payload read is unsafe. The mapped native control tests that boundary separately from ten excluded-input controls. Neither an entry assumption nor finite native observations establish a minimal/general callback theorem or external reachability. No initialization, stream-preservation, malloc-success or clock bridge was introduced.

Actual no-RTOS suspend/resume and byte-swap bodies are independently selected. The fresh raw/network-one oracle calls actual `ntohs` and compares its result with `HTONS(1)`; prior raw-zero evidence is not transferred. Existing `debugDisplayArray`, `ipv6AddrToString`, `dhcpv6DumpOptions` and library/model contracts remain explicit dependencies. The ordinary dispatcher reads code and length, dispatches, propagates helper errors, and rereads the live option length after successful return to advance. At depth at least six it logs and calls the array logger; its `prefix[level+1]` gap is separate from target-domain exclusions.

The fixed formal schedule contains independent target/helper attempts, modular fixtures, actual-body Eva/From contexts, named missing requirements and global false-post controls. Reports count only successful nonempty exports with unique two-field and full four-field goal identities and Boolean `passed` consistent with `Valid`. Failed/interrupted exports, empty schedules, user/model errors and absent JSON remain diagnostics. Console special categories are separate from exported obligations. Solver variance is allowed by the portable reader.

| Schedule | Valid / exported goals | RTE Valid / goals |
|---|---:|---:|
| formal/address-helper | 23/50 | 21/47 |
| formal/admitted-options-level | 0/2 | 0/0 |
| formal/array-logger | 7/16 | 5/9 |
| formal/endian-helper | 2/2 | 0/0 |
| formal/false-post-dhcpv6DumpPreferenceOption | 0/1 | 0/0 |
| formal/false-post-dhcpv6DumpReconfMessageOption | 0/1 | 0/0 |
| formal/independent-dhcpv6DumpPreferenceOption | 23/38 | 8/14 |
| formal/independent-dhcpv6DumpReconfMessageOption | 23/38 | 8/14 |
| formal/missing-Message | 11/30 | 0/0 |
| formal/missing-Preference | 11/30 | 0/0 |
| formal/network-one-oracle | 5/6 | 0/0 |
| formal/proofByteMessage | 3/7 | 0/0 |
| formal/proofBytePreference | 3/7 | 0/0 |
| formal/proofOptionsDepthSix | 2/3 | 0/0 |
| formal/proofOptionsEmpty | 2/3 | 0/0 |
| formal/proofOptionsPair | 2/3 | 0/0 |
| formal/proofOptionsTruncated | 2/3 | 0/0 |
| formal/proofReadonlyByte | 3/7 | 0/0 |
| formal/proofReadonlyRejected | 9/17 | 0/0 |
| formal/proofRejectedSparse | 11/19 | 0/0 |
| formal/scheduler-helper | 2/2 | 0/0 |

- formal/ordinary-options: {"wall_timeout": 120}; nonpositive incomplete_attempts.
- native/candidate-caller-run: {"not_run": true, "positive_evidence": false, "reason": "Strict whole-TU build failed; caller runtime/symbol/link/controls not run and nonpositive."}; nonpositive native_skipped.
- native/original-caller-run: {"not_run": true, "positive_evidence": false, "reason": "Strict whole-TU build failed; caller runtime/symbol/link/controls not run and nonpositive."}; nonpositive native_skipped.

The following are finite actual-body property sets, not universal caller coverage. Full seven-column CSVs, literal multiline continuations and duplicates are retained. `Dead`, invalid/unreachable paths, From clauses, assigns checks and WP conclusions remain distinct; declaration-level caller conjectures do not close actual bodies or GNU stdio callback semantics.

| Finite actual-body fixture | Selected statuses | From statuses |
|---|---|---|
| formal/proofByteMessage | {"Dead": 149, "Valid": 45} | {"Valid": 1} |
| formal/proofBytePreference | {"Dead": 149, "Valid": 45} | {"Valid": 1} |
| formal/proofOptionsDepthSix | {"Dead": 160, "Valid": 25} | {} |
| formal/proofOptionsEmpty | {"Dead": 173, "Valid": 10} | {} |
| formal/proofOptionsPair | {"Dead": 97, "Valid": 95} | {"Valid": 1} |
| formal/proofOptionsTruncated | {"Dead": 169, "Valid": 14} | {} |
| formal/proofReadonlyByte | {"Dead": 149, "Valid": 45} | {"Valid": 1} |
| formal/proofReadonlyRejected | {"Dead": 170, "Valid": 32} | {"Valid": 1} |
| formal/proofRejectedSparse | {"Dead": 170, "Valid": 32} | {"Valid": 1} |

Full command warning matrix includes failed and successful stages.

- formal/address-helper: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "union_unsoundness": 4, "variadic_type_warnings": 2}
- formal/admitted-options-level: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/array-logger: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/endian-helper: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/false-post-dhcpv6DumpPreferenceOption: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/false-post-dhcpv6DumpReconfMessageOption: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/independent-dhcpv6DumpPreferenceOption: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/independent-dhcpv6DumpReconfMessageOption: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/missing-Message: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "unsized_array_validity": 1, "variadic_type_warnings": 2}
- formal/missing-Preference: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "unsized_array_validity": 1, "variadic_type_warnings": 2}
- formal/network-one-oracle: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/ordinary-options: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/parse: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/parse-callers.c: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/parse-false-dhcpv6DumpPreferenceOption: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/parse-false-dhcpv6DumpReconfMessageOption: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/parse-negative.c: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/proofByteMessage: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/proofByteMessage-eva: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/proofBytePreference: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/proofBytePreference-eva: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/proofOptionsDepthSix: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/proofOptionsDepthSix-eva: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/proofOptionsEmpty: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/proofOptionsEmpty-eva: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/proofOptionsPair: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/proofOptionsPair-eva: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/proofOptionsTruncated: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/proofOptionsTruncated-eva: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/proofReadonlyByte: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- formal/proofReadonlyByte-eva: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/proofReadonlyRejected: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "unsized_array_validity": 2, "variadic_type_warnings": 2}
- formal/proofReadonlyRejected-eva: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/proofRejectedSparse: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "unsized_array_validity": 2, "variadic_type_warnings": 2}
- formal/proofRejectedSparse-eva: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- formal/scheduler-helper: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- parse-fixed/parse: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- parse-fixed/parse-callers.c: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- parse-fixed/parse-false-dhcpv6DumpPreferenceOption: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- parse-fixed/parse-false-dhcpv6DumpReconfMessageOption: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- parse-fixed/parse-negative.c: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- parse-initial/parse: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- parse-initial/parse-callers.c: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- parse-initial/parse-false-dhcpv6DumpPreferenceOption: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- parse-initial/parse-false-dhcpv6DumpReconfMessageOption: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- parse-initial/parse-negative.c: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}

Native direct builds use exact extracted source spans: original preamble/includes/public declarations, the exact prefix initializer, and complete target definitions in source order. The original and candidate views are compared under strict native preprocessing and compilation. Complete translation-unit caller builds remain separate. Original `PRIuSIZE` is `"u"` with 64-bit `size_t`; the original Options and Authentication statements fail strict format checks, while Frama-C inserts unsigned-int casts. Annotation insertion shifts the latter candidate line from original 789 to 803 without changing that statement. No format suppression, source repair or caller runtime success is inferred. Native versus Frama `PRIu8`/`PRIu16` formatting strings remain explicit model/ABI qualifications.

The direct native finite plan covers every other raw 16-bit length, all 256 accepted bytes at levels 0 through 6, sparse rejected fields, actual read-only `mmap`/`mprotect` storage, real stdio errors, and first-cookie mutations that alter payload and length between the two log calls. Only initialized fields are compared; no uninitialized code/padding frame is read. Instrumentation counts actual entries and locks without replacing values. Both-view positive observations, candidate-only excluded controls and admitted first-callback freeing controls remain separate. A freeing control is meaningful only with attribution to the actual later one-byte payload read, not cleanup, assertion failure, or a fabricated successful backend. Whole-TU strict failure skips caller runs, symbols and controls and stays nonpositive.

- native: {"accepted": 3586, "callbacks": 4, "checks": 301665, "message_entries": 67333, "preference_entries": 67333, "real_stdio_errors": 2, "rejected": 131074, "resumes": 7184, "suspends": 7184}

Preparation history is immutable. The original direct-native fixture placed `<unistd.h>` after `core/net.h`, so existing no-RTOS `sleep`/`usleep` macros broke the system prototypes. Both original-view and candidate-view full fixture syntax commands failed. The recorded `setup-01` reader correctly exited 1, with unchanged inputs. A separately reviewed `primary-fixed` copy moves only that existing include immediately after `_GNU_SOURCE`; all other fixture, source, header, contract and driver bytes are unchanged. Fresh diagnostic captures and readers are separate; no substantive schedule was repeated or refined. The original failing outputs, all maps, exact patch and seven diagnostic/metadata reader histories remain preserved.

All separate original/corrected diagnostic, formal and native phases have before/after source/header/config/task/resolved-tool captures, all 751 installed Frama-C/Why3 share files, and all 32,376 SDK/toolchain files. Generated config, actual argv and Why3 commands are retained. The automatic 15-second baseline is diagnostic and has an empty SDK fingerprint; no retroactive SDK claim is made. The wrapper's historical `no_retroactive_primary_or_parse_capture` field is preserved literally. These captures are not whole-host, all-dynamic-library or all-Python-module hermeticity. Historical common C/H annotation differences from main are audited explicitly; 34,975 prior files remain guarded.

The annotation-only patch passes dry-run against the captured dirty originals. The31 policy and15 feature tests pass with stable inputs. These checks do not close target/model/helper/caller/domain gaps; target remains unaccepted.

Replay from the project `CycloneTCP` directory with a fresh baseline and fresh outputs. `run_baseline.py --assets ASSETS --out FRESH_BASELINE` derives local project/sibling inputs. Substantive formal replay is `primary-fixed/run_byte.py --assets PROFILE --run FRESH_BASELINE --out FRESH_FORMAL --phase all`; native replay uses `primary-fixed/run_native.py` with the same explicit paths. Wrap each separate phase from its start with `capture_native_sdk.py --baseline FRESH_BASELINE --assets PROFILE --child-out CHILD --out SDK_OUT -- CHILD_COMMAND`. Use one Frama-C process, one prover, 1-second prover limit and 120-second substantive wall limit. `intended-argv-fixed.json` records exact historical approved commands; they are not absolute command templates for another checkout.

The read-only portable validator takes explicit `--assets`, `--baseline`, `--phase NAME=OUTPUT`, `--phase-assets NAME=PROFILE`, `--outer NAME=SDK_OUTPUT` and a fresh `--out`. Historical original syntax failure is included only with an explicit `--rejected-phase`; fresh coordinator validation can supply its own successful phase paths. The validator executes no analysis, native programs, tests or queue/seal/history checks. Archive/current-source checks and the captured 31+15 tests are separate tools. All new readers must first be mapped and run through `run_reader.py`; publication requires a separately reviewed preview/map and is not a proof.
