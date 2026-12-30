# Repaired DHCPv6 Status Code investigation

Self-reviewed local submission; reviewed, accepted and certified remain false. Full Status Code safety/functional closure is unresolved. Actual repaired getter and endian helper bodies are independently rerun; no earlier helper certificate is assumed.

## Exported schedules

| Selection | Valid / exported |
| --- | --- |
| proof-01/endian-helper | 2/2 |
| proof-01/getter-helper | 55/69 |
| proof-01/independent | 28/45 |
| proof-01/enum-cast | 2/2 |
| proof-01/modular-callers | incomplete: exit 1, timeout False |
| proof-01/combined-proofZero | 23/23 |
| proof-01/combined-proofShort | 23/25 |
| proof-01/combined-proofMalformed | incomplete: exit 1, timeout False |
| proof-01/combined-proofFirst | 26/43 |
| proof-01/combined-proofSecond | 29/47 |
| proof-01/combined-proofShortFirst | 24/40 |
| proof-01/combined-proofReadonly | 26/43 |
| proof-01/ordinary-client | incomplete: exit -9, timeout True |
| proof-01/false-target | 0/3 |
| proof-01/missing-requirements | incomplete: exit 1, timeout False |

## Native observations

- native-01/original: PASS ordinary calls=197816 checks=395639 enum_values=65536 duplicate_values=65536 option_codes=65536 readonly=1 unread_message=2 short_tail=1 malformed_unread_code=1; PASS large calls=1 checks=4 status=65535 offset=4294967296.
- native-01/view: PASS ordinary calls=197816 checks=395639 enum_values=65536 duplicate_values=65536 option_codes=65536 readonly=1 unread_message=2 short_tail=1 malformed_unread_code=1; PASS large calls=1 checks=4 status=65535 offset=4294967296.

## Scope and limitations

- Full API is unresolved. Every goal count is conditional on the explicit candidate, installed Typed/string/Why3 models and callee specifications; missing/empty/error/timeout exports never count as completed proofs.
- Guarded domain: only reached full-header length fields must be readable/initialized; code fields only after declared length fits. Only the first fitting option code13 with length>=2 requires its status word readable/initialized. No status-message bytes or post-match options are required readable/initialized. Readonly input and NULL/arbitrary unused pointers at length0 remain admitted. Positive short tails still require legal reached pointer formation.
- The contract describes first-match precedence, default Success when no full status exists, any uint16 status value0..65535 (including unnamed enum values), no writes and termination. These remain conjectures wherever body/helper obligations are open. First matching status length0/1 yields Success even if a later duplicate is long enough.
- The reused getReached relation, getter contract/loop and endian clauses were source/profile-audited and independently rerun. The earlier getter had unresolved obligations; no historical provider certificate is transferred. The alternative pure-reach relation whose equivalence failed in that earlier package is not used.
- Packed/flexible-array and byte-to-struct/word casts, logical memory reachability, initialization and returned-scalar facts remain model obligations. Native GCC observations are not portable effective-type or general memory-model proofs. No initialization assertion, callback assumption or successful provider bridge was inserted.
- Exact candidate C/H/private source texts match for Status/getter/swap. Original weak public declarations coexist in preprocessing. Direct parsed definitions retain terminates true; the ordinary-client parsed declarations retain public terminates false. Merged exits/termination clauses and all warnings are archived; matching private source is not proof of public-header adoption.
- Actual public dhcpv6ClientParseAdvertise source is included as a broad diagnostic with its original weak entry contract and all actual calls; open packet/context requirements can be real domain holes, not merely prover limitations. Existing strict unused-parameter errors prevent a native public-caller claim. Finite fixtures do not repair that boundary.
- Native original and candidate execute actual Status/getter/endian bodies. Direct call-site counts are finite observations, not instrumentation of every internal helper entry. Matrices test all65536 status values and option codes, duplicates, malformed/truncated headers, readonly inputs and unread indeterminate/protected status-message bytes. Real malloc/mmap failures stop the fixture; no resource-success provider is supplied.
- The sparse4GiB+6 experiment reaches a status at offset4294967296 using actual size_t traversal. It checks status and the final6byte frame, not every byte of the huge mapping or arbitrary size_t safety. It is not a network reachability claim. Measured ABI is little-endian x86_64 with4byte enum; no cross-ABI theorem is claimed.
- Runtime negative controls are candidate-only. NULL/positive-short can evade sanitizers and is ineffective. Diagnosed cases must match actual first fault statement, width and region; reported invalid address and load start remain separate. Indeterminate-read obligations are formal controls, not falsely attributed to ASan.
- False-post timeout/translation failure is nonpositive semantic negative validation. Missing-requirement nonclosure is not proof of a counterexample; any discharged intended violation is an ineffective control. Partial Valid split goals do not establish the deliberately false theorem.
- Finite From/CSV entries preserve all seven fields and multiline continuations. Target frames and helper From rows do not imply a universal target dependency theorem. Dead/Considered-valid rows are not independent safety evidence; combined saved-Eva results remain tied to their exact finite contexts and retained helper checks.
- Routine preparation histories are retained: explicit flexible-array address spelling before diagnostics, then explicit uint16 cast of enum13 after the original ACSL conversion failure. No executable C change or input-domain narrowing. The first setup reader launch failed before child/output creation because the readers parent was absent; the fresh unchanged-reader invocation is separately captured.
- Baseline has no native SDK fingerprint. Every separate setup/proof/native phase is captured from start with751 installed share files and32376 SDK/toolchain files. Capture is not a whole-host/Python-module freeze. All actual argv, before/after hashes and resolved tools remain available.
- No production/model/config edit, timeout increase or new implementation-defect claim. The applied getter cursor repair is reconciled with fixes/dhcp-runtime-boundaries-20261228. Prior source-bound packages remain separate and immutable.

## Runtime controls

- native-01/negative-null-short: ineffective exclusion control; no actual runtime rejection established.
- native-01/negative-length-pointer: excluded-domain runtime diagnostic with exact fault source/geometry.
- native-01/negative-length-short: excluded-domain runtime diagnostic with exact fault source/geometry.
- native-01/negative-status-short: excluded-domain runtime diagnostic with exact fault source/geometry.
- native-01/negative-later-header: excluded-domain runtime diagnostic with exact fault source/geometry.

## Replay

From a matching CycloneTCP/sibling source root, generate a fresh profile with run_baseline.py --assets --out. Run primary-parsed/run_status.py with explicit --run, --assets, --out and --phase setup/proof/native; launch.py adds the full native SDK wrapper. Use fresh output directories and never reuse a historical saved state. Fixed limits are120s wall/1s prover/par1. The source-relative setup/proof/native schedule and actual argv are archived.

The read-only final-tools/validate_replay.py takes --baseline, repeated --phase, --assets and a fresh --out. It checks captures, ordered actual commands, successful nonempty schedules, bool verdicts, unique two/four-field goal keys, full CSVs and native controls; genuine solver variance is allowed. It runs no analysis/tests.

The first31 policy and15 feature tests ran after substantive freezes; all prior seals were rehashed. Next reserved work is repaired dhcpClientParseAck; this package makes no ACK or whole-client proof claim.
