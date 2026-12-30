# DHCP debug scalar helpers — source-bound investigation

Targets are `dhcpDumpBoolean`, `dhcpDumpInt8`, `dhcpDumpInt16`, and `dhcpDumpInt32` in `dhcp/dhcp_debug.c`. All remain investigate, reviewed=false, accepted=false, certified=false. No production executable, installed model, shared configuration or central queue change is part of this batch.

## Profile, candidate domains and source order

The fresh automatic baseline enables IPv4 and `DHCP_TRACE_LEVEL=5` for this debug source. These are the actual DEBUG-enabled bodies. Their absence in a disabled profile is not proof. Platform undefines, no-RTOS profile and all baseline command inputs remain explicit.

Each target first reads `option->length`. The candidate requires an object pointer and readable initialized length, but does not require the unused option code. Payload storage/initialization is required only when length is exactly 1, 1, 2 or 4 respectively. No writable input, whole-object initialization, blanket separation or storage for an oversized rejected payload is required. NULL is not a legitimate early error because length is always dereferenced.

The wrong-length behavior promises `ERROR_INVALID_OPTION`, no writes and conditional termination/no exits. The exact-length behavior promises `NO_ERROR` only upon normal return; its logging effects, termination and exits remain open. The behavior partition is explicit. Old length is used for the exit condition, so no preservation of the live length across logging is assumed. The return specification is not a theorem about formatted output or library success.

Boolean and Int8 invoke the actual no-RTOS suspend helper before evaluating their fprintf arguments. Boolean reads byte zero twice, with unspecified argument evaluation order and no intervening source callback. Int16/Int32 read the actual LOAD16BE/LOAD32BE bytes into a local integer before suspension, then log the cached value. Actual resume is reached after fprintf even when fprintf reports an ordinary I/O error. The two empty no-RTOS helper bodies receive exactly matched no-exit/termination/empty-frame contracts and independent selections. No successful logger or backend is substituted.

LOAD16BE casts bytes to uint16 then promotes to the captured 32-bit int for shifts; LOAD32BE shifts uint32 values. Dedicated wrappers check the actual macro expressions against base-256 arithmetic. These wrappers are separate diagnostics, not assumed providers or a replacement for target obligations. No cryptographic or security property is investigated.

The sole production caller found is actual `dhcpDumpMessage`. Its header logging and formatters precede option dispatch. It checks option code/length and bounds, invokes the scalar helper, may log a scalar error and array contents, and rereads option length for loop advance. Its arbitrary length, packed/byte initialization, loops, formatting, stream mutation and lifetime/frame issues remain open. Successful target contracts do not establish preservation for this general caller. A custom stream or reentrant I/O environment is outside the finite native FILE observations.

## Declaration, preprocessing and library boundaries

Six target/helper C/H/private contracts match exactly. Other helper clauses and executable bodies remain captured originals. The private header deliberately includes core/net and DHCP common types without importing debug.h early. Native preprocessing compares twelve selected bodies with and without that header; their literal/comment-aware body tokens match. Raw preprocessed files include different declaration context and are recorded separately. This does not claim whole-unit or analyzer transformation equivalence.

Native inttypes defines PRIu8, PRIu16 and PRIu32 as `u`; installed Frama-C inttypes produces `hhu`, `hu`, and `u`. Both native original/candidate strict syntax profiles pass, and the initial analyzer reports no Variadic type warning, but those format strings are distinct. Exact generated fprintf/sprintf interfaces, signatures, stream effects and header hashes are retained. No general stdio/format equivalence or installed-model correctness follows from warning absence or finite native output agreement.

Actual IPv4/MAC formatters, CPU endian helpers and array logger are supplied unchanged and independently selected. Existing byte/packed/static-buffer/string, helper-precondition, frame, termination and local-assertion cuts remain separate. The installed models, Typed warnings and skipped checks are not repaired or silently accepted. No successful initialization or callback/frame bridge is introduced.

## Fixed formal and finite caller evidence

All substantive commands use Typed, one prover job, the one-second portfolio and 120-second command wall limit. Exact nonempty exports retain four-field goal identity, unique `(goal,behavior)`, boolean passed/Valid agreement, all raw warnings and actual argv. Missing/empty controls remain nonpositive. Console categories without exported identities are not synthetic goals.

| Schedule | Valid / goals | RTE valid / goals |
|---|---:|---:|
| formal/address-helper | 9/19 | 4/13 |
| formal/array-logger | 7/16 | 5/9 |
| formal/endian-helpers | 4/4 | 0/0 |
| formal/false-post-dhcpDumpBoolean | 0/1 | 0/0 |
| formal/false-post-dhcpDumpInt16 | 0/1 | 0/0 |
| formal/false-post-dhcpDumpInt32 | 0/1 | 0/0 |
| formal/false-post-dhcpDumpInt8 | 0/1 | 0/0 |
| formal/independent-dhcpDumpBoolean | 22/24 | 6/6 |
| formal/independent-dhcpDumpInt16 | 28/30 | 14/15 |
| formal/independent-dhcpDumpInt32 | 33/34 | 19/19 |
| formal/independent-dhcpDumpInt8 | 16/17 | 4/4 |
| formal/load-macro-oracles | 23/26 | 21/22 |
| formal/mac-helper | 2/15 | 0/12 |
| formal/missing-Boolean | 5/15 | 0/0 |
| formal/missing-Int16 | 5/15 | 0/0 |
| formal/missing-Int32 | 5/15 | 0/0 |
| formal/missing-Int8 | 5/15 | 0/0 |
| formal/proofBooleanValid | 2/6 | 0/0 |
| formal/proofInt16Valid | 2/6 | 0/0 |
| formal/proofInt32Valid | 2/6 | 0/0 |
| formal/proofInt8Valid | 2/6 | 0/0 |
| formal/proofMessageScalars | 53/54 | 51/51 |
| formal/proofReadonlyRejected | 5/29 | 0/0 |
| formal/proofRejected | 7/31 | 0/0 |
| formal/scheduler-helper | 2/2 | 0/0 |

Incomplete attempts and command failures:

- formal/ordinary-message: {"exit": 1}; console scheduled ; no complete JSON evidence.

Full warning matrix retains all merged contracts, skipped checks and model boundaries.

- formal/address-helper: {"incompatible_pointer_casts": 1}
- formal/array-logger: {"incompatible_pointer_casts": 1}
- formal/mac-helper: {"union_unsoundness": 7}
- formal/missing-Boolean: {"unsized_array_validity_warning": true}
- formal/missing-Int16: {"unsized_array_validity_warning": true}
- formal/missing-Int32: {"unsized_array_validity_warning": true}
- formal/missing-Int8: {"unsized_array_validity_warning": true}
- formal/proofBooleanValid: {"incompatible_pointer_casts": 1}
- formal/proofInt16Valid: {"incompatible_pointer_casts": 1}
- formal/proofInt32Valid: {"incompatible_pointer_casts": 1}
- formal/proofInt8Valid: {"incompatible_pointer_casts": 1}
- formal/proofMessageScalars: {"incompatible_pointer_casts": 1}
- formal/proofReadonlyRejected: {"unsized_array_validity_warning": true}
- formal/proofRejected: {"unsized_array_validity_warning": true}
- formal/ordinary-message: {"incompatible_pointer_casts": 4}

The seven finite actual-body Eva fixtures are separate from modular WP and independent target/helper schedules. Full seven-column CSVs preserve literal continuations and duplicates. Dead/pruned/invalid/Unknown successors do not count as caller coverage. An assigns result is not an implicit new From relation.

| Actual-body fixture | Selected status totals | From status totals |
|---|---|---|
| formal/proofBooleanValid | {"Dead": 259, "Valid": 31} | {} |
| formal/proofInt16Valid | {"Dead": 247, "Valid": 43} | {} |
| formal/proofInt32Valid | {"Dead": 239, "Valid": 51} | {} |
| formal/proofInt8Valid | {"Dead": 262, "Valid": 28} | {} |
| formal/proofMessageScalars | {"Dead": 40, "Unknown": 5, "Valid": 290} | {"Valid": 2} |
| formal/proofReadonlyRejected | {"Dead": 260, "Valid": 51} | {} |
| formal/proofRejected | {"Dead": 260, "Valid": 51} | {} |

Wrong-length callers include a sparse header with unused code uninitialized and const headers. Exact-length callers use bounded byte arrays cast to the packed option view; their byte/object/model requirements remain explicit. The ordinary message caller uses a finite initialized packet containing four scalar options. Its modular assertion is a conjecture relative to the inherited weak message contract, not an accepted full message provider. False posts are inserted globally before behaviors; missing pointer, length initialization and payload requirements are tested per target. An unexpectedly Valid intended-missing requirement is an ineffective exclusion control, not a successful permission test.

## Native scope and error controls

Both original and candidate fixtures use actual source bodies, entry instrumentation and real libc. They test all 255 wrong lengths per target with header-only storage plus four const headers. Exact-length observations cover all 256 Boolean/Int8 and 65,536 Int16 values, plus sixteen explicit Int32 boundaries/byte patterns. They check normal return, disjoint allocated input bytes, scheduler entry counts and exact scalar output lines. The output oracle uses unsigned-long snprintf reference formatting and shares libc; it is finite evidence, not an independent universal formatter or library theorem. Actual transcripts are retained. The four const-header calls check returns and aggregate absence of logging; unlike allocated headers, they have no separate bytewise before/after comparison. Const local storage is not a write-protected negative control.

A real well-formed DhcpMessage containing all four scalar options checks dispatch entries, return and whole-byte packet frame. A NULL/zero-length message exercises its actual short-message error path separately. These observations do not cover the general message parser, arbitrary aliases, stream callbacks, reentrancy or packet lifetime. The formal byte-array fixtures and native packed packet cast retain their captured compiler/model qualifications.

Four additional valid scalar calls use a real readonly FILE. The fixture checks actual stdio error flags while the scalar functions still normally return NO_ERROR. Fopen/malloc failures are not replaced with success: a failed fixture resource check remains a failed native attempt. Eight candidate-only sanitizer controls call each target with NULL or with an exact-length header lacking payload storage; they are separate from both-view positive observations. A failed build, missing executable or ineffective sanitizer control is nonpositive.

- native: {"actual_libc_and_tools": {"/lib/x86_64-linux-gnu/libc.so.6": "c7d1c3f3650a75cfca10e5dc4878552620ee1d7599b6d6b3746845a655769ac5", "/usr/bin/ldd": "4f4e35aa4715e0cc2a8f3feb7f0945718da7ce328757d0abbfaddc0239238ed6", "/usr/bin/nm": "e82c82e0071b0caecf9197b583b89ba73965a914e3b4a3be7baab89b0ade81a1"}, "controls": {"null-0": {"log_sha256": "109c8efdb91ec82e93bbe30b19476c88c7a3a23182368f1d3c632609de87b27d", "qualification": "Candidate-only invalid-domain control; failure to reject is nonpositive, not silently counted as coverage.", "sanitizer_rejection": true, "status": {"exit": 1}}, "null-1": {"log_sha256": "93e9b0c3c7340680c19494314b1f21e5b16fa22da368efec81c23a834f0557d7", "qualification": "Candidate-only invalid-domain control; failure to reject is nonpositive, not silently counted as coverage.", "sanitizer_rejection": true, "status": {"exit": 1}}, "null-2": {"log_sha256": "03ef05cd46afd22680f9053c1ce2b7f5befe446b1e3e2abd247fe095ca21b88f", "qualification": "Candidate-only invalid-domain control; failure to reject is nonpositive, not silently counted as coverage.", "sanitizer_rejection": true, "status": {"exit": 1}}, "null-3": {"log_sha256": "ff54695e900039c68de62d6d8e7bc51d2708f0f9a76ff5a1da28172eb01edacb", "qualification": "Candidate-only invalid-domain control; failure to reject is nonpositive, not silently counted as coverage.", "sanitizer_rejection": true, "status": {"exit": 1}}, "payload-0": {"log_sha256": "a3b05276cba10ff8cfd58c487795419623b764dba51910d0d76d5ada7f349863", "qualification": "Candidate-only invalid-domain control; failure to reject is nonpositive, not silently counted as coverage.", "sanitizer_rejection": true, "status": {"exit": 1}}, "payload-1": {"log_sha256": "6bf2d1d1c52f3ce0639b24f36fc4d5d2f7ce16182a2c87af96f08fd296c33d3d", "qualification": "Candidate-only invalid-domain control; failure to reject is nonpositive, not silently counted as coverage.", "sanitizer_rejection": true, "status": {"exit": 1}}, "payload-2": {"log_sha256": "fba889cc4da1ae6db8452b54094fb863ceb036eeafabb311e5217770209c5755", "qualification": "Candidate-only invalid-domain control; failure to reject is nonpositive, not silently counted as coverage.", "sanitizer_rejection": true, "status": {"exit": 1}}, "payload-3": {"log_sha256": "ad665702c2a724d970271024e7eb974a5a921b92dbed97842573c1efb4845ac8", "qualification": "Candidate-only invalid-domain control; failure to reject is nonpositive, not silently counted as coverage.", "sanitizer_rejection": true, "status": {"exit": 1}}}, "controls_build": "candidate only", "counts": {"bool_entries": 514, "bool_values": 256, "checks": 332401, "int16_entries": 65794, "int16_values": 65536, "int32_entries": 274, "int32_values": 16, "int8_entries": 514, "int8_values": 256, "ordinary_calls": 2, "real_stdio_errors": 4, "rejected": 1024, "resumes": 66091, "suspends": 66091}, "scope": "Both-view finite real stdio logging, disjoint allocated input frames, ordinary scalar dispatcher and read-only stream errors. Printed value counts are literal tested range sizes; actual entry counters separately checked. No general logger/parser/alias/stream/library closure.", "trace": 5, "transcript_sha256": {"candidate": "ed053093e7053775029f8a864810c61ae9479cfd25a13b9d990fd9edd1f08c5d", "original": "ed053093e7053775029f8a864810c61ae9479cfd25a13b9d990fd9edd1f08c5d"}}

## Integrity, correction history and replay

The initial map contains 151 assets and 51 baseline bindings. Coordinator review caught the stale native-driver baseline directory before execution. The original primary directory and map remain byte-for-byte unchanged. `primary-fixed` differs only in the native directory literal; the corrected map pins 104 files and retains the original map. The original parse captures still refer to the unmodified primary assets. No proof/native retry was used for this preparation correction.

The automatic baseline is a 15-second diagnostic with stable source/model capture and no native SDK fingerprint. Every separate parse/formal/native phase starts full project/header/config/task/resolved-tool capture, all 751 installed share files including .drv/.gen, and 32,376 native SDK/toolchain files. The legacy wrapper flag keeps its historical spelling without implying these separate phases lacked capture. No whole-host/dynamic-library/Python-module hermeticity is claimed. Forty-one original/candidate C/H pairs and inherited four common-header annotation differences from main remain explicit. All 26,280 prior sealed files remain guarded.

The auxiliary formal-only reader output at `../dhcp-debug-scalars-validation-formal01` is retrospectively identified postprocessing, outside both reviewed preexecution maps. `auxiliary-reader-provenance.json` pins its existing output bytes and preserved reader lineage. Its argv is reconstructed from resolved output bindings; no durable exact invocation or reader execution freeze exists, and the identified reader hash is retrospective. The formal/SDK captures were audited inputs, not a capture of that reader. The separately recorded final read-only invocation supplies fresh validation without retroactively repairing this history.

From the selected CycloneTCP snapshot, create a fresh diagnostic baseline with `run_baseline.py --assets ASSETS --out BASELINE`. Use the original primary assets for replay of the historical parse and primary-fixed for the approved formal/native phases. The corrected assets differ only in the native driver profile path.

```sh
python3 "$ASSETS/capture_native_sdk.py" --baseline "$BASELINE" --assets "$PHASE_ASSETS" --child-out "$PHASE_OUT" --out "$SDK_OUT" -- python3 "$PHASE_ASSETS/run_scalars.py" --run "$BASELINE" --assets "$PHASE_ASSETS" --out "$PHASE_OUT" --phase all
```

Parse-only uses `--phase parse`; native uses run_native.py without --phase. Run sequentially with fresh output directories. The portable read-only validator accepts explicit --assets, --baseline, repeated --phase NAME=OUTPUT, --phase-assets NAME=ASSETS, --outer NAME=SDK_OUTPUT and a fresh external --out. It does not execute proofs/tests or modify inputs, and permits genuine solver-result variance. Historical seal/current-source guards are separate.

The candidate patch passes dry-run application against captured originals. The 31 policy and 15 feature tests pass with stable inputs. Read-only validation preserves its input archive. All target, helper, ordinary-caller, native/model and control qualifications remain; reviewed/accepted/certified are false.
