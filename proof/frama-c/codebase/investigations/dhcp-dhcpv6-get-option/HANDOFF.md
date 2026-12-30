# Repaired DHCPv6 option getter

Self-reviewed local submission; reviewed, accepted and certified remain false. The full size_t API is unresolved. The original guarded relation is retained as primary; the pure-reach alternative failed to establish equivalence and remains diagnostic. No production executable change was made.

The candidate describes guarded first-match traversal, return/frame/termination behavior, and only the fields actually reached. Payload and post-match trailing bytes are not globally required readable or initialized. The memory/provenance and logical-relation requirements remain explicit, with no transfer of the earlier UINT_MAX-bounded theorem.

## Exact exports

| Phase / selection | Valid / exported |
| --- | --- |
| proof-01/helper | 2/2 |
| proof-01/independent | 55/69 |
| proof-01/modular-callers | incomplete; exit 1, timeout=False |
| proof-01/combined-proofShort | 18/20 |
| proof-01/combined-proofMalformed | incomplete; exit 1, timeout=False |
| proof-01/combined-proofFirst | 19/26 |
| proof-01/combined-proofSecond | 22/30 |
| proof-01/combined-proofNoMatch | 18/28 |
| proof-01/combined-proofStatus | 16/27 |
| proof-01/ordinary-status | 7/19 |
| proof-01/ordinary-client | incomplete; exit -9, timeout=True |
| proof-01/false-target | 0/4 |
| proof-01/missing-requirements | incomplete; exit 1, timeout=False |
| pure-proof-01/domain-equivalence | 1/2 |
| pure-proof-01/helper | 2/2 |
| pure-proof-01/independent | 52/69 |
| pure-proof-01/modular-callers | incomplete; exit 1, timeout=False |
| pure-proof-01/combined-proofShort | 17/20 |
| pure-proof-01/combined-proofMalformed | incomplete; exit 1, timeout=False |
| pure-proof-01/combined-proofFirst | 18/26 |
| pure-proof-01/combined-proofSecond | 21/30 |
| pure-proof-01/combined-proofNoMatch | 17/28 |
| pure-proof-01/combined-proofStatus | 15/27 |
| pure-proof-01/ordinary-status | 7/19 |
| pure-proof-01/ordinary-client | incomplete; exit -9, timeout=True |
| pure-proof-01/false-target | 0/4 |
| pure-proof-01/missing-requirements | incomplete; exit 1, timeout=False |

## Native observations

- native-01/original: PASS ordinary calls=987728 checks=3028722 readonly_short=3 unread_code=1 unread_payload=2 status=1 endian=65536; PASS large calls=1 checks=3 offset=4294967296.
- native-01/view: PASS ordinary calls=987728 checks=3028722 readonly_short=3 unread_code=1 unread_payload=2 status=1 endian=65536; PASS large calls=1 checks=3 offset=4294967296.
- pure-native-01/original: PASS ordinary calls=987728 checks=3028722 readonly_short=3 unread_code=1 unread_payload=2 status=1 endian=65536; PASS large calls=1 checks=3 offset=4294967296.
- pure-native-01/view: PASS ordinary calls=987728 checks=3028722 readonly_short=3 unread_code=1 unread_payload=2 status=1 endian=65536; PASS large calls=1 checks=3 offset=4294967296.

## Qualifications

- The original guarded traversal representation is retained as the primary candidate. The pure-reach alternative did not establish its domain-equivalence conjecture and remains diagnostic; both annotation patches are supplied.
- The full API remains unaccepted. Successful nonempty exported obligations, failed external translations, timeouts, missing reports and per-function RTE counts stay distinct. No Considered valid/Dead row or empty export is treated as independent proof.
- No UINT_MAX theorem bound is introduced. Actual size_t cursor and subtraction-based bounds checks remain unchanged. The candidate admits NULL/arbitrary unused pointers at length zero, and requires only legal reached pointer formation for short tails. Header length is required readable/initialized only at reached full headers; code only after the length fits. Payload and storage after the first match remain unconstrained.
- Initial traversal definition includes validity/initialization premises; several initial goals hit Why3 Invalid_argument("unbound variable in of_term") in all requested external provers. The refinement removes four such premises from the inductive step while retaining all target requirements and adds an independent domain-equivalence conjecture. Equivalence is never assumed; open relation/caller/model obligations prevent claiming the representations have proved identical domains.
- The candidate specifies first validated match, found code/position, NULL when no reachable valid match, no writes and termination. These remain conjectural wherever exported goals are open. Returned pointers are not promised writable and payload bytes are not promised initialized/readable.
- Packed flexible-array objects, byte/struct pointer casts, returned scalar initialization, recursive logical-memory representation and Typed warnings remain explicit. Actual endian helper body and exact existing C/H/private macro contract are rerun independently; no arithmetic or initialization bridge is added.
- Native byte-backed packed casts exercise the measured project GCC profile. No portable effective-type or general Typed separation theorem is inferred from these observations.
- All source helper bodies and production statements remain unchanged. The new proof-only include changes raw source tokens; exact removal of its ACSL-only include plus guard audit gives token identity, and strict native preprocessing gives independent byte identity. The patch is a private proof bundle, not an installed production contract.
- C/H/private target/helper texts match; original weak public target declarations coexist in Frama-C. Parsed normalized interfaces and merge/termination warnings are recorded. No assumption that the public original header already carries the candidate is made.
- Ordinary-caller attempts retain existing weak entry contracts, which do not impose all packet/context storage requirements. They are broad diagnostics, not valid-input memory theorems; open RTE/call conditions are not attributed solely to prover limitations. The finite valid native status case does not repair those missing entry conditions.
- Ordinary GetStatusCode and ClientParseAdvertise proof attempts retain actual bodies/helper/caller requirements. The single native status case is finite. Strict ordinary client syntax fails on existing unused-parameter warnings; no ordinary client runtime or successful network/backend provider is supplied.
- Native call counters count completed direct C call sites, not instrumented function entries. The separate status call invokes the actual getter internally. Ordinary matrices check whole small-buffer frames. Sparse four-GiB-plus-four runs check the returned offset, not every byte of the huge mapping or arbitrary size_t safety. This low-level large-buffer observation makes no network reachability claim.
- Native allocation/mmap calls are real and checked; a resource failure would stop the fixture. No allocator-success contract is inserted. Indeterminate/protected unread payload and malformed unread code observations remain finite, not proofs of every admissible storage layout.
- The NULL/positive-short native control can return without a sanitizer diagnosis despite exclusion by the legal-pointer requirement. It remains ineffective, not a successful rejected-input control. Other diagnostics bind the first actual source read and reported access start separately from the region diagnostic invalid address; absent width is not invented.
- Finite From results use actual bodies and -deps/-show-indirect-deps/-from-verify-assigns. No universal explicit target From clause is supplied. Exported helper From/assigns and caller requirements remain separate from full API closure.
- The automatic baseline has no SDK fingerprint. Every completed separate setup/proof/native phase is wrapped from start with 751 installed share files and 32,376 SDK/toolchain files. Capture is not a whole-host/Python-module freeze. The first attempted setup stopped before child launch on missing selection.json; its partial outer inventory is preserved and is not retroactively called a complete capture.
- Routine pre-proof corrections preserve earlier assets: add the existing selection file to a fresh candidate; replace an unexecuted embedded-flexible-array fixture with real malloc/failure/free; remove unsupported const qualifiers only from logic parameters; add discarded uses of fixture results for strict compilation. Original failed diagnostics remain nonpositive.
- False-post checks that merely time out or fail translation are nonpositive semantic negative validation. Missing-requirement batches that abort translation supply no clause-control result; neither is repaired by native observations.
- No production/model/config edit, timeout increase, successful provider substitution or new implementation-defect claim. The repaired getter cursor is reconciled with /home/moy/framac_by_llm_project/CycloneTCP/fixes/dhcp-runtime-boundaries-20261228. Earlier append proofs remain separate source-bound submissions.

## Controls

- proof-01/false-target: Named false-property goals only timed out; no semantic negative validation.
- proof-01/export: incomplete missing-requirement batch; no clause-control result.
- native-01/negative-null-short: ineffective exclusion control; no actual runtime rejection established.
- native-01/negative-length-pointer: excluded-domain runtime diagnostic with exact fault source/geometry.
- native-01/negative-length-short: excluded-domain runtime diagnostic with exact fault source/geometry.
- native-01/negative-later-header: excluded-domain runtime diagnostic with exact fault source/geometry.
- pure-proof-01/false-target: Named false-property goals failed in the prover/translation pipeline; no semantic negative validation.
- pure-proof-01/export: incomplete missing-requirement batch; no clause-control result.
- pure-native-01/negative-null-short: ineffective exclusion control; no actual runtime rejection established.
- pure-native-01/negative-length-pointer: excluded-domain runtime diagnostic with exact fault source/geometry.
- pure-native-01/negative-length-short: excluded-domain runtime diagnostic with exact fault source/geometry.
- pure-native-01/negative-later-header: excluded-domain runtime diagnostic with exact fault source/geometry.

## Finite From reports

No explicit target From clause is proposed. Literal helper From-clause rows and terminating-execution dependency blocks are recorded separately from target/caller WP.

- proof-01/proofFirst-eva: {"swapInt16": {"Valid": 1}}; dependency block present.
- proof-01/proofMalformed-eva: {"swapInt16": {"Valid": 1}}; dependency block present.
- proof-01/proofNoMatch-eva: {"swapInt16": {"Valid": 1}}; dependency block present.
- proof-01/proofSecond-eva: {"swapInt16": {"Valid": 1}}; dependency block present.
- proof-01/proofShort-eva: {}; dependency block present.
- proof-01/proofStatus-eva: {"swapInt16": {"Valid": 1}}; dependency block present.
- proof-01/proofSwap-eva: {"swapInt16": {"Valid": 1}}; dependency block present.
- proof-01/proofZero-eva: {}; dependency block present.
- pure-proof-01/proofFirst-eva: {"swapInt16": {"Valid": 1}}; dependency block present.
- pure-proof-01/proofMalformed-eva: {"swapInt16": {"Valid": 1}}; dependency block present.
- pure-proof-01/proofNoMatch-eva: {"swapInt16": {"Valid": 1}}; dependency block present.
- pure-proof-01/proofSecond-eva: {"swapInt16": {"Valid": 1}}; dependency block present.
- pure-proof-01/proofShort-eva: {}; dependency block present.
- pure-proof-01/proofStatus-eva: {"swapInt16": {"Valid": 1}}; dependency block present.
- pure-proof-01/proofSwap-eva: {"swapInt16": {"Valid": 1}}; dependency block present.
- pure-proof-01/proofZero-eva: {}; dependency block present.

## Replay

Use run_baseline.py --assets --out for a fresh diagnostic profile (15-second limits). The candidate run_getter.py accepts explicit --run, --assets, --out and --phase setup/proof/native/inventory; launch.py wraps the chosen phase in the full SDK capture. Substantive limits remain 120 seconds wall, one second per prover, one analyzer/prover job. Select the exact preserved candidate version and never reuse old saved Eva states. A Qed inventory is separately conditional on an incomplete independent export, not a longer SMT retry.

The read-only validator accepts explicit --baseline, repeated --phase, --assets, optional --failed-setup and a fresh --out. It checks ordered actual schedules, successful nonempty goal reports, boolean verdicts, unique two/four-field identities, literal seven-column CSV continuations, source/tool/header/model captures and native outputs/symbols/control attribution. Solver-result variance is allowed; failures remain diagnostics. It does not rerun proofs or tests.

The first 31 policy and 15 feature tests ran after all substantive freezes. Final source audit checks the repaired captured baseline and preserves both earlier append seals and the initial getter seal. Next reserved work is repaired dhcpv6DumpOroOption; it is not covered by this getter submission.
