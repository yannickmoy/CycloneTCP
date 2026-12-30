# UDP event updater handoff

Measured noRTOS C-only partial-field domain with guarded unbound notification storage and supported same-type event aliases; quiet/empty selected behavior scopes separate from independent full safety. Actual setter matched private C/H checked independently. Public UDP header unchanged. No general bound or public/caller closure.

Reviewed, accepted and certified are false. One From-only private refinement; no production executable/model changes.

Result `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/result-udp-update-events.json` SHA256 `7ae22161225974327866d9f1d8ed31941e3164bb55d085a08578870f6be794ab`.
Annotation patch `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/candidate-udp-update-events.patch` SHA256 `6a1a31929a0c21a53020ba3d801c8ecf9f87f44687ed53f7a60b2515ef13bc58`.

| Schedule | Completed | Valid / goals | RTE valid / goals |
|---|---:|---:|---:|
| pilot/wp-target-original | True | 24 / 37 | 22 / 35 |
| pilot/wp-target-scoped | True | 85 / 89 | 33 / 35 |
| pilot/wp-target-false | True | 85 / 90 | 33 / 35 |
| pilot/wp-target-missing_init | True | 84 / 89 | 32 / 35 |
| pilot/wp-target-missing_valid | True | 85 / 89 | 33 / 35 |
| pilot/wp-target-false_alias | True | 85 / 90 | 33 / 35 |
| pilot/wp-target-scoped-quiet | True | 16 / 16 | 0 / 0 |
| pilot/wp-target-scoped-empty | True | 15 / 15 | 0 / 0 |
| pilot/wp-target-scoped-unbound | True | 17 / 18 | 0 / 0 |
| pilot/wp-target-scoped-bound | False | 0 / 0 | 0 / 0 |
| pilot/wp-target-scoped-ensures | True | 6 / 7 | 0 / 0 |
| pilot/wp-target-scoped-assigns | True | 42 / 42 | 0 / 0 |
| pilot/wp-target-scoped-requires | True | 1 / 2 | 0 / 0 |
| pilot/wp-helper-original | True | 0 / 1 | 0 / 1 |
| pilot/wp-helper-scoped | True | 4 / 4 | 1 / 1 |
| pilot/wp-helper-helper_false | True | 4 / 5 | 1 / 1 |
| pilot/wp-caller-udpProcessDatagram | False | 0 / 0 | 0 / 0 |
| pilot/wp-caller-udpProcessDatagram-requirements | False | 0 / 0 | 0 / 0 |
| pilot/wp-caller-udpReceiveDatagram | False | 0 / 0 | 0 / 0 |
| pilot/wp-caller-udpReceiveDatagram-requirements | True | 0 / 17 | 0 / 0 |
| pilot/wp-quiet-fixtures | True | 64 / 78 | 0 / 0 |
| pilot/wp-signal-fixtures | True | 86 / 96 | 3 / 3 |
| pilot/wp-bound-fixtures | True | 46 / 56 | 1 / 1 |
| pilot/wp-setter-fixture | True | 4 / 4 | 0 / 0 |
| pilot/wp-caller-fixture | True | 0 / 2 | 0 / 0 |
| final/wp-target-scoped | True | 85 / 89 | 33 / 35 |
| final/wp-target-false | True | 85 / 90 | 33 / 35 |
| final/wp-target-missing_init | True | 84 / 89 | 32 / 35 |
| final/wp-target-missing_valid | True | 85 / 89 | 33 / 35 |
| final/wp-target-false_alias | True | 85 / 90 | 33 / 35 |
| final/wp-target-scoped-quiet | True | 16 / 16 | 0 / 0 |
| final/wp-target-scoped-empty | True | 15 / 15 | 0 / 0 |
| final/wp-target-scoped-unbound | True | 17 / 18 | 0 / 0 |
| final/wp-target-scoped-bound | False | 0 / 0 | 0 / 0 |
| final/wp-target-scoped-ensures | True | 6 / 7 | 0 / 0 |
| final/wp-target-scoped-assigns | True | 42 / 42 | 0 / 0 |
| final/wp-target-scoped-requires | True | 1 / 2 | 0 / 0 |
| final/wp-helper-scoped | True | 4 / 4 | 1 / 1 |
| final/wp-helper-helper_false | True | 4 / 5 | 1 / 1 |
| final/wp-caller-udpProcessDatagram | False | 0 / 0 | 0 / 0 |
| final/wp-caller-udpProcessDatagram-requirements | False | 0 / 0 | 0 / 0 |
| final/wp-caller-udpReceiveDatagram | False | 0 / 0 | 0 / 0 |
| final/wp-caller-udpReceiveDatagram-requirements | True | 0 / 17 | 0 / 0 |
| final/wp-quiet-fixtures | True | 64 / 78 | 0 / 0 |
| final/wp-signal-fixtures | True | 86 / 96 | 3 / 3 |
| final/wp-bound-fixtures | True | 46 / 56 | 1 / 1 |
| final/wp-setter-fixture | True | 4 / 4 | 0 / 0 |
| final/wp-caller-fixture | True | 0 / 2 | 0 / 0 |
| combined/quietUnbound-target | True | 3 / 3 | 0 / 0 |
| combined/quietUnbound-caller | True | 0 / 2 | 0 / 0 |
| combined/signalExternal-target | True | 31 / 31 | 0 / 0 |
| combined/signalExternal-caller | True | 0 / 2 | 0 / 0 |
| combined/signalFlags-target | True | 31 / 31 | 0 / 0 |
| combined/signalFlags-caller | True | 0 / 2 | 0 / 0 |
| combined/boundUp-target | True | 45 / 45 | 0 / 0 |
| combined/boundUp-caller | True | 0 / 2 | 0 / 0 |

Schedules overlap. Initial/refined/combined, helper/caller/control, finite From and native scopes cannot be summed into a certificate. Missing/failed/empty exports remain nonpositive.

Captured policy31/feature15 passed. Sealed 2373 assets / 1355 raw files / 26 input manifests / 51 reports; 25919 prior hashes verified.

Final replay/publication plan is in tmp/udp-update-events/PUBLICATION_PLAN.json; use explicit phase/setup/baseline paths for a fresh read-only validator, never historical solver substitution.

UDP event updater: source-bound private investigation, reviewed/accepted/certified=false.

The measured no-RTOS profile uses uint_t OsEvent, eventFlags, eventMask and options. C-only target clauses preserve legitimate field-partial, queue-pointee-unused and zero-mask cases; event/user storage requirements are guarded by the actual unbound notification condition. No whole-Socket initialization, queue-pointee validity or separation assumption is added. Bound nonzero-mask event-storage/frame/value scope intentionally remains incomplete. Public udp.h is byte-identical: this is not matched public API closure or a general RTOS theorem. Target terminates-false/exits-true clauses are vacuous, not termination/no-exit proofs.

Actual order is flags reset, queue test, optional interface linkState read, mask, own setter, userEvent reread and optional second setter. NULL interface supplies neither LINK bit. Zero eventMask still reaches queue/interface/link reads. Nonzero link values, including negative values, are true. Actual noRTOS osSetEvent body writes TRUE through its argument. Its exact matched private C/H domain is independently checked, including runtime safety; no provider substitution. Legitimate user destinations include external event, own event, flags, mask and options. Later flag/mask clobber is observed, not silently prohibited. Bound linkState-over-write and broader lifetime/type/provenance aliases remain unresolved; no preservation bridge.

One refinement changes exactly two From guarantees after the initial formal/native freezes closed: quiet now names extra indirect queue/interface/link dependencies, and setter writes depend indirectly on the event pointer. Requirements, behavior assumptions, posts, assigned locations, termination/exits, bodies and public header are unchanged. This is a changed/weakened dependency guarantee, not a stronger input domain. Initial native evidence belongs to candidate02; candidate03 is checked for executable-token and preprocessing identity but has no fresh native run. Original and initial failures/counts remain separate, never best-of aggregated.

Initial and final full scoped independent schedules each prove 85/89, RTE33/35. Four open goals concern initialization and pointer-value at the userEvent reread, the second setter validity cut, and alias-aware unbound_flags. The actual helper scoped schedule is4/4 including1/1RTE; original no-contract helper0/1 is not reused as closure. Quiet16/16 and empty15/15 selected behavior results have zero RTE. Unbound17/18 is incomplete. Bound selection exports zero goals and is nonpositive. Frame42/42, post6/7 and call-requirement1/2 selections overlap full schedules; no partition or aggregate certificate. Full runtime and caller gaps are not filled by selected-frame successes.

Each initial/final caller scope retains full udpProcessDatagram303 announced, its selected requirements74 announced, and full udpReceiveDatagram101 announced as90-second missing-JSON runs; selected Receive requirements0/17 remains open. Actual socketRegisterEvents is source-reviewed only, not included as a body in these proof or native units. callerEmptyReceive takes an early empty-queue branch and does not reach udpUpdateEvents. No ordinary caller or callback/lock/network closure is claimed. Exact actual omitted generated interface units and unchanged remaining helper declarations are recorded in each profile.json; omitted files are not successful replacements.

Finite source-based Eva results retain every seven-column row, duplicate and complete-behavior continuation. Active/inactive behavior expectations derive from frozen fixtures; inactive Valid, Dead, Invalid and Unknown remain separate. Initial quietBound/setter From were Unknown; corrected final contexts show Valid corresponding dependencies, separately from generic frames and full WP. Unknown dependency verification alone is not labeled execution pruning. Missing initialization and short-user controls retain pointer/alignment Unknown plus reached Invalid requirements/initialization and subsequent Dead paths. No surviving-path success is inferred from those pruned posts. Named false target, alias and helper observations require their own normal void exit, exact source/alarm, declared entry requirements and no earlier Invalid/Unknown call cut; raw nonpositive rows are retained when that condition fails.

Eight additional fresh-source Eva→WP invocations are combined context evidence, never independent whole-function certificates or a disjoint goal partition. No -load/-save invocation is used by substantive drivers. Eva-filtered runtime or inactive-behavior goals do not replace independent RTE or general caller obligations. Diagnostic baseline fresh saved-state outputs are not loaded by substantive runs. Missing, partial, interrupted, model-error and empty exports remain diagnostic; only rc0/no-timeout exact nonempty schedules count as completed. Fresh replay may differ in solver verdicts/export presence, but must preserve source/profile/argv and completed goal identities.

Native initial run:90 commands,12 actual-M sets before/after,4 successful processes each MATRIX1440/SPARSE5/READONLY1,18 controls. Matrix derives from2 queue values ×4 interface/link cases ×10 masks ×6 user destinations ×3 initial event values. Actual target and setter bodies; no wrappers, successful providers or excluded backends. All strict/build logs empty. Ordinary Process/Receive symbols absent after linker GC. Native poison is not an uninitialized-value proof; full-object byte comparisons are finite captured compiler/ABI observations, not portable padding/effective-type theorems. Readonly interface mapping rounds sizeof(NetInterface),7720 bytes in this build, to whole pages.

Native first faults: NULL Socket and direct NULL setter are UBSan diagnostics without reported access width; undersized Socket WRITE4 starts offset248 in a1-byte allocation; undersized interface READ4 starts124 in1byte; readonly user setter WRITE-SEGV has no reported width; undersized user setter WRITE4 starts0 and straddles1byte (ASan region-description address is1, distinct from access start); freed event setter WRITE4 offset0 in4-byte freed allocation. False flags/mask preservation assertions are intentional controls on supported unbound aliases. Invalid memory observations do not constitute an enforced universal candidate exclusion, especially in the incomplete bound behavior. No new necessary production repair follows from these controls.

Preparation history remains immutable: unexecuted emit-plan lookup failure, conditional NULL pointer typing parse failures, native raw allocation strict diagnostics, and pre-execution one-page readonly extent discovery. Corrected candidate02 uses explicit OsEvent* NULL arms only; native02 uses raw small allocations and rounded mapping, no warning allowance. Setup03/04 have exact current actual-M inputs, strict preprocessing/token checks and parsed declaration/definition boundaries. No installed model, production executable, provider or config change; no substantive retry or limit increase.

All project/sibling source and captured task/profile/config inputs, all751 installed share files and eight resolved executable providers are hashed before/after. Actual GCC-M header discovery is explicitly distinguished from repeated captured checks; this is actual consumed-header coverage, not exhaustive SDK/runtime coverage. Why3 provider-path normalization is paired with actual executable hashes. Prior sealed tasks and historical exceptions are verified separately and not rewritten. Policy31 and feature15 tests run once after substantive closure with contemporaneous per-test captures. Public integration remains a coordinator decision.

Portable replay: pass explicit fresh --baseline/--assets/--views/--headers/--preflight/--out/--schedule to formal01/02 replay.py. tools02/prepare.py emits/replays views, headers and preflight; --known-headers is optional, with first discovery explicitly qualified and all discovered files captured before repeated checks. Worker convenience prepare_plan scripts use historical header hints and are not the portable entrypoint. Native driver has explicit baseline/views/assets/header paths and original candidate02 bindings. Combined driver accepts final formal/native/baseline/source-plan/out. Final validate.py takes explicit phase, plan, setup, capture and path-map arguments; it writes only a new audit output and never changes historical phases, queue or reports. Source/path normalization is explicit, never a body/model substitution.

Observed combined exports: quietUnbound target3/3 consists only of behavior completeness plus the two vacuous global clauses. signalExternal and signalFlags each31/31 add28 inactive empty/quiet frame goals. boundUp45/45 adds42 inactive empty/quiet/unbound frame goals. All have zero RTE; all four fixture selections are0/2 on termination/exits. These exported counts do not prove active signaling/alias safety or the general bound path. Exact goal behavior activity is retained in the audit.
