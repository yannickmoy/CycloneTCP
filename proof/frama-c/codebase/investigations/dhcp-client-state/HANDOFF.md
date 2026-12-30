# Repaired-snapshot DHCP state-change investigation

Self-reviewed local submission; reviewed, accepted and certified remain false. Broad target and finite caller contexts remain distinct.

## Exported schedules

| Selection | Valid / exported | Scope |
| --- | --- | --- |
| proof-01/independent | 51/59 | selected contracts/models/context only |
| proof-01/helpers | 14/14 | selected contracts/models/context only |
| proof-01/fixture-callback | 4/4 | selected contracts/models/context only |
| proof-01/actual-clock-body | 54/61 | actual inline clock body; broad callback gaps remain |
| proof-01/modular-callers | 100/127 | selected contracts/models/context only |
| proof-01/combined-proofStateQuietRange | 24/25 | selected contracts/models/context only |
| proof-01/combined-proofStateSparse | 17/18 | selected contracts/models/context only |
| proof-01/combined-proofStateUnusedPointers | 48/49 | fixture pointer-value/alignment alarms before target; Dead successors and Unknown From, no target coverage |
| proof-01/combined-proofStateCallback | 24/26 | selected contracts/models/context only |
| proof-01/ordinary-send | 10/28 | noncaller Stop diagnostic; no ChangeState caller coverage |
| proof-01/false-target | 1/2 | selected contracts/models/context only |
| proof-01/missing-requirements | 24/60 | selected contracts/models/context only |
| quiet-proof-01/independent | 59/60 | selected contracts/models/context only |
| quiet-proof-01/actual-clock-body | 61/61 | actual inline clock body; restricted NULL-callback scope |
| quiet-proof-01/modular-callers | 97/106 | selected contracts/models/context only |
| quiet-proof-01/combined-proofStateQuietRange | 23/23 | selected contracts/models/context only |
| quiet-proof-01/combined-proofStateSparse | 17/17 | selected contracts/models/context only |
| quiet-proof-01/combined-proofStateUnusedPointers | 48/48 | fixture pointer-value/alignment alarms before target; Dead successors and Unknown From, no target coverage |
| quiet-proof-01/combined-proofStateCallback | 18/18 | excluded nonnull fixture: invalid NULL-callback precondition and pruned successors; no callback coverage |
| quiet-proof-01/ordinary-bound | 15/39 | actual Bound caller obligations |
| quiet-proof-01/false-target | 1/2 | selected contracts/models/context only |
| quiet-proof-01/missing-requirements | 24/43 | selected contracts/models/context only |

## Native observations

- native-01/original: calls=791556 checks=4780057 callbacks=4096.
- native-01/view: calls=791556 checks=4780057 callbacks=4096.
- quiet-native-01/original: calls=786436 checks=4718617 callbacks=0.
- quiet-native-01/view: calls=786436 checks=4718617 callbacks=0.

## Scope and limitations

The initial specification is a field-level candidate over actual trace-disabled, IPv4/DHCP-enabled, no-RTOS ChangeState. It requires the four written fields writable, initialized readable callback and initialized real volatile clock. When callback is nonnull, interface/netContext values, pointed lock context and function validity are additionally required. It does not initialize old state/timestamp/timeout/count, require a wholly writable context or constrain unused pointers on the NULL-callback branch. General callback lifetime, frames and return are not preserved by these entry facts.

The actual clock call precedes the four writes. The callback test follows those writes. Unlock reads context->netContext; callback designator and interface operands are reread before invocation (their relative C evaluation order is unspecified); netContext is reread again before relock. No equality to a later volatile sample is assumed. The newly appended private clock declaration is the unchanged project model; independent actual helper bodies and the separate inlined real clock replay remain distinct. NetLock/Unlock require valid readable NetContext conservatively even though actual no-RTOS mutex bodies are empty. No generated callee-contracts source is consumed.

One restricted candidate requires initialized NULL callback and gives global termination/no exit plus the former quiet frame/posts. It removes now-vacuous callback-guarded interface/netContext/function requirements and adds two assertion obligations: callback_preserved and excluded_callback_path. Both assertions are independently Valid in the quiet target schedule. They remain target obligations, not added helper guarantees. The modular-clock target is59/60 with clock-result initialization open; the actual inline clock body schedule is61/61 in the restricted domain. All legitimate observing, mutating, canceling or reentrant nonnull callbacks are excluded from this restricted theorem. The primary evidence and its admitted unsafe callback paths are not overwritten or repaired by this domain change.

Initial ordinary-send is a stale slot selecting dhcpClientStop. Stop writes state directly and is NOT a ChangeState caller; its count is unrelated diagnostic, not caller coverage. Fresh ordinary-bound selects actual dhcpClientStateBound, with no added caller contract. It samples clock, saturates T1 milliseconds, compares the wrapped lease deadline, writes configStartTime and calls ChangeState(RENEWING,0) on the due branch. Its required caller facts remain open where not established. The four finite fixtures are separate, including the nonnull fixture deliberately retained outside quiet scope. The quiet nonnull fixture produces an invalid NULL-callback call precondition, NON TERMINATING FUNCTION in Eva, and pruned successors. Its combined18/18 is diagnostic, not callback coverage or proof of the excluded call. Dead successors and exported helper assumptions do not establish coverage.

Actual no-RTOS native bodies ran in both original/annotation views. Primary finite observations include NULL callbacks, sparse fields, a mixed read-only-prefix/writable-tail layout, observing/mutating/pointer-replacing callbacks and nested quiet reentry with a changed real clock. Full context/canary and both NetContext frames are observed finitely. The formal proofStateEvent body is different from the native event and cannot certify arbitrary/native callback modes. Quiet native only selects NULL-callback observations. There is no ordinary Bound or Stop native execution claim.

Three candidate-only storage controls (NULL, short timestamp allocation, read-only mapping) are excluded entry domains. Broad candidate callback-free-context and callback-null-net are admitted lifetime/mutation holes: actual postcallback READ8 at netLock(context->netContext) accesses freed136-byte context, and actual netLock forms a mutex member address from NULL. They are not rejected initial preconditions or external-reachability claims. Read-only signal diagnostics have no reported access width; load/store start and reported invalid address are retained separately. The source-only Deinit interaction clears context after unlock; no runtime Deinit/reentrant-cancel safety theorem or production repair is asserted without callback ownership/lifetime design.

Typed reports retain unsupported unaligned-pointer and function-pointer checks and unknown-callee/nontermination warnings. Named false-post split results and each missing-requirement goal are retained; partial Valid false splits are not a false theorem. Const-local writability controls are classified by their actual call requirements, never repaired by native signals. Independent target, actual clock, fixture callback, modular callers, saved-Eva contexts and finite From rows are separate. General callbacks and unknown callees can cause overapproximation or undertermination-sensitive results.

Initial/quiet setup both retain existing full-Wall target unused-parameter failures; stricter format/type unit checks and fixture syntax are separate. The first quiet setup reader failed because it expected raw 0 rather than Frama-C's normalized (systime_t)0 in Bound; its exit1, stable capture and output are preserved. Reader-v2 changes only that expected parsed spelling. No analyzer, fixture or production retry followed that reader failure.

Automatic baseline has no SDK fingerprint. Every separate parse/proof/native phase captures all751 installed share files and32376 SDK files, actual generated config and selected command inputs with before/after hashes. Enumerated roots are not a whole-host, dynamic-library or Python-module freeze; libc is explicitly pinned but other loaded libraries are not comprehensively captured. Historical proofs and preceding seals remain source-bound. Reviewed, accepted and certified are false; local validation is self-review only.

In BOTH initial and quiet proofStateUnusedPointers Eva fixtures, pointer-value/alignment alarms at callers.c20 stop propagation before ChangeState (only2/9 fixture statements reached; target body not reached). Combined48/49 and48/48 are therefore diagnostics, not target coverage. The fixture From clause is Unknown and later target/call rows are Dead. Native finite unused-pointer observations and the independent quiet field-level contract are separate; neither retroactively repairs this Eva fixture. The original preview header incorrectly named DHCPv6; fresh preview02 corrects the title and these coverage labels only, preserving all raw validation/tests and preview01.

## Runtime controls

- native-01/negative-null-context: candidate-only excluded storage-domain control; first intended memory site matched=True; reported width=None.
- native-01/negative-short-timestamp: candidate-only excluded storage-domain control; first intended memory site matched=True; reported width=4.
- native-01/negative-readonly-context: candidate-only excluded storage-domain control; first intended memory site matched=True; reported width=None.
- native-01/negative-callback-free-context: admitted broad candidate callback lifetime/mutation hole; first intended memory site matched=True; reported width=8.
- native-01/negative-callback-null-net: admitted broad candidate callback lifetime/mutation hole; first intended memory site matched=True; reported width=None.
- quiet-native-01/negative-null-context: candidate-only excluded storage-domain control; first intended memory site matched=True; reported width=None.
- quiet-native-01/negative-short-timestamp: candidate-only excluded storage-domain control; first intended memory site matched=True; reported width=4.
- quiet-native-01/negative-readonly-context: candidate-only excluded storage-domain control; first intended memory site matched=True; reported width=None.

## Replay

Generate a fresh matching profile with run_baseline.py --assets --out from CycloneTCP. primary/run_state.py accepts --run --assets --out and --phase setup/proof/native under capture_native_sdk.py. quiet/run_state.py uses setup/quiet-proof/native-quiet; never reuse an old saved Eva state with new sources. Fixed120s wall/1s prover/par1. All finite Eva fixtures use program entry (-no-lib-entry). Initial Stop is not a ChangeState caller; quiet ordinary-bound selects actual Bound without adding a caller contract. There is no ordinary caller native execution.

The read-only final-tools/validate_replay.py accepts explicit --baseline, repeated --phase, --assets and fresh --out. It checks full declared captures, ordered argv, nonempty successful exports, bool verdicts, unique two-/four-field goal keys, all seven CSV fields and actual source-bound native first faults without rerunning analysis or tests; solver variance is allowed. The first31policy/15feature tests ran after substantive captures. All preceding local seals and the initial834-file seal were rehashed.
