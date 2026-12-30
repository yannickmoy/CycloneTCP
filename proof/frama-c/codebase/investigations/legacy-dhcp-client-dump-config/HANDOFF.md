# DHCP client DumpConfig — source-bound investigation

Target `dhcp/dhcp_client_misc.c:dhcpClientDumpConfig:1` remains investigate, reviewed=false, accepted=false, certified=false. No production executable, installed model, shared feature configuration or central queue change is part of this batch.

## Profiles and candidate domains

The unchanged diagnostic baseline leaves DHCP_TRACE_LEVEL undefined. The actual body is removed by preprocessing and never reads context, interface, index, state or storage. The disabled candidate therefore has no input requirements and proposes termination, no exits and an empty frame. It admits NULL, readonly and sparse storage. Earlier empty exports under the original weak contract remain nonpositive; they are not certificates for this new contract.

The enabled experiment adds only `-DDHCP_TRACE_LEVEL=4` to the recorded command. Generated configuration and platform undefines remain identical. Its effective TRACE macro expansion differences are recorded explicitly. Separate C/H/private views and a forced profile guard prevent treating either profile-specific contract as a general configuration-independent annotation. The two patches are alternatives against the same captured dirty originals, not patches to apply together or install unconditionally.

The enabled target candidate requires readable initialized interface/index/lease-start/lease-time/T1/T2 values, an in-range index, readable initialized selected address/mask/gateway, DNS entries and link MTU, plus structural context/interface pointers. It requires no writable context/interface, whole-object initialization, network-context storage, state/callback fields or blanket separation. It promises no termination, frame or functional postcondition. Entry requirements do not establish preservation across unresolved helper/library effects.

The source first caches the IPv4-context pointer and address index, before logging. Lease values are then reread from context between logs; address/mask/gateway/DNS/MTU use the cached IPv4 context and cached index. Each actual TRACE_INFO expression suspends tasks, evaluates fprintf's arguments (including any formatter call), calls fprintf(stderr, ...) and resumes tasks. The no-RTOS scheduler bodies are actual empty functions. No successful logger, stream, callback or backend replacement is supplied.

`formatSystemTime` uses by-value arithmetic and a writable static 24-byte buffer for NULL output; `ipv4AddrToString` uses its own static 16-byte buffer and a byte view of the by-value IPv4 address. Both call actual sprintf. The new matched time-formatter contract permits NULL or a writable 24-byte caller buffer and proposes only termination/no-exit/non-NULL result/identity for caller output. The 24-byte condition is conservative: shorter buffers may be legitimate for particular inputs and are excluded from that helper candidate. DumpConfig passes NULL, so this condition imposes no extra target storage restriction. No string initialization or static-buffer/frame guarantee is assumed. The existing IPv4 formatter C/H contract and local separation assertion remain unchanged, with the assertion's proof and any downstream cut kept distinct.

Actual Announcing is the sole direct production DumpConfig caller found in the captured CycloneTCP sources: after completion and optional mDNS, it calls DumpConfig then ChangeState. Its original weak contract and actual body remain present. Prior Probing/Announcing evidence is preserved and is not borrowed as a successful provider.

## Native-format and translated-call boundary

The recorded native profile explicitly undefines Linux and FreeBSD. On the captured LP64 compiler, compiler_port.h consequently selects PRIuSIZE="u" while linkMtu is size_t (unsigned long). Both original and candidate trace-enabled strict syntax commands fail at the MTU log under `-Wformat=2 -Werror=format`. No warning exception, source cast/format fix or alternate platform profile is used. This is a measured configuration/ABI boundary, not a universal production or external-reachability claim.

Frama-C's Variadic pass reports the same incorrect argument type and inserts an unsigned-int cast at that fprintf call in the printed AST. **Enabled WP/Eva results describe a translated-call diagnostic, not validation of the original format-compatible API.** Native C-token/preprocessing identity between original and candidate does not make that analyzer-inserted cast a production source change or an equivalence theorem.

Installed stdio.h supplies no direct fprintf/sprintf variadic specification; the parsed generated `fprintf_va_*` and `sprintf_va_*` interfaces are captured with exact signatures and annotations. Those models, static-buffer effects, readonly/global stream state, aliases, reentrancy, string initialization and library termination remain explicit boundaries. Actual formatters and no-RTOS bodies are supplied and independently selected; incomplete helper proofs never become successful providers. In the independent time-formatter schedule, four generated sprintf requirements remain open: each asks valid_read_string(format), not output capacity. The generated specifications assign an unbounded destination range and provide no destination-capacity or NUL/string-initialization postcondition. Thus a partial time-helper result cannot establish an output-bound theorem. The IPv4 formatter also retains byte initialization/access/pointer and string-model obligations.

## Fixed proof and caller evidence

All substantive commands use Typed, one prover job, the one-second portfolio and 120-second command wall limit. Fresh schedules retain exact four-field identities, unique `(goal,behavior)` pairs, boolean passed/Valid agreement, all raw warnings, actual argv and full seven-column CSV continuations and duplicates. Empty/missing exports are nonpositive. The disabled target exports one assigns obligation; its console additionally reports one Terminating and one Unreachable category. The two empty scheduler bodies export two assigns obligations, with two Terminating and two Unreachable console categories. Only actual exported identities are counted in the table; these console categories are retained separately.

| Schedule | Valid / goals | RTE valid / goals |
|---|---:|---:|
| disabled-formal/address-helper | 9/19 | 4/13 |
| disabled-formal/independent-dhcpClientDumpConfig | 1/1 | 0/0 |
| disabled-formal/ordinary-announcing | 8/27 | 6/25 |
| disabled-formal/proofOffAnnouncing | 8/12 | 0/0 |
| disabled-formal/proofOffNull | 4/4 | 0/0 |
| disabled-formal/proofOffReadonly | 4/4 | 0/0 |
| disabled-formal/proofOffSparse | 4/4 | 0/0 |
| disabled-formal/proofTimeOutput | 4/4 | 0/0 |
| disabled-formal/proofTimeStatic | 4/4 | 0/0 |
| disabled-formal/scheduler-helper | 2/2 | 0/0 |
| disabled-formal/target-false-post | 0/1 | 0/0 |
| disabled-formal/time-false-post | 0/1 | 0/0 |
| disabled-formal/time-helper | 17/21 | 13/13 |
| enabled-formal/proofEnabledAnnouncing | 2/2 | 0/0 |
| enabled-formal/proofEnabledFields | 27/27 | 4/4 |
| enabled-formal/proofEnabledReadonly | 15/16 | 0/0 |

Incomplete/empty reports and command failures:

- disabled-formal/missing: {"exit": 1}; console scheduled ; no complete JSON evidence.
- disabled-formal/proofAddressStatic: {"exit": 1}; console scheduled ; no complete JSON evidence.
- enabled-formal/independent-dhcpClientDumpConfig: {"exit": 1}; console scheduled ; no complete JSON evidence.
- enabled-formal/missing: {"wall_timeout": 120}; console scheduled 80; no complete JSON evidence.
- enabled-formal/target-false-post: {"exit": 1}; console scheduled ; no complete JSON evidence.
- disabled-formal/missing: {"exit": 1}; raw log and diagnostics retained.
- disabled-formal/proofAddressStatic: {"exit": 1}; raw log and diagnostics retained.
- disabled-native/address-storage: {"exit": 1}; raw log and diagnostics retained.
- disabled-native/excluded-join: {"exit": -6}; raw log and diagnostics retained.
- disabled-native/excluded-leave: {"exit": -6}; raw log and diagnostics retained.
- disabled-native/excluded-send: {"exit": -6}; raw log and diagnostics retained.
- disabled-native/excluded-source: {"exit": -6}; raw log and diagnostics retained.
- disabled-native/time-storage: {"exit": 1}; raw log and diagnostics retained.
- enabled-formal/candidate-strict-syntax: {"exit": 1}; raw log and diagnostics retained.
- enabled-formal/independent-dhcpClientDumpConfig: {"exit": 1}; raw log and diagnostics retained.
- enabled-formal/missing: {"wall_timeout": 120}; raw log and diagnostics retained.
- enabled-formal/original-strict-syntax: {"exit": 1}; raw log and diagnostics retained.
- enabled-formal/target-false-post: {"exit": 1}; raw log and diagnostics retained.
- enabled-native/candidate-native-compile: {"exit": 1}; raw log and diagnostics retained.
- enabled-native/candidate-strict-syntax: {"exit": 1}; raw log and diagnostics retained.
- enabled-native/original-native-compile: {"exit": 1}; raw log and diagnostics retained.
- enabled-native/original-strict-syntax: {"exit": 1}; raw log and diagnostics retained.
- enabled-parse/candidate-strict-syntax: {"exit": 1}; raw log and diagnostics retained.
- enabled-parse/original-strict-syntax: {"exit": 1}; raw log and diagnostics retained.
- enabled-native/candidate: executable-dependent observations skipped after failed strict build; nonpositive.
- enabled-native/original: executable-dependent observations skipped after failed strict build; nonpositive.

The complete warning matrix also retains merged declaration contracts, skipped alignment/function-pointer checks, missing effects and incompatible pointer casts. Such checks may have no generated goal; the exported numerator does not cover them. The existing IPv4 formatter byte-view cast remains an explicit Typed boundary.

Model warnings:

- enabled-formal/proofEnabledAnnouncing: {"union_unsoundness": 1, "variadic_inserted_casts": 1, "variadic_type_warnings": 1}
- enabled-formal/proofEnabledFields: {"variadic_inserted_casts": 1, "variadic_type_warnings": 1}
- enabled-formal/proofEnabledReadonly: {"union_unsoundness": 1, "variadic_inserted_casts": 1, "variadic_type_warnings": 1}
- enabled-formal/independent-dhcpClientDumpConfig: {"variadic_inserted_casts": 1, "variadic_type_warnings": 1}
- enabled-formal/missing: {"union_unsoundness": 2, "variadic_inserted_casts": 1, "variadic_type_warnings": 1}
- enabled-formal/target-false-post: {"variadic_inserted_casts": 1, "variadic_type_warnings": 1}

Finite actual-body Eva/From:

| Actual-body fixture | Selected status totals | From status totals |
|---|---|---|
| disabled-formal/proofAddressStatic | {"Dead": 70, "Valid": 27} | {} |
| disabled-formal/proofOffAnnouncing | {"Dead": 65, "Valid": 29} | {} |
| disabled-formal/proofOffNull | {"Dead": 89, "Valid": 5} | {} |
| disabled-formal/proofOffReadonly | {"Dead": 89, "Valid": 5} | {} |
| disabled-formal/proofOffSparse | {"Dead": 89, "Valid": 5} | {} |
| disabled-formal/proofTimeOutput | {"Dead": 83, "Valid": 13} | {} |
| disabled-formal/proofTimeStatic | {"Dead": 83, "Valid": 13} | {} |
| enabled-formal/proofEnabledAnnouncing | {"Dead": 29, "Unknown": 6, "Valid": 181} | {} |
| enabled-formal/proofEnabledFields | {"Dead": 89, "Unknown": 5, "Valid": 142} | {} |
| enabled-formal/proofEnabledReadonly | {"Dead": 90, "Unknown": 5, "Valid": 135} | {} |

Direct modular callers consume the candidate contracts; their success does not prove a target or helper body. In particular, enabled proofEnabledAnnouncing exports only its own weak termination/exits clauses (terminates false, exits true); its 2/2 is not a call-requirement, body, frame or logging proof. The enabled fixtures deliberately leave logging effects and termination open. The ordinary Announcing fixture executes real caller/helper bodies and retains volatile-clock, ChangeState, callback and model gaps. No clock equality, result-initialization bridge or helper frame is invented. Dead/pruned/invalid/Unknown successors are not caller coverage. False-post and missing-requirement results remain weak controls; an unexpectedly Valid intended-missing requirement is an ineffective exclusion test, never a successful permission check.


The enabled independent target, IPv4 static modular caller and combined undersized-buffer WP controls fail before export with `Address of logic value` from the unchanged IPv4 formatter separation contract. The combined attempt therefore supplies no completed time-storage exclusion result either. Raw command failures and exact constant values are retained. The candidate-only native sanitizer controls are independent finite observations and do not repair that proof-translation failure.

## Native scope

Disabled original/candidate fixtures call the actual target five times directly, including NULL, address-one unused pointer, readonly and sparse objects, and check whole context/interface frames. The ordinary Announcing fixture makes one additional actual DumpConfig call and checks the completed transition. The printed `dump_calls=5` is a literal direct-fixture count, not a measured total-entry counter. Clock and scheduler counts are entry instrumentation observations. No generic volatile-clock equality follows.

Formatter fixtures use real sprintf across nine time boundaries and five IPv4 byte patterns, checking output pointers, exact strings, caller-buffer canaries, static-buffer reuse and preservation of the other formatter's static result. The expected-time formatter is a finite reference calculation, not an independent universal arithmetic proof. Candidate-only undersized-buffer sanitizer controls and four explicit abort-only excluded IPv6 backends are separate from both-view positive observations. Abort boundaries provide no successful network behavior.

Enabled native executables and dependent runs/controls are skipped when the strict production build fails. A missing executable is never a successful runtime control, and disabled/helper native observations do not cover enabled logging. No fake fprintf/sprintf, malloc-success condition, OOM provider or production fix is used.

- disabled-native: {"actual_libc_and_tools": {"/lib/x86_64-linux-gnu/libc.so.6": "c7d1c3f3650a75cfca10e5dc4878552620ee1d7599b6d6b3746845a655769ac5", "/usr/bin/ldd": "4f4e35aa4715e0cc2a8f3feb7f0945718da7ce328757d0abbfaddc0239238ed6", "/usr/bin/nm": "e82c82e0071b0caecf9197b583b89ba73965a914e3b4a3be7baab89b0ade81a1"}, "controls_build": "candidate only", "counts": {"clocks": 2, "disabled_checks": 5, "dump_calls": 5, "logging_calls": 0, "ordinary_calls": 1}, "counts_qualification": "dump_calls=5 is the literal number of direct fixture calls; actual Announcing makes an additional DumpConfig call. Clock and scheduler numbers are entry instrumentation counters.", "excluded_backend_abort_controls": 4, "helper_counts": {"address_inputs": 5, "helper_checks": 154, "real_sprintf": 1, "time_inputs": 9}, "helper_sanitizer_controls": 2, "scope": "Actual disabled target and ordinary completed Announcing plus finite real formatter observations. No enabled logging/frame/stream/backend closure.", "trace": 0}
- enabled-native: {"actual_libc_and_tools": {"/lib/x86_64-linux-gnu/libc.so.6": "c7d1c3f3650a75cfca10e5dc4878552620ee1d7599b6d6b3746845a655769ac5", "/usr/bin/ldd": "4f4e35aa4715e0cc2a8f3feb7f0945718da7ce328757d0abbfaddc0239238ed6", "/usr/bin/nm": "e82c82e0071b0caecf9197b583b89ba73965a914e3b4a3be7baab89b0ade81a1"}, "qualification": "Strict enabled format/type boundary; failed builds and skipped runs are nonpositive. No format-warning exception or successful logging substitute. Any actual successful run remains finite and separately captured.", "strict_status": {"candidate-native-compile": {"exit": 1}, "candidate-native-run": {"not_run": true, "positive_evidence": false, "reason": "Strict production build failed; no executable/run/control success inferred."}, "candidate-strict-syntax": {"exit": 1}, "original-native-compile": {"exit": 1}, "original-native-run": {"not_run": true, "positive_evidence": false, "reason": "Strict production build failed; no executable/run/control success inferred."}, "original-strict-syntax": {"exit": 1}}, "trace": 4}

## Integrity, replay and regressions

Forty original/candidate C/H pairs per profile retain executable-token identity. Raw preprocessor byte equality and literal/comment-aware token equality are tracked separately. The mapped four-function C/H/private annotation changes, exact printed declarations/definitions, generated variadic interfaces and inherited common-header differences from main are archived. All 25,220 prior sealed files remain guarded.

Each separate parse, formal and native phase starts with source/header/generated-profile/task/config/resolved-tool capture, all 751 installed share files including .drv/.gen, and 32,376 native SDK/toolchain files. This batch's SDK wrapper additionally captures task JSON, including the actual trace-profile input; its exact change from the prior wrapper is recorded. Automatic diagnostic baseline has no native SDK fingerprint. The historical `no_retroactive_primary_or_parse_capture=True` flag remains literal, although every separate phase here was wrapped from its start. No whole-host/dynamic-library/Python-module hermeticity is claimed.

From the chosen CycloneTCP snapshot, create a fresh baseline with `run_baseline.py --assets ASSETS --out BASELINE`. Each phase uses:

```sh
python3 "$ASSETS/capture_native_sdk.py" --baseline "$BASELINE" --assets "$PROFILE_ASSETS" --child-out "$PHASE_OUT" --out "$SDK_OUT" -- python3 "$PROFILE_ASSETS/run_dump.py" --run "$BASELINE" --assets "$PROFILE_ASSETS" --out "$PHASE_OUT" --phase all
```

Use disabled/enabled assets separately and run sequentially; parse-only phases use `--phase parse`, native phases use the corresponding `run_native.py` without `--phase`. All outputs must be fresh. The six historical phases are disabled parse, enabled parse, disabled formal, enabled formal, disabled native and enabled native. The portable read-only validator takes explicit `--baseline`, `--assets`, repeated `--phase NAME=OUTPUT`, `--phase-assets NAME=ASSETS`, `--outer NAME=SDK_OUTPUT`, and fresh external `--out`. It never reruns proofs/tests or modifies inputs. Historical archive/queue guards are separate.

The first final-check reader rejected raw macro-output byte equality before running tests. Native output moves only the identical `__LDBL_REDIR_NTH` definition; exact definition-line lists (including literal text) match after order-independent comparison. The rejected script/diagnostic and raw diffs are preserved. The corrected postprocessing check records both raw-byte identity and exact definition equality; no proof/native command or input was rerun or changed.

Both profile patches pass dry-run application against captured originals. The 31 policy and 15 feature tests pass with stable inputs. The read-only validator preserves its input archive. All target, helper, caller, model, configuration and negative-control qualifications remain in force; reviewed/accepted/certified remain false.
