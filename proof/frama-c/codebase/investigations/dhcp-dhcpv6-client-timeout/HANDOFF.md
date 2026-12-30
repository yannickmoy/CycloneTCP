# Repaired-snapshot DHCPv6 timeout investigation

Self-reviewed local submission; reviewed, accepted and certified remain false. Broad target and finite caller contexts remain distinct.

## Exported schedules

| Selection | Valid / exported | Scope |
| --- | --- | --- |
| proof-01/independent | 44/59 | selected contracts/models/context only |
| proof-01/helpers | 14/14 | selected contracts/models/context only |
| proof-01/fixture-callback | 5/5 | selected contracts/models/context only |
| proof-01/actual-clock-body | 48/62 | actual inline volatile-clock body; callback gaps remain |
| proof-01/modular-callers | 84/122 | selected contracts/models/context only |
| proof-01/combined-proofTimeoutNullSparse | 26/26 | selected contracts/models/context only |
| proof-01/combined-proofTimeoutNullReadonly | 26/26 | selected contracts/models/context only |
| proof-01/combined-proofTimeoutFutureSparse | 31/33 | selected contracts/models/context only |
| proof-01/combined-proofTimeoutAlreadyDone | 26/27 | selected contracts/models/context only |
| proof-01/combined-proofTimeoutDue | 25/29 | selected contracts/models/context only |
| proof-01/ordinary-request | incomplete: exit -9, timeout True | actual StateRequest caller obligations |
| proof-01/false-target | 3/4 | selected contracts/models/context only |
| proof-01/missing-requirements | 17/42 | selected contracts/models/context only |
| guarded-proof-01/independent | 44/59 | selected contracts/models/context only |
| guarded-proof-01/actual-clock-body | 48/62 | actual inline volatile-clock body; callback gaps remain |
| guarded-proof-01/modular-callers | 86/122 | selected contracts/models/context only |
| guarded-proof-01/combined-proofTimeoutNullSparse | 26/26 | selected contracts/models/context only |
| guarded-proof-01/combined-proofTimeoutNullReadonly | 26/26 | selected contracts/models/context only |
| guarded-proof-01/combined-proofTimeoutFutureSparse | 31/33 | selected contracts/models/context only |
| guarded-proof-01/combined-proofTimeoutAlreadyDone | 27/27 | selected contracts/models/context only |
| guarded-proof-01/combined-proofTimeoutDue | 25/27 | selected contracts/models/context only |
| guarded-proof-01/ordinary-request | incomplete: exit -9, timeout True | actual StateRequest caller obligations |
| guarded-proof-01/false-target | 2/4 | selected contracts/models/context only |
| guarded-proof-01/missing-requirements | 17/42 | selected contracts/models/context only |
| guarded-proof-01/false-exits | 3/4 | named false-exit negative control; inspect exact exported property, not aggregate |

## Native observations

- native-01/original: calls=2500 checks=13846 callbacks=768.
- native-01/view: calls=2500 checks=13846 callbacks=768.
- exit-native-01/original: exits=4 checks=46.
- exit-native-01/view: exits=4 checks=46.

## Scope and limitations

The current repaired-snapshot target is dhcpv6ClientCheckTimeout, under measured IPv6/DHCPv6 client and no-RTOS configuration. All seven original/view source pairs retain executable token identity; native preprocessed bytes also match. Whole-unit -Wall/-Wextra/-Werror syntax retains existing unused-parameter failures; stricter format/type checks and actual selected native builds are separate. No production executable, installed model or shared configuration was changed.

The candidate preserves NULL timeout callbacks, sparse unused fields, read-only future/NULL/already-done contexts, and full unsigned start/delay values. It requires readable initialized callback and initialized systemTicks always, and readable initialized start/delay only when callback is nonnull. It deliberately adds no global done-storage, writability, interface, netContext or valid-function requirement. Consequently it admits unsafe due-storage/helper/lifetime paths and is NOT a complete memory-safe API contract. NULL context has no actual early return and is excluded. No timeout range or unbounded chronological ordering theorem is asserted: source timeCompare casts the wrapped unsigned difference to signed32; the finite native oracle compares unsigned half-range distance under the measured host conversion semantics.

Source order is actual volatile clock sample, callback check, wrapped start+delay comparison, reached done read, netUnlock using entry/current netContext, then callback/designator and interface operands, then netLock using reread netContext, and only then done=TRUE. C does not order evaluation of the callback designator relative to its argument expressions. No arbitrary callback frame, lifetime, nontermination, process-exit, alias or reentrancy guarantee is inferred. A callback can change the pointer before relock or free context; the actual source accesses remain in evidence. No mutable-global equality bridge, synthesized initialization or successful backend replacement is used.

The sole target refinement strengthens only global exits: entry callback must be nonnull AND entry done must not be readable, initialized and nonzero. All input requirements, behavior assumptions, normal postconditions and frames remain byte-equivalent. It references Pre so a callback that clears itself and sets done7 before exit37 remains legitimate. The independent obligation remains a model/contract-relative result with actual clock and no-RTOS helper dependencies. Initial and guarded schedules are separate; unchanged initial helper and fixture callback proofs are not certificates for arbitrary callbacks.

Initial Due assertions done==1 and configTimeout==17 are unjustified general conjectures under the actual volatile model. Eva retains systemTicks TOP even after assignment, and obtains done {0,1} / timeout {0,17}. The guarded caller changes only those two assertions to the alternatives; it changes no executable fixture body or requirement. FutureSparse still allows the modeled due branch and reaches an uninitialized done read; only its future successor returns. Dead or stopped invalid branches and partial combined goals are not coverage. AlreadyDone and NULL contexts have separate sparse/read-only semantics. Any modular unknown initialization/frame/termination or actual-clock obligation remains open as exported.

The actual ordinary dhcpv6ClientStateRequest body is selected independently with original weak contracts. Its retry/send/RNG/change-state/backend obligations are not discharged by a limited timeout fixture. RNG is used only through functional existing wrapper contracts; no cryptographic analysis or primitive claim is involved. No ordinary caller native execution or network closure is claimed. Missing or timeout exports are diagnostic even if a partial JSON exists.

The initial native matrix exercises wrapped boundary start/delay pairs, six signed-half-range deltas, NULL callback, already-done, observing callback, timer/done mutation, netContext/interface replacement with callback clearing, and reentrant cleared-callback calls. Original and annotated builds use actual source clock/lock bodies. Full context/canary and both NetContext byte frames are checked; the replacement interface object's bytes are not compared. Read-only NULL/future/already-done and sparse NULL cases are finite host observations, not proof over volatile inputs or all heaps. Native matrix uses 2,500 entries / 13,846 checks / 768 callbacks per view only if exact raw output and build/symbol/link audit pass.

Six candidate-only sanitizer controls have separate scope. NULL context and short callback storage violate entry storage requirements. Read-only due storage, callback-freed context, callback-null netContext and initial-null netContext on the due branch are admitted candidate-domain holes. The actual first source/frame, access width and allocation [base,end) are recorded; a partial access's load start is kept separate from first invalid address. Read-only signal WRITE has no reported width. Nonzero process exit alone is never a successful intended fault or proof of a production exploit.

The new exit fixture uses actual libc exit(37), fork/waitpid and required shared-memory handshake. It clears the callback and sets done7/configTimeout17 before exiting; target done=TRUE after the callback is unreached. Four start/delay combinations include wrapped addition; parent checks shared full frame and its own clock unchanged. These are abnormal-exit prefix observations, not normal-return or general callback correctness, and are separate from the initial matrix. Failure-only _Exit(99) diagnoses unexpected normal return.

Typed hypotheses, skipped function-pointer validity/alignment checks, unknown-callee termination/effects, weak library/callback contracts and actual volatile clock obligations remain explicit in raw warnings. Named false-post and false-exit exports are classified by exact named split goals; a Valid subset does not establish a false theorem. The readonly modular fixture is an admitted-domain diagnostic, not a successful writability-exclusion control. Finite From rows and computed dependencies are retained from full seven-column literal CSVs, including multiline continuations and duplicates; WP frame success is not a universal dependency proof.

Every separate setup/proof/native phase starts with a full task/source/config/tool/751-share and 32,376 SDK capture, with exact actual argv and equal before/after hashes. The automatic 15-second diagnostic baseline has no SDK fingerprint. The wrapper's legacy no_retroactive_primary_or_parse_capture field is retained, although all separate phases here are wrapped from their start. Enumerated roots are not a whole-host/dynamic-library/Python-module freeze: libc is pinned, but libm/loader are not comprehensively captured. Historical results remain bound to their exact inputs and cannot certify later source versions.

One metadata generation launcher was rejected before child execution because it used a relative wrapper path rather than the mapped exact absolute argv. Its log and qualification remain; the unchanged mapped absolute command subsequently produced fresh guarded assets. This was not a proof/native rerun. Original initial candidate, first formal/native evidence, rejected launcher and prior sealed tasks remain immutable.

Dedicated finding reconciliation links the existing dhcp-runtime-boundaries-20261228 record and retains these candidate-domain/callback-ownership questions separately from confirmed production repairs. No external reachability or blanket arbitrary-callback safety fix is asserted. The local package is self-reviewed only; reviewed, accepted and certified remain false pending independent integration.

The false-post control changed placement in the inherited guarded generator: initial deliberate_false belongs to quiet, while guarded deliberate_false belongs to already_done. These are distinct negative-property scopes, not a same-control improvement. Both original source hashes, generated diff and exact goal behaviors are retained. The named false-exit is a separate new C-only control beside the positive public declaration. No frozen control was corrected or rerun.

The guarded false-post goal identifiers shorten deliberate_false to deliberate, while the property field retains the exact named property. The final reader selects exact property plus behavior/function identity, not a goal-substring heuristic. It preserves all four-field keys and raw reports; this is a pre-invocation reader correction, not a proof retry.

## Runtime controls

- native-01/negative-null-context: excluded callback-storage entry requirement; first intended memory site matched=True; reported width=None.
- native-01/negative-short-callback: excluded callback-storage entry requirement; first intended memory site matched=True; reported width=8.
- native-01/negative-readonly-due: admitted broad candidate due-storage/helper/lifetime hole; first intended memory site matched=True; reported width=None.
- native-01/negative-callback-free-context: admitted broad candidate due-storage/helper/lifetime hole; first intended memory site matched=True; reported width=8.
- native-01/negative-callback-null-net: admitted broad candidate due-storage/helper/lifetime hole; first intended memory site matched=True; reported width=None.
- native-01/negative-entry-null-net: admitted broad candidate due-storage/helper/lifetime hole; first intended memory site matched=True; reported width=None.

## Formal controls

- proof-01/false-target: false property did not close; partial Valid split goals are not a false theorem.
- guarded-proof-01/false-target: false property did not close; partial Valid split goals are not a false theorem.
- guarded-proof-01/false-exits: false property did not close; partial Valid split goals are not a false theorem.

## Replay

From CycloneTCP generate a fresh matching diagnostic profile using run_baseline.py --assets --out. primary/run_timeout.py accepts --run --assets --out and --phase setup/proof/native. guarded/run_timeout.py uses setup/guarded-proof/exit-native. Each phase runs under capture_native_sdk.py with fresh inner and outer outputs; all six use the full task as outer --assets; never reuse an old saved Eva state with changed sources. Limits are 120s wall/1s prover/par1. All finite Eva fixtures use program entry (-no-lib-entry). Both ordinary-request schedules select actual StateRequest under its unchanged weak contract. No ordinary caller native execution is claimed.

The read-only final-tools/validate_replay.py accepts explicit --baseline, repeated --phase, --assets and fresh --out. It checks captures, ordered argv, nonempty successful exports, bool verdicts, unique two-/four-field goal keys, all seven CSV fields and actual source-bound native first faults without rerunning analysis or tests; solver variance is allowed. Exact false-exit keys remain distinct from other exits properties. First31policy/15feature tests ran after substantive capture closure. All13 prior local seals and the1012-file initial seal were rehashed.
