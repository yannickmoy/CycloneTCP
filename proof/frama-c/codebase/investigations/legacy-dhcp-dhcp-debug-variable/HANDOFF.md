# DHCP variable-length debug helpers — source-bound investigation

Targets are `dhcpDumpParamRequestList`, `dhcpDumpString`, and `dhcpDumpRawData` in `dhcp/dhcp_debug.c`. All remain investigate with reviewed=false, accepted=false and certified=false. This batch changes only private proof annotations and tooling; production executable bodies, installed models, shared configuration and central queue remain unchanged.

## Domain and actual source order

The fresh automatic baseline enables IPv4 and `DHCP_TRACE_LEVEL=5`, selecting actual DEBUG-enabled bodies. A trace-disabled absent body is not evidence. The no-RTOS profile, compiler ABI and include inputs remain measured.

Each target candidate requires an object pointer and readable initialized length, plus readable initialized payload bytes only for positive entry length. Unused option code, input writability, whole-object initialization and blanket separation are not required. These entry facts are not preservation assumptions across arbitrary stdio aliases, custom streams, callbacks, reentrancy or lifetime changes.

ParamRequestList reads live length at each test, caches the current byte and actual `optionLabel` pointer, logs the pair, increments its local index and rereads length. Its empty entry behavior proposes no writes, termination/no exit and NO_ERROR; nonempty behavior guarantees only NO_ERROR upon normal return. String logs its prefix before its first option read, then logs arbitrary bytes through `%c`, rereading live length after each iteration, and logs a suffix. String has no empty no-write or termination guarantee. Its entry storage requirements conservatively exclude executions that exit inside prefix I/O before reaching invalid/NULL option storage; not every possible abnormal-exit input is claimed retained.

RawData invokes actual suspend, evaluates its option value/length and global stderr call arguments, passes by-value length to actual debugDisplayArray, and resumes. RawData's empty no-write/termination/no-exit proposal depends on the independently investigated actual no-RTOS and empty array-helper contracts. Nonempty logging effects and termination remain open.

The array helper's stream parameter is unused; its actual TRACE_PRINTF uses global stderr. At positive length it prints a prefix before reading the current data byte, and uses its cached length for iteration. Only length zero receives no-write/termination/no-exit clauses; unused stream/prepend/data pointers remain unconstrained there. Positive length requires valid initialized data and prefix string, without a successful I/O/frame/termination guarantee. Its `uint_t` counter is narrower than size_t in the measured ABI; no universal positive-length termination or hidden capacity restriction is introduced. Raw option lengths are bounded uint8 at argument evaluation.

Only ParamRequestList and String receive loop annotations: index between 0 and 255 and variant 255-index. There is no invariant tying index to the mutable live length, no length-stability premise, no assumed initialization bridge and no invented logging frame. These annotations create obligations; they do not discharge helper cuts.

## Contracts, native identity and models

Six C/H/private contracts match: three targets, actual array helper and two actual empty no-RTOS helpers. Other helper clauses and all source statements remain captured originals. Eleven selected native-preprocessed bodies match token-for-token with and without the private interface; raw preprocessing bytes and declaration-context differences are reported separately. Whole-unit analyzer transformation or model equivalence is not inferred.

Actual static optionLabel has 81 entries. Native PRIu8/PRIX8 strings differ from installed Frama-C narrow-width strings (`u`/`X` versus `hhu`/`hhX`). Captured native/Frama PRI16/32 distinctions remain explicit. Strict original/candidate formatting checks have no warning exception. Parsed generated fprintf/sprintf interfaces, exact stdio headers/models, byte/packed/static-buffer/alias issues, skipped checks and Typed warnings remain boundaries; absence of a type warning is not library equivalence.

The sole production caller investigated is actual dhcpDumpMessage. Its header formatting, IPv4/MAC helpers, option bounds and dispatch, error logging, loop and post-call length rereads remain actual. Its inherited weak contract is not an accepted provider. Finite packet fixtures do not close its general parser or stream/lifetime behavior.

## Formal and finite caller evidence

All substantive commands use Typed, one prover job, one-second portfolio and 120-second command wall limit. Exact nonempty exports preserve four-field goal identity, unique `(goal,behavior)`, boolean passed/Valid agreement, actual argv and full warning history. Missing/empty controls are nonpositive. Console categories without exported identities are not manufactured goals.

| Schedule | Valid / goals | RTE valid / goals |
|---|---:|---:|
| formal/address-helper | 9/19 | 4/13 |
| formal/array-logger | 12/26 | 5/9 |
| formal/endian-helpers | 4/4 | 0/0 |
| formal/false-post-debugDisplayArray | 0/1 | 0/0 |
| formal/false-post-dhcpDumpParamRequestList | 0/1 | 0/0 |
| formal/false-post-dhcpDumpRawData | 0/1 | 0/0 |
| formal/false-post-dhcpDumpString | 0/1 | 0/0 |
| formal/independent-dhcpDumpParamRequestList | 25/36 | 8/14 |
| formal/independent-dhcpDumpRawData | 13/17 | 3/3 |
| formal/independent-dhcpDumpString | 9/17 | 2/7 |
| formal/mac-helper | 2/15 | 0/12 |
| formal/missing-Array | 2/12 | 0/0 |
| formal/missing-ParamRequestList | 5/15 | 0/0 |
| formal/missing-RawData | 5/15 | 0/0 |
| formal/missing-String | 5/15 | 0/0 |
| formal/proofArrayZero | 5/6 | 0/0 |
| formal/proofMessageVariable | 53/54 | 51/51 |
| formal/proofParamValid | 3/6 | 0/0 |
| formal/proofParamZero | 9/10 | 0/0 |
| formal/proofRawBytes | 3/6 | 0/0 |
| formal/proofRawZero | 9/10 | 0/0 |
| formal/proofReadonlyZero | 8/14 | 0/0 |
| formal/proofStringBytes | 3/6 | 0/0 |
| formal/proofStringZero | 6/6 | 0/0 |
| formal/scheduler-helper | 2/2 | 0/0 |

- formal/ordinary-message: {"exit": 1}; console scheduled ; no complete JSON evidence.

Full warning matrix retains all merged contracts, skipped checks and model boundaries.

- formal/address-helper: {"incompatible_pointer_casts": 1}
- formal/array-logger: {"incompatible_pointer_casts": 3}
- formal/false-post-debugDisplayArray: {"incompatible_pointer_casts": 3}
- formal/false-post-dhcpDumpRawData: {"incompatible_pointer_casts": 3}
- formal/independent-dhcpDumpRawData: {"incompatible_pointer_casts": 3}
- formal/mac-helper: {"union_unsoundness": 7}
- formal/missing-Array: {"incompatible_pointer_casts": 4}
- formal/missing-ParamRequestList: {"unsized_array_validity_warning": true}
- formal/missing-RawData: {"unsized_array_validity_warning": true}
- formal/missing-String: {"unsized_array_validity_warning": true}
- formal/proofMessageVariable: {"incompatible_pointer_casts": 1}
- formal/proofParamValid: {"incompatible_pointer_casts": 1}
- formal/proofParamZero: {"unsized_array_validity_warning": true}
- formal/proofRawBytes: {"incompatible_pointer_casts": 1}
- formal/proofRawZero: {"unsized_array_validity_warning": true}
- formal/proofReadonlyZero: {"unsized_array_validity_warning": true}
- formal/proofStringBytes: {"incompatible_pointer_casts": 1}
- formal/proofStringZero: {"unsized_array_validity_warning": true}
- formal/ordinary-message: {"incompatible_pointer_casts": 6}

Nine actual-body Eva fixtures are separate from modular WP and independent target/helper schedules. Full seven-column CSV reconstruction preserves every continuation and duplicate. Dead, unreachable and Unknown rows are not caller coverage; assigns results are not newly proved From relations.

| Actual-body fixture | Selected status totals | From status totals |
|---|---|---|
| formal/proofArrayZero | {"Dead": 244, "Valid": 18} | {} |
| formal/proofMessageVariable | {"Dead": 22, "Unknown": 5, "Valid": 281} | {"Valid": 2} |
| formal/proofParamValid | {"Dead": 226, "Valid": 40} | {} |
| formal/proofParamZero | {"Dead": 241, "Valid": 25} | {} |
| formal/proofRawBytes | {"Dead": 221, "Valid": 45} | {} |
| formal/proofRawZero | {"Dead": 238, "Valid": 31} | {} |
| formal/proofReadonlyZero | {"Dead": 226, "Valid": 54} | {} |
| formal/proofStringBytes | {"Dead": 231, "Valid": 34} | {} |
| formal/proofStringZero | {"Dead": 237, "Valid": 28} | {} |

Sparse zero callers leave option code uninitialized; readonly zero callers do not serve as write-protection controls. Positive byte-array callers retain packed/object/initialization and model requirements. The ordinary packet contains parameter-list, binary string and default raw options. False posts are global clauses before behaviors, including the actual array helper; missing pointer/length/payload and array-data/prefix/initialization checks remain weak controls. An unexpectedly Valid intended-missing clause is an ineffective exclusion, never repaired by unrelated native observations.

## Native and stream-control scope

Both views use actual production bodies, entry instrumentation and real libc. Normal FILE fixtures cover all lengths 0..255 and all 256 one-byte values per target, header-only and const zero cases, exact binary output, allocated input frames and scheduler/helper entries. Reference labels are mechanically extracted from the captured table; numeric reference formatting shares libc. This is finite comparison, not independent authority on label semantics or general library behavior. Const headers have no separate whole-byte frame check and are not protected-page controls.

Actual Message dispatch is observed for one finite three-option packet and a separate NULL/zero short-message error. A direct actual array-helper call with NULL stream/prepend/data and zero length checks its unused-pointer path. Three real readonly FILE calls observe stdio error flags and target NO_ERROR returns; fprintf return values are not directly captured. Resource failures are not replaced with success.

Five finite actual GNU fopencookie fixtures distinguish length and payload rereads: Param length shrink/grow between iterations; String changes at prefix before first option read; Raw length/data changes at the array prefix while the helper retains cached length. These are native custom-stream environments, not successful formal logging providers or arbitrary callback preservation theorems. Actual write chunking is implementation-dependent; fixtures compare aggregate bytes and first nonempty-write mutation.

Six candidate-only NULL/missing-payload controls target excluded domains. Two separate candidate-only growth controls start inside the entry requirements: Param has length/storage one before a callback grows length to two; String has zero length/header-only storage before its prefix callback grows length to one. Any actual overflow witnesses are admitted candidate-domain/library-model boundaries, not rejected-precondition successes or external network reachability. Installed fprintf contracts are not asserted to model arbitrary GNU stream hooks. Failed or missing controls remain nonpositive.

- native: {"actual_libc_and_tools": {"/lib/x86_64-linux-gnu/libc.so.6": "c7d1c3f3650a75cfca10e5dc4878552620ee1d7599b6d6b3746845a655769ac5", "/usr/bin/ldd": "4f4e35aa4715e0cc2a8f3feb7f0945718da7ce328757d0abbfaddc0239238ed6", "/usr/bin/nm": "e82c82e0071b0caecf9197b583b89ba73965a914e3b4a3be7baab89b0ade81a1"}, "controls": {"grow-param": {"log_sha256": "5eef9d57abf4b7cd7817533a8973226ed7b274e634bfbe09374dfa61822a9017", "qualification": "Candidate-only admitted entry-domain unsafe-path witness through actual libc cookie stream; not a rejected-precondition success or general callback theorem.", "sanitizer_rejection": true, "status": {"exit": 1}}, "grow-string": {"log_sha256": "71a8048b0352e6e4ec9c1818929158b807eb4511db05fd094450d8bbd20c80d4", "qualification": "Candidate-only admitted entry-domain unsafe-path witness through actual libc cookie stream; not a rejected-precondition success or general callback theorem.", "sanitizer_rejection": true, "status": {"exit": 1}}, "null-0": {"log_sha256": "f6bcf8f015400a8b594f23c7d90503591b9c3d00c44d6c1669d9418dc1eeb055", "qualification": "Candidate-only invalid-domain control; failure to reject is nonpositive, not silently counted as coverage.", "sanitizer_rejection": true, "status": {"exit": 1}}, "null-1": {"log_sha256": "9c3339812d4223e3a7b645fccbf203b619b0006091eae4fb2b17b1a19309d169", "qualification": "Candidate-only invalid-domain control; failure to reject is nonpositive, not silently counted as coverage.", "sanitizer_rejection": true, "status": {"exit": 1}}, "null-2": {"log_sha256": "5a7eab0ca9b23e4c7598aa67f049d294cff3fcd9024d21e0812a0fdc3379ce4f", "qualification": "Candidate-only invalid-domain control; failure to reject is nonpositive, not silently counted as coverage.", "sanitizer_rejection": true, "status": {"exit": 1}}, "payload-0": {"log_sha256": "d41a316b1c1fe828d437118d199ff77bd125c64e818f2337149219eec4deafb2", "qualification": "Candidate-only invalid-domain control; failure to reject is nonpositive, not silently counted as coverage.", "sanitizer_rejection": true, "status": {"exit": 1}}, "payload-1": {"log_sha256": "1f561dda0c10395ec03531042044a11f70bf3b53583467d87ec5615d88f263d7", "qualification": "Candidate-only invalid-domain control; failure to reject is nonpositive, not silently counted as coverage.", "sanitizer_rejection": true, "status": {"exit": 1}}, "payload-2": {"log_sha256": "435fde06065d8a12519c40c9e35d255e0a87734f69b75748f2babb1be592ee22", "qualification": "Candidate-only invalid-domain control; failure to reject is nonpositive, not silently counted as coverage.", "sanitizer_rejection": true, "status": {"exit": 1}}}, "controls_build": "candidate only", "counts": {"arrays": 519, "byte_cases": 768, "callback_cases": 5, "checks": 122116, "length_cases": 768, "ordinary_calls": 2, "param_entries": 518, "raw_entries": 517, "real_stdio_errors": 3, "resumes": 105116, "string_entries": 518, "suspends": 105116, "zero_cases": 6}, "scope": "Both-view finite real stdio logging, disjoint allocated input frames, ordinary parameter/string/raw dispatcher and read-only stream errors. Actual custom-stream callback fixtures are finite observations with explicit source-read order. Printed length/byte counts are literal tested range sizes; actual entry counters separately checked. No general logger/parser/alias/stream/library closure.", "trace": 5, "transcript_sha256": {"candidate": "4d7a9b4c644b15938838f668628717822d4d054567800f548c4a20f3993b86e2", "original": "4d7a9b4c644b15938838f668628717822d4d054567800f548c4a20f3993b86e2"}}

The historical native plan and initial reader expected518 array-helper entries. Both actual native views observed519:517 RawData calls, one direct zero helper and one array call in the NULL/zero Message error branch after its warning. The fixture never asserted the stale total. This was caught before a full reader invocation, so there is no fabricated failed reader run. The mapped old reader/plan are preserved; `validate_replay_final.py` changes only that expected count to519. No proof, native, source, contract or domain retry/change followed.

## Integrity, correction and portable replay

The original 157-file map and primary assets are preserved. Root review caught an unexecuted stale Eva directory; primary-fixed copies 97 files with exactly one Python directory literal changed. Its 100-file second map pins the corrected assets and producer/diff/note. The original producer's replacement-order cause remains explicit. Historical parse evidence uses primary; substantive formal/native use primary-fixed. No substantive retry follows this preparation correction.

Baseline capture is diagnostic and has no SDK fingerprint. Every separate parse/formal/native phase starts full source/header/config/task/resolved-tool capture plus all 751 installed share files and 32,376 SDK/toolchain files. The legacy wrapper flag's historical spelling does not imply these phases lacked capture. No whole-host/dynamic-library/Python-module hermeticity is claimed. Forty-one original/candidate source pairs and four historical common C/H annotation differences from main remain explicit. All 27,318 prior files remain guarded.

Readers are mapped before invocation. `run_reader.py` records exact argv, reader/wrapper/Python bytes and task before/after hashes, using fresh external outputs. These records are contemporaneous, not reconstructed or retrospective. The final portable validator `validate_replay_final.py` receives explicit baseline/phase/assets/SDK paths and permits genuine solver variance; it performs no proof/test rerun and writes only its external output. Historical source/seal guards remain separate.

From the chosen CycloneTCP snapshot, create a fresh diagnostic baseline with `run_baseline.py --assets ASSETS --out BASELINE`. Replay historical parse with primary, and fixed formal/native with primary-fixed:

```sh
python3 "$ASSETS/capture_native_sdk.py" --baseline "$BASELINE" --assets "$PHASE_ASSETS" --child-out "$PHASE_OUT" --out "$SDK_OUT" -- python3 "$PHASE_ASSETS/run_variable.py" --run "$BASELINE" --assets "$PHASE_ASSETS" --out "$PHASE_OUT" --phase all
```

Parse-only uses `--phase parse`; native uses run_native.py without --phase. Run sequentially with fresh output directories. The read-only validator uses repeated `--phase NAME=OUTPUT`, `--phase-assets NAME=ASSETS`, `--outer NAME=SDK_OUTPUT`, plus explicit `--assets`, `--baseline` and fresh external `--out`.

The patch passes dry-run against captured originals. The 31 policy and 15 feature tests pass with stable inputs. All source/contract/library/model/caller/native-control qualifications remain; reviewed/accepted/certified are false.


The first recorded postprocessing check (checks-01) exited 1 because patch resolved the relative -i path after changing directory with -d. Its inputs, reader and review map remained unchanged; no policy or feature test was invoked. The unchanged mapped checker then ran once in fresh checks-02 with absolute explicit paths: patch dry-run and the first actual 31 policy plus 15 feature tests passed. This is a path-corrected postprocessing invocation, not a proof/native rerun or a test retry. The failed record remains nonpositive and is preserved in full.
