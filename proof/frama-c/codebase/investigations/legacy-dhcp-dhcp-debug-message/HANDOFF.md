# dhcpDumpMessage — qualified investigation

`dhcp/dhcp_debug.c:dhcpDumpMessage:1` remains **investigate**. `reviewed=false`, `accepted=false`, `certified=false`. No independent target certificate or effective false-post certificate was obtained in any selected profile. Production executable bodies and installed models are unchanged. This record supplies source-bound diagnostics, finite actual-body observations, and replay tools; it does not install a contract or close an ordinary network path.

## Exact candidate scopes

`primary-fixed` is intentionally an incomplete broad functional diagnostic. It requires an object pointer only for nonzero length; readable/initialized emitted bytes only for `0<length<240`; readable/initialized `op`, `htype`, `hlen`, `hops`, `xid`, `secs`, `flags`, `ciaddr`, `yiaddr`, `siaddr`, `giaddr`, `chaddr`, and `magicCookie` for `length>=240`; and one readable/initialized first option-code byte for `length>240`. It does not initialize `unused`, `sname`, or `file`, impose a maximum length, require full option-tail storage, preserve a first END byte, or constrain arbitrary real logging effects. Later TLV/payload/error-prefix accesses and callback/alias/lifetime requirements remain open. Two actual native controls satisfy the intended entry-domain requirements yet reach an out-of-bounds option-length read. They are unsafe candidate-domain holes, not successful exclusions.

`short-fixed` adds `length<240` to the same guarded requirements. It excludes legitimate header-only, first-END and full-option calls. Zero length still invokes the real warning and array logger; NULL/zero is not an empty-body theorem. Entry readable/initialized short bytes do not establish preservation across arbitrary stdio callbacks. Neither candidate promises bounded writes, unconditional termination, no exits, logging success, or a successful helper provider. The normal-return clauses are `ERROR_INVALID_LENGTH` for short messages and `{NO_ERROR, ERROR_INVALID_LENGTH}` for full messages. Stronger full-fixture return claims are diagnostic conjectures under live logging and/or stronger than the modular return-set clause.

`public-fixed2` reuses the broad candidate in a separately measured profile enabling `DHCP_CLIENT_SUPPORT` and `DHCP_SERVER_SUPPORT`. Those are the only effective macro-definition differences; DEBUG5, IPv4 enabled and noRTOS remain unchanged. Baseline-disabled receiver bodies are not caller coverage. Exact original Client/Server ProcessMessage spans and their existing contracts are included, with real buffer, clock/time and option-getter bodies. Native-only later parser definitions abort; no successful parser/backend is substituted. Public native executions and their abort control are skipped after strict format failure.

Only Message and the two actual empty noRTOS suspend/resume contracts are changed, identically in C/H/private declarations. All other helper C/H contracts and executable/statement bodies are unchanged. The archive records existing declaration/definition differences instead of silently synchronizing them. Three generated annotation-only patches are against captured dirty originals, not upstream.

## Actual order and boundaries

Short messages log a warning before `debugDisplayArray("  ", message, length)`. Full messages cache the opcode label, then read/log header fields in source order. The four IPv4 address calls use the actual by-value/static-buffer formatter; the MAC formatter and endian expressions are unchanged. Normal header formatting does not read the unused/sname/file bytes.

After subtracting240, a32-bit `uint_t` iterator is compared with the64-bit residual `size_t` length. PAD and END are checked before option length. The code checks `i+1` and `i+1+option->length`, logs the label and length, rereads code for dispatch, calls a real option helper, optionally warns/dumps, then rereads length for the compound increment. Logging can invalidate the earlier guard or change dispatch and subsequent advancement. An outer malformed TLV returns `ERROR_INVALID_LENGTH`; an option-helper error is logged but not propagated. Both option-error dumps start at the original message pointer and use the residual option length. Error-prefix initialization may therefore differ from normal-header initialization.

The native wrap checks exercise only the exact unsigned arithmetic expressions around `UINT32_MAX`; they are not a full-body large-length/stall witness or an external-reachability claim. Ordinary receive paths cap incoming length, and no general reachability was inferred from direct-call controls.

The public receive bodies call real GetLength/At, actual volatile clock and static time formatter, then Dump before the opcode rejection. Their cached message pointer and post-log opcode read remain explicit. NULL interface/context/pseudo-header/UDP/ancillary arguments are intended to be unused on the finite wrong-opcode path, but arbitrary logging may change that path. No clock equality, initialization bridge, alias separation, callback preservation or successful allocation/backend assumption is introduced.

## Independent, modular and control reports

Successful exported JSON obligations only are counted below. Two-field and four-field identities, boolean passed/Valid consistency and actual scheduled functions are checked. Console termination/unreachable categories are retained separately; the noRTOS and endian exports are2 and4 obligations despite console totals6 and8. Failed/interrupted exports remain hash-bound diagnostics, never successful schedules.

| Schedule | Valid / exported goals | RTE Valid / goals |
|---|---:|---:|
| primary-formal/helper-0 | 2/2 | 0/0 |
| primary-formal/helper-1 | 4/4 | 0/0 |
| primary-formal/helper-10 | 11/22 | 9/19 |
| primary-formal/helper-11 | 4/12 | 2/7 |
| primary-formal/helper-14 | 2/5 | 0/3 |
| primary-formal/helper-2 | 7/16 | 5/9 |
| primary-formal/helper-3 | 9/19 | 4/13 |
| primary-formal/helper-4 | 2/15 | 0/12 |
| primary-formal/helper-5 | 8/15 | 6/11 |
| primary-formal/helper-6 | 10/18 | 8/14 |
| primary-formal/helper-7 | 4/10 | 2/6 |
| primary-formal/helper-8 | 2/7 | 0/4 |
| primary-formal/helper-9 | 10/18 | 8/15 |
| primary-formal/proofFirstEnd | 4/20 | 1/1 |
| primary-formal/proofHelperError | 4/20 | 1/1 |
| primary-formal/proofHugeEnd | 4/20 | 1/1 |
| primary-formal/proofMalformed | 4/20 | 1/1 |
| primary-formal/proofMissingLength | 4/20 | 1/1 |
| primary-formal/proofPadEnd | 4/20 | 1/1 |
| primary-formal/proofShort239 | 17/19 | 0/0 |
| primary-formal/proofShortByte | 17/19 | 0/0 |
| primary-formal/proofShortZero | 19/19 | 0/0 |
| public-formal/helper-0 | 29/70 | 23/37 |
| public-formal/helper-1 | 29/98 | 23/61 |
| public-formal/helper-2 | 24/24 | 9/9 |
| public-formal/helper-3 | 25/39 | 13/19 |
| public-formal/helper-4 | 15/19 | 13/13 |
| public-formal/helper-5 | 1/1 | 1/1 |
| public-formal/helper-6 | 59/61 | 23/24 |
| public-formal/missing-and-admitted | 0/2 | 0/0 |
| public-formal/proofClientWrongOpcode | 2/2 | 0/0 |
| public-formal/proofServerWrongOpcode | 2/2 | 0/0 |
| short-formal/missing-and-admitted | 35/57 | 0/0 |
| short-formal/proofShort239 | 18/20 | 0/0 |
| short-formal/proofShortByte | 18/20 | 0/0 |
| short-formal/proofShortZero | 20/20 | 0/0 |

- primary-formal/false-post-dhcpDumpMessage: {"exit": 1}; nonpositive incomplete_attempts.
- primary-formal/helper-12: {"exit": 1}; nonpositive incomplete_attempts.
- primary-formal/helper-13: {"exit": 1}; nonpositive incomplete_attempts.
- primary-formal/independent-dhcpDumpMessage: {"exit": 1}; nonpositive incomplete_attempts.
- primary-formal/missing-and-admitted: {"exit": 1}; nonpositive incomplete_attempts.
- primary-formal/proofSparseHeader: {"exit": 1}; nonpositive incomplete_attempts.
- public-formal/false-post-dhcpDumpMessage: {"exit": 1}; nonpositive incomplete_attempts.
- public-formal/independent-dhcpDumpMessage: {"exit": 1}; nonpositive incomplete_attempts.
- short-formal/false-post-dhcpDumpMessage: {"exit": 1}; nonpositive incomplete_attempts.
- short-formal/independent-dhcpDumpMessage: {"exit": 1}; nonpositive incomplete_attempts.
- public-native/candidate: {"not_run": true, "positive_evidence": false, "reason": "Strict production build failed; no executable/run/control success inferred."}; nonpositive native_skipped.
- public-native/original: {"not_run": true, "positive_evidence": false, "reason": "Strict production build failed; no executable/run/control success inferred."}; nonpositive native_skipped.

Target/false-post attempts hit the original IPv4 by-value address-of-logic-value model error. The broad missing/admitted batch and sparse-header attempt also encounter unsupported unsized-array validity. No missing/empty report is a successful control. The short missing-requirement batch is modular only; its exact named requirements and zero RTE goals are retained. The public wrong-opcode callers'2/2 exports consist only of permissive `terminates false` / `exits true` clauses. Public NULL-buffer0/2 consists only of default termination/exit goals, not a NULL-storage requirement check. No caller score is transferred to independent target/helper closure. Entry initialization is a conservative scope restriction: calls whose logging initializes bytes only before later reads, or exits before later header reads, need not satisfy it. Such legitimate paths are not claimed covered.

## Native and finite Eva/From evidence

- primary-native: {"arrays": 245, "checks": 35048, "helper0": 3, "helper1": 1, "helper2": 1, "helper3": 1, "helper4": 1, "helper5": 1, "helper6": 2, "helper7": 1, "helper8": 1, "helper9": 1, "messages": 251, "real_stdio_errors": 1, "resumes": 33159, "short_cases": 240, "suspends": 33159}
- public-native: {"build_and_run_status": {"candidate-native-compile": {"exit": 1}, "candidate-native-run": {"not_run": true, "positive_evidence": false, "reason": "Strict production build failed; no executable/run/control success inferred."}, "candidate-strict-syntax": {"exit": 0}, "original-native-compile": {"exit": 1}, "original-native-run": {"not_run": true, "positive_evidence": false, "reason": "Strict production build failed; no executable/run/control success inferred."}, "original-strict-syntax": {"exit": 0}}, "positive_evidence": false}
- short-native: {"arrays": 241, "checks": 34898, "helper0": 0, "helper1": 0, "helper2": 0, "helper3": 0, "helper4": 0, "helper5": 0, "helper6": 0, "helper7": 0, "helper8": 0, "helper9": 0, "messages": 241, "real_stdio_errors": 1, "resumes": 32972, "short_cases": 240, "suspends": 32972}

Both primary/short positive runs use actual source bodies, strict formats, real libc allocations/streams and entry-count instrumentation only. Short lengths0..239 have an independent warning/hex oracle; a read-only stream produces a real stdio error while the source return behavior is checked. Broad cases cover header/END/PAD/error behavior, residual-prefix dumps, all ten helper dispatches, two real GNU cookie callback mutations, and isolated unsigned expressions. Checks are finite, not general logger/model/callback correctness.

Broad full cases use a600-byte backing array and compare only the supplied prefix. Short cases compare the emitted prefix. These are not whole-backing-object frame guarantees. The admitted tail/END-mutation controls allocate exactly241 bytes. Primary controls are candidate-only: NULL short load (UBSan), short-tail/header storage failures (ASan), and two admitted option-length overflows (ASan). Short has only its two candidate-only storage controls. The latter admitted controls are not rejected-precondition successes. No external exploitability or network reachability is claimed.

| Finite actual-body fixture | Selected statuses | From statuses |
|---|---|---|
| primary-formal/proofFirstEnd | {"Dead": 219, "Unknown": 5, "Valid": 159} | {"Valid": 2} |
| primary-formal/proofHelperError | {"Dead": 164, "Unknown": 5, "Valid": 214} | {"Valid": 2} |
| primary-formal/proofHugeEnd | {"Dead": 219, "Unknown": 5, "Valid": 159} | {"Valid": 2} |
| primary-formal/proofMalformed | {"Dead": 193, "Unknown": 5, "Valid": 185} | {"Valid": 2} |
| primary-formal/proofMissingLength | {"Dead": 197, "Unknown": 5, "Valid": 181} | {"Valid": 2} |
| primary-formal/proofPadEnd | {"Dead": 218, "Unknown": 5, "Valid": 160} | {"Valid": 2} |
| primary-formal/proofShort239 | {"Dead": 314, "Valid": 60} | {} |
| primary-formal/proofShortByte | {"Dead": 314, "Valid": 60} | {} |
| primary-formal/proofShortZero | {"Dead": 331, "Valid": 43} | {} |
| primary-formal/proofSparseHeader | {"Dead": 228, "Unknown": 5, "Valid": 149} | {"Valid": 2} |
| public-formal/proofClientWrongOpcode | {"Dead": 241, "Unknown": 12, "Valid": 250} | {"Unknown": 1, "Valid": 3} |
| public-formal/proofServerWrongOpcode | {"Dead": 241, "Unknown": 12, "Valid": 250} | {"Unknown": 1, "Valid": 3} |
| short-formal/proofShort239 | {"Dead": 170, "Valid": 62} | {} |
| short-formal/proofShortByte | {"Dead": 170, "Valid": 62} | {} |
| short-formal/proofShortZero | {"Dead": 187, "Valid": 45} | {} |

Eva/From rows are finite actual-body contexts under the captured models. All seven CSV fields, literal multiline continuations and duplicate rows are preserved. Dead and invalid/unreachable successors are not caller coverage. From outputs, assigns clauses, RTE goals and native frame observations are separate evidence classes.

## Format/model qualifications

In the enabled public profile, `PRIuSIZE` is `"u"` while `size_t` is unsigned long/8 bytes. `-U__linux__/-U__FreeBSD__` selects the compiler-port fallback instead of the Linux `zu` branch. Original receive-log lines client_misc.c819/server_misc.c165 (extracted50/152) fail unchanged strict native compilation in both views. Frama prints `(unsigned int)length` in both calls. Public WP/Eva is translated-call diagnostics; no native semantic equivalence or successful public runtime observation follows. No warning suppression, source fix, successful logger stub or format-provider replacement is used.

Full command warning matrix includes failed and successful stages.

- primary-formal/false-post-dhcpDumpMessage: {"address_of_logic_value": ["Address of logic value (Mint_109[(shiftfield_F122_giaddr message_6)])"], "skipped_alignment_checks": true, "skipped_function_pointer_checks": true}
- primary-formal/helper-0: {"skipped_alignment_checks": true, "skipped_function_pointer_checks": true}
- primary-formal/helper-1: {"skipped_alignment_checks": true, "skipped_function_pointer_checks": true}
- primary-formal/helper-10: {"skipped_alignment_checks": true, "skipped_function_pointer_checks": true}
- primary-formal/helper-11: {"skipped_alignment_checks": true, "skipped_function_pointer_checks": true}
- primary-formal/helper-12: {"address_of_logic_value": ["Address of logic value (Mint_7[(global L_ipAddr_8944)])"], "skipped_alignment_checks": true, "skipped_function_pointer_checks": true}
- primary-formal/helper-13: {"address_of_logic_value": ["Address of logic value (Mint_7[(global L_ipAddr_8954)])"], "skipped_alignment_checks": true, "skipped_function_pointer_checks": true}
- primary-formal/helper-14: {"skipped_alignment_checks": true, "skipped_function_pointer_checks": true}
- primary-formal/helper-2: {"skipped_alignment_checks": true, "skipped_function_pointer_checks": true}
- primary-formal/helper-3: {"skipped_alignment_checks": true, "skipped_function_pointer_checks": true}
- primary-formal/helper-4: {"skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "union_unsoundness": 7}
- primary-formal/helper-5: {"skipped_alignment_checks": true, "skipped_function_pointer_checks": true}
- primary-formal/helper-6: {"skipped_alignment_checks": true, "skipped_function_pointer_checks": true}
- primary-formal/helper-7: {"skipped_alignment_checks": true, "skipped_function_pointer_checks": true}
- primary-formal/helper-8: {"skipped_alignment_checks": true, "skipped_function_pointer_checks": true}
- primary-formal/helper-9: {"skipped_alignment_checks": true, "skipped_function_pointer_checks": true}
- primary-formal/independent-dhcpDumpMessage: {"address_of_logic_value": ["Address of logic value (Mint_109[(shiftfield_F122_giaddr message_6)])"], "skipped_alignment_checks": true, "skipped_function_pointer_checks": true}
- primary-formal/missing-and-admitted: {"skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "union_unsoundness": 1, "unsized_array_validity": 1}
- primary-formal/proofFirstEnd: {"skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "union_unsoundness": 1}
- primary-formal/proofHelperError: {"skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "union_unsoundness": 1}
- primary-formal/proofHugeEnd: {"skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "union_unsoundness": 1}
- primary-formal/proofMalformed: {"skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "union_unsoundness": 1}
- primary-formal/proofMissingLength: {"skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "union_unsoundness": 1}
- primary-formal/proofPadEnd: {"skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "union_unsoundness": 1}
- primary-formal/proofShort239: {"skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "union_unsoundness": 1}
- primary-formal/proofShortByte: {"skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "union_unsoundness": 1}
- primary-formal/proofShortZero: {"skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "union_unsoundness": 1}
- primary-formal/proofSparseHeader: {"skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "union_unsoundness": 7, "unsized_array_validity": 1}
- public-formal/false-post-dhcpDumpMessage: {"address_of_logic_value": ["Address of logic value (Mint_109[(shiftfield_F122_giaddr message_6)])"], "inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- public-formal/helper-0: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "union_unsoundness": 1, "variadic_type_warnings": 2}
- public-formal/helper-1: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "union_unsoundness": 3, "variadic_type_warnings": 2}
- public-formal/helper-2: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- public-formal/helper-3: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- public-formal/helper-4: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- public-formal/helper-5: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- public-formal/helper-6: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- public-formal/independent-dhcpDumpMessage: {"address_of_logic_value": ["Address of logic value (Mint_109[(shiftfield_F122_giaddr message_6)])"], "inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- public-formal/missing-and-admitted: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- public-formal/parse: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- public-formal/parse-callers.c: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- public-formal/parse-false-dhcpDumpMessage: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- public-formal/parse-negative.c: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- public-formal/proofClientWrongOpcode: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- public-formal/proofClientWrongOpcode-eva: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- public-formal/proofServerWrongOpcode: {"inserted_cast_warnings": 2, "skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "variadic_type_warnings": 2}
- public-formal/proofServerWrongOpcode-eva: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- public-parse/parse: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- public-parse/parse-callers.c: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- public-parse/parse-false-dhcpDumpMessage: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- public-parse/parse-negative.c: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- rejected-order-parse/parse: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- rejected-order-parse/parse-callers.c: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- rejected-order-parse/parse-false-dhcpDumpMessage: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- rejected-order-parse/parse-negative.c: {"inserted_cast_warnings": 2, "variadic_type_warnings": 2}
- short-formal/false-post-dhcpDumpMessage: {"address_of_logic_value": ["Address of logic value (Mint_109[(shiftfield_F122_giaddr message_6)])"], "skipped_alignment_checks": true, "skipped_function_pointer_checks": true}
- short-formal/independent-dhcpDumpMessage: {"address_of_logic_value": ["Address of logic value (Mint_109[(shiftfield_F122_giaddr message_6)])"], "skipped_alignment_checks": true, "skipped_function_pointer_checks": true}
- short-formal/missing-and-admitted: {"skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "union_unsoundness": 1, "unsized_array_validity": 1}
- short-formal/proofShort239: {"skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "union_unsoundness": 1}
- short-formal/proofShortByte: {"skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "union_unsoundness": 1}
- short-formal/proofShortZero: {"skipped_alignment_checks": true, "skipped_function_pointer_checks": true, "union_unsoundness": 1}

Existing by-value/static-buffer formatter, string/memcpy initialization/frame and stdio specifications remain explicit boundaries. Packed/byte pointer casts, MAC Typed union warnings, merged declarations, skipped checks and open helper requirements are retained by exact schedule. Typed is used for evidence; no Bytes closure or model editing. Header/source histories are bound, including the four historical common C/H annotation differences from main with equal executable tokens.

## Capture, preparation and replay

The fresh automatic baseline is diagnostic and has no SDK fingerprint. Every separate parse/formal/native phase starts with all751 installed share files and32,376 SDK/toolchain files captured, including driver/gen files, generated config, Why3 input, source/header/driver bytes and resolved tools. Eleven inner and eleven outer captures are retained, plus the baseline capture. This is not a whole-host/dynamic-library/Python-module freeze.

Original preparation failures and partial bytes are retained without invented frozen execution records. The rejected flexible-array spelling is followed by an exact12-file matched-contract address-spelling correction. The first public private-preprocessing order fails its feature guard; the old reader's unchecked token-equality output remains nonpositive. A fresh public-only driver changes include ordering, and the strict reader checks each preprocessing exit before body comparison. Primary/short diagnostics were not repeated for that correction. All nine initial reader invocations have contemporaneous maps/argv/input guards. V1/V2 final-reader lineage and all final recorded reader invocations are retained; no retrospective reader capture is claimed.

Run from the snapshot's CycloneTCP directory. Fresh outputs must be outside archived assets; never reuse an old output directory or an old main-tree command path. `run_baseline.py --assets ASSETS --out FRESH_BASELINE` generates a fresh local profile directly at that output (no implicit `/run`). Baseline limits are diagnostic15s; substantive limits remain wall120s/prover1s/par1.

For each selected profile (`primary-fixed`, `short-fixed`, `public-fixed2`), invoke `capture_native_sdk.py --baseline BASELINE --assets PROFILE --child-out OUTPUT --out SDK_OUTPUT -- python3 PROFILE/run_message.py --run BASELINE --assets PROFILE --out OUTPUT --phase parse` or `--phase all`. Native uses the same wrapper with `PROFILE/run_native.py` and no `--phase`. Exact historical phase argv and correction lineage are in the pinned intended-argv files; replace roots via these explicit arguments for fresh replay. Public strict failure must retain skipped executable-dependent runs.

The portable read-only validator accepts `--baseline`, `--assets`, repeated `--phase NAME=OUTPUT`, `--phase-assets NAME=PROFILE`, `--outer NAME=SDK_OUTPUT`, optional actually rejected historical phases, and a fresh external `--out`. It does not rerun proofs/tests or check central queue/history. Historical maps, prior seals and current/main source comparisons are separate in `audit_archive.py`. Map each reader before invocation with `run_reader.py`; copy only closed outputs with `copy_reader_output.py`. Final tools and actual wrapper/reader/tool hashes and argv are recorded in the machine-readable result and seal invocation.

All three annotation-only patches pass dry-run against captured dirty originals. The31 policy and15 feature tests pass with stable inputs. These checks do not close target/model/helper/caller/domain gaps; target remains unaccepted.

The first archive reader (archive-01) exited 1 with unchanged task inputs, reader and map: its matcher omitted the actual `const char_t *formatSystemTime` return spelling. That failed audit and its partial outputs remain nonpositive. A fresh reader changes only that return-type spelling and runs separately as archive-02. The completed validator was not repeated; no proof/native execution was repeated, and no policy/feature test ran before the archive failure. The first actual test invocations are retained under checks-01. Exact old/new tools, failure hashes and intended continuation are in archive-reader-correction.json and archive-correction-plan.json.
