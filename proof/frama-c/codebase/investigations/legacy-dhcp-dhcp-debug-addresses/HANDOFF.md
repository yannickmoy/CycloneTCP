# DHCP message-type and IPv4 debug helpers

All three targets remain `investigate`; `reviewed=false`, `accepted=false`, and `certified=false`. This is source-bound diagnostic evidence and an annotation-only candidate patch, not a certificate or a successful helper provider.

The selected functions are `dhcpDumpMessageType`, `dhcpDumpIpv4Addr`, and `dhcpDumpIpv4AddrList` in `dhcp/dhcp_debug.c`. The measured profile enables IPv4 and DHCP DEBUG tracing (level 5) with actual no-RTOS bodies. Production executable tokens and installed models are unchanged. The patch is against the worker's captured dirty originals, not upstream.

The MessageType target exports 31 obligations with 28 Valid. Its open goals are `typed_dhcpDumpMessageType_assert_rte_pointer_value` and both `fprintf_va_19` requirements. Both IPv4 target attempts stop with the existing `ipv4.h:581` address-of-logic-value error before exporting JSON. That model failure also blocks the ordinary Message proof, the direct static formatter caller, and the two IPv4 false-post controls. Missing reports are nonpositive, including for controls; no empty or failed attempt supplies a theorem.

## Candidate domain and read order

All targets require an object pointer and readable initialized `length`; the unused `code` field is unconstrained. Type requires one readable initialized payload byte only for entry length 1; single address requires four only for entry length 4. List requires the entry payload only for a positive length divisible by four. Other lengths, list zero, sparse header-only storage and readonly storage remain admitted without unused payload or writable-object requirements. The object-pointer predicate is an explicit representation restriction, not a theorem about forged/interior pointers.

Wrong-length Type/Address and malformed List behaviors propose no writes, termination/no exit and `ERROR_INVALID_OPTION`. Empty List proposes no writes, termination/no exit and `NO_ERROR`. Reached logging behaviors promise only `NO_ERROR` upon normal return; no general logging frame, termination, stream stability or alias/lifetime preservation is claimed. These are candidate clauses with the caller and helper obligations below, not accepted API guarantees.

Type caches its byte and static label before suspend/fprintf/resume. Single address copies four bytes to a local scalar before suspend, the by-value formatter and fprintf. List checks divisibility once, then rereads live length after each log and copies four bytes each visit. Entry bounds/divisibility do not preserve later blocks against a real stream callback. The sole added loop annotation tracks `0 <= i <= 256`, `i % 4 == 0`, and variant `256-i`; it does not assert live payload extent, initialization, stable length or a loop frame.

Five candidate contracts match exact C/H/private interfaces: three targets and the two actual empty no-RTOS helpers. No other helper contract or statement annotation is changed. The existing IPv4 formatter uses a static 16-byte buffer, byte-view input, actual sprintf and an existing separation assertion; its C/H contract addresses the by-value input parameter, returns a nonnull separated pointer and claims termination, but does not establish an initialized readable result string or a bounded frame. `ipv4CopyAddr` is actual memcpy of four bytes. The dedicated copy fixture keeps its open initialization, byte-value, frame and memcpy requirements; no initialized-scalar bridge was assumed. The actual MAC formatter retains Typed union warnings. Array logging, endian helpers and ordinary Message are independently selected but not borrowed as established providers.

## Formal and finite caller evidence

| Schedule | Valid / goals | RTE Valid / goals |
|---|---:|---:|
| formal/address-helper | 9/19 | 4/13 |
| formal/array-logger | 7/16 | 5/9 |
| formal/endian-helpers | 4/4 | 0/0 |
| formal/false-post-dhcpDumpMessageType | 0/1 | 0/0 |
| formal/independent-dhcpDumpMessageType | 28/31 | 10/11 |
| formal/mac-helper | 2/15 | 0/12 |
| formal/missing-Ipv4Addr | 5/20 | 0/0 |
| formal/missing-Ipv4AddrList | 5/20 | 0/0 |
| formal/missing-MessageType | 5/20 | 0/0 |
| formal/proofAddressRejected | 9/10 | 0/0 |
| formal/proofAddressValid | 2/6 | 0/0 |
| formal/proofCopyAddress | 3/9 | 0/0 |
| formal/proofListMalformed | 9/10 | 0/0 |
| formal/proofListValid | 2/6 | 0/0 |
| formal/proofListZero | 9/10 | 0/0 |
| formal/proofMessageAddresses | 62/63 | 60/60 |
| formal/proofReadonlyRejected | 5/22 | 0/0 |
| formal/proofTypeRejected | 9/10 | 0/0 |
| formal/proofTypeValid | 2/6 | 0/0 |
| formal/scheduler-helper | 2/2 | 0/0 |

- formal/false-post-dhcpDumpIpv4Addr: {"exit": 1}; nonpositive incomplete_attempts.
- formal/false-post-dhcpDumpIpv4AddrList: {"exit": 1}; nonpositive incomplete_attempts.
- formal/independent-dhcpDumpIpv4Addr: {"exit": 1}; nonpositive incomplete_attempts.
- formal/independent-dhcpDumpIpv4AddrList: {"exit": 1}; nonpositive incomplete_attempts.
- formal/ordinary-message: {"exit": 1}; nonpositive incomplete_attempts.
- formal/proofFormatterStatic: {"exit": 1}; nonpositive incomplete_attempts.

These are independent source WP schedules and modular fixture obligations, separately identified. No combined Eva/WP theorem is claimed. Actual-body Eva/From is finite-context evidence; Dead and unreachable successors are not caller coverage. The complete seven-column CSVs preserve multiline continuations and duplicates, and the reader checks exact full/selected reconstruction. `assigns` success does not establish a dependency theorem; From totals are separate.

| Actual-body fixture | Selected statuses | From statuses |
|---|---|---|
| formal/proofAddressRejected | {"Dead": 244, "Valid": 21} | {} |
| formal/proofAddressValid | {"Dead": 215, "Unknown": 1, "Valid": 51} | {} |
| formal/proofCopyAddress | {"Dead": 246, "Valid": 17} | {} |
| formal/proofFormatterStatic | {"Dead": 227, "Unknown": 1, "Valid": 35} | {} |
| formal/proofListMalformed | {"Dead": 244, "Valid": 22} | {} |
| formal/proofListValid | {"Dead": 208, "Unknown": 1, "Valid": 59} | {} |
| formal/proofListZero | {"Dead": 239, "Valid": 27} | {} |
| formal/proofMessageAddresses | {"Dead": 41, "Unknown": 7, "Valid": 267} | {"Valid": 2} |
| formal/proofReadonlyRejected | {"Dead": 240, "Valid": 40} | {} |
| formal/proofTypeRejected | {"Dead": 244, "Valid": 21} | {} |
| formal/proofTypeValid | {"Dead": 236, "Valid": 29} | {} |

Full command warning matrix retains all merged declarations, skipped checks and model errors.

- formal/address-helper: {"incompatible_pointer_casts": 1}
- formal/array-logger: {"incompatible_pointer_casts": 1}
- formal/mac-helper: {"union_unsoundness": 7}
- formal/missing-Ipv4Addr: {"incompatible_pointer_casts": 1, "unsized_array_validity_warning": true}
- formal/missing-Ipv4AddrList: {"incompatible_pointer_casts": 1, "unsized_array_validity_warning": true}
- formal/missing-MessageType: {"incompatible_pointer_casts": 1, "unsized_array_validity_warning": true}
- formal/proofAddressRejected: {"unsized_array_validity_warning": true}
- formal/proofAddressValid: {"incompatible_pointer_casts": 1}
- formal/proofCopyAddress: {"incompatible_pointer_casts": 6}
- formal/proofListMalformed: {"unsized_array_validity_warning": true}
- formal/proofListValid: {"incompatible_pointer_casts": 1}
- formal/proofListZero: {"unsized_array_validity_warning": true}
- formal/proofMessageAddresses: {"incompatible_pointer_casts": 1}
- formal/proofReadonlyRejected: {"unsized_array_validity_warning": true}
- formal/proofTypeRejected: {"unsized_array_validity_warning": true}
- formal/proofTypeValid: {"incompatible_pointer_casts": 1}

The MessageType false post is 0/1; the IPv4 false-post controls have no usable export. Three missing-requirement batches retain the named NULL, uninitialized length, missing payload and uninitialized payload call requirements. Any unexpectedly Valid missing requirement is classified by the reader as an ineffective exclusion control. Unproved controls are weak diagnostics, not a consistency result. Every goal retains its two-field uniqueness and four-field identity; console termination categories are recorded separately from exported goals.

The ordinary actual `dhcpDumpMessage` header formatting precedes dispatch. The finite packet uses options 53, 50 and 3, with the original option-name logging and subsequent length rereads. Its modular return conjecture and the actual-body finite fixture do not close the general parser or the target contracts. The original C/H/static-buffer/byte/packed/type/alias boundaries remain explicit.

## Native observations and admitted-domain controls

- native: {"address_entries": 1284, "arrays": 1, "byte_position_cases": 2304, "callback_cases": 5, "checks": 97379, "formatters": 4080, "header_cases": 703, "length_cases": 768, "list_entries": 1287, "ordinary_calls": 2, "readonly_cases": 4, "real_stdio_errors": 3, "resumes": 4354, "suspends": 4354, "type_entries": 516}

Both original and annotation views execute the unchanged six actual production units with real libc, strict format diagnostics, ASan and UBSan. They each report 97,379 fixture checks. The fixed matrix covers all 256 entry lengths per target, 2,304 byte-position/value cases, four readonly cases and 703 header-only cases. Exact binary output is compared with decimal digits assembled via division rather than the target formatter or libc numeric formatting; the nine message labels are mechanically extracted from the source, so their semantics are not independently validated. Allocated and const object bytes are compared; const fixtures are not write-protected negative controls.

Five actual GNU fopencookie cases distinguish cached Type/Address data from live List length. Type's output retains the original byte/label after the callback changes payload/length. Single address retains the original copied address after mutation. List shrinking 8 to 0 logs one address; growing 4 to 8 logs two; changing 4 to 5 with eight allocated bytes also logs two because divisibility is not rechecked. These are exact finite cases, not an independent Cartesian matrix, general callback theorem or model support for arbitrary GNU hooks. Chunking is libc-specific; aggregate output and final input bytes are checked.

Six candidate-only NULL/missing-payload controls are outside the entry contract. Two separate candidate-only list-growth controls start with a valid initialized four-byte payload and mutate only length to 8 or 5 during the first actual logging callback. Both produce ASan heap-buffer-overflow in the later actual memcpy. These are admitted candidate-domain holes under a constructed real stream environment, not rejected-precondition successes and not claims of ordinary network/external reachability. Native success cannot repair the general domain or prove libc/model equivalence.

Three readonly FILE error fixtures observe an error flag while the target normally returns `NO_ERROR`; they do not capture each internal fprintf return. Two actual Message calls cover the three-option packet and NULL/zero short-message branch. The latter calls the real zero-length array logger once. Predicted counters match: Type 516, Address 1,284, List 1,287, array 1, IPv4 formatter 4,080, and 4,354 suspend/resume pairs. Fixture allocations and streams are real; failures are not replaced with successful providers.

## Provenance and replay

The diagnostic baseline is fresh and uses 15-second limits; MessageType timed out, and both IPv4 targets hit the by-value formatter model error. It freezes source/tools/all installed shares but has an empty SDK fingerprint. Every separate parse/formal/native phase starts with a full 751-file installed-share and 32,376-file native SDK/toolchain capture. The legacy wrapper flag `no_retroactive_primary_or_parse_capture` is retained literally; these separate phases do have start-to-finish SDK capture. This is not a whole-host, dynamic-library or Python-module freeze.

Preparation has two preserved failures. `prepare_plans.py` used nonexistent `out-baseline/run`, stopped before writing baseline bindings, and the surrounding shell produced premature map1. The script, partial outputs and map remain unchanged; `complete_preparation.py` supplies the correct bindings in map2. The producer's failed stderr/standalone argv were not separately captured; its actual tool output is in conversation history, and no retrospective execution record is manufactured. The first captured parse then rejected the nonexistent fixture identifier `DHCP_DISCOVER` in callers.c and native.c. `primary-fixed` changes only those two occurrences to the existing `DHCP_MSG_TYPE_DISCOVER=1`; all other 94 copied files are byte-identical. The failed parse stays separate from the corrected diagnostic phase. No production/source/helper-domain refinement or substantive retry followed.

Phase lineage is `rejected-parse=primary/parse-01`, `parse=primary-fixed/parse-fixed-01`, `formal=primary-fixed/formal-01`, `native=primary-fixed/native-01`. The read-only validator uses explicit phase/assets/output arguments and permits genuine solver-result variance. Historical guard/queue/current-source checks remain in the separate archive audit. All postprocessing readers are pinned before invocation and run through the recorded wrapper; no auxiliary invocation is retrospectively represented as captured. The raw execution map, parsed declarations/definitions, actual argv, all control sources, native symbols/libraries and literal-aware preprocessing identities are retained.

For replay, use a fresh copied project and baseline, with the same captured enabled profile. Run `capture_native_sdk.py --baseline BASELINE --assets ASSETS/primary-fixed --child-out OUTPUT --out SDK_OUTPUT -- python3 ASSETS/primary-fixed/run_addresses.py --assets ASSETS/primary-fixed --run BASELINE --out OUTPUT --phase all`, then the corresponding `run_native.py` under a distinct outer capture. Preserve fixed 120-second command wall limits, one-second prover limits, one Frama-C process and one prover. `intended-argv-v3.json` records exact worker commands; fresh paths replace them explicitly.

Validate without rerunning analysis using `validate_replay.py --assets ASSETS --baseline BASELINE --phase NAME=OUTPUT --phase-assets NAME=PHASE_ASSETS --outer NAME=SDK_OUTPUT --out FRESH_OUTSIDE_INPUTS`, repeated for each supplied phase and with `--rejected-phase rejected-parse` for the preserved failed diagnostic. Wrap any reader invocation with `run_reader.py --assets ASSETS --map REVIEWED_MAP --out FRESH_EXTERNAL_RECORD -- python3 READER [explicit args]`. A replay may omit historical phases it did not reproduce; the fresh validator does not infer them. The archive/seal writer additionally checks historical originals and the final handoff set.

The 28,649 prior sealed files remain immutable. Historical worker/main annotation differences in the four DHCP/DHCPv6 common C/H files are recorded with exact hashes/diffs; executable tokens agree, but caller evidence is source/header-bound. The final manifest records every local evidence file, and the result pins the manifest, handoff and replay tools.

The annotation patch passes dry-run against captured originals. The 31 policy and 15 feature tests pass with stable inputs. All targets remain unaccepted; these checks do not close the listed formal/model/caller/domain gaps.
