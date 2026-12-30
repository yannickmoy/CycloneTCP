# Repaired-snapshot DHCP timeout investigation

Self-reviewed local submission; reviewed, accepted and certified remain false. Broad target and finite caller contexts remain distinct.

## Exported schedules

| Selection | Valid / exported | Scope |
| --- | --- | --- |
| proof-01/independent | 44/59 | selected contracts/models/context only |
| proof-01/helpers | 14/14 | selected contracts/models/context only |
| proof-01/fixture-callback | 5/5 | selected contracts/models/context only |
| proof-01/actual-clock-body | 48/62 | actual inline volatile-clock body; callback gaps remain |
| proof-01/modular-callers | 86/122 | selected contracts/models/context only |
| proof-01/combined-proofTimeoutNullSparse | 26/26 | selected contracts/models/context only |
| proof-01/combined-proofTimeoutNullReadonly | 26/26 | selected contracts/models/context only |
| proof-01/combined-proofTimeoutFutureSparse | 31/33 | selected contracts/models/context only |
| proof-01/combined-proofTimeoutAlreadyDone | 27/27 | selected contracts/models/context only |
| proof-01/combined-proofTimeoutDue | 25/27 | selected contracts/models/context only |
| proof-01/ordinary-requesting | incomplete: exit -9, timeout True | actual StateRequesting caller obligations |
| proof-01/false-target | 3/4 | selected contracts/models/context only |
| proof-01/missing-requirements | 17/42 | selected contracts/models/context only |
| proof-01/false-exits | 3/4 | named false-exit negative control; inspect exact exported property, not aggregate |

## Native observations

- native-01/original: calls=2500 checks=13846 callbacks=768.
- native-01/view: calls=2500 checks=13846 callbacks=768.
- exit-native-01/original: exits=4 checks=46.
- exit-native-01/view: exits=4 checks=46.

## Scope and limitations

This is a fresh investigation of dhcpClientCheckTimeout in the repaired snapshot, under the measured IPv4/DHCP client and no-RTOS profile. All seven original/view source pairs retain executable token identity; native preprocessed bytes match. Exact target C/H contracts and private clock/lock boundaries were checked after parsing. Full-unit -Wall/-Wextra/-Werror retains original unused-parameter failures; stricter format/type unit checks and actual selected native builds are separate. No production executable, installed model or shared configuration changed.

The initial candidate was informed by the earlier IPv6 investigation, but every baseline/profile/body/helper/caller/native check here is fresh. No prior certificate or saved state was transferred. Its eight requirements demand readable initialized callback and initialized systemTicks always, plus readable initialized configStartTime/configTimeout when the callback is nonnull. It adds no global done-storage, writability, interface, netContext, valid-function or separation requirement. This preserves legitimate unused, sparse, read-only and wrapped-timer inputs while admitting unsafe due-storage/helper/lifetime cases. It is not a complete memory-safe API contract. NULL context has no real early return and is excluded.

Actual order is: volatile clock sample even with NULL callback; callback guard; wrapped start+delay comparison; reached done read; netUnlock; callback with reread designator/interface operands; netLock using reread netContext; final done=TRUE. C does not order callback-designator evaluation relative to argument evaluation. No callback preservation, ownership, reentrancy, lifetime or termination bridge is assumed. The real no-RTOS clock body and inline variant retain the volatile read and no residual statement contract. The private clock interface is an explicit existing model boundary; actual body/RTE obligations remain separately visible.

The guarded global exits clause uses the entry callback and entry readable/initialized/nonzero done predicate. A callback that clears itself and sets done7 before exit37 must remain permitted, so an exit-state guard would be wrong. No requirement or normal postcondition asserts a relationship between the sampled clock and a later volatile read. The wrapped unsigned sum and signed32 comparison are investigated under the measured x86_64 model/host conversion; the native oracle uses unsigned half-range distance. No timeout range assumption or unbounded chronological ordering theorem is invented.

All five Eva fixtures use program entry with real target/helper bodies. NULL sparse initializes only the reached callback field; NULL readonly and AlreadyDone keep unused lock/interface fields unconstrained or unwritten as scoped. AlreadyDone ranges start/delay/clock over full uint32 values in a fixed stack-object context. FutureSparse still includes a modeled due path that reaches uninitialized done; its surviving future successor is only partial coverage. Due assertions permit unchanged {0} or callback-updated done {1}/timeout {17} because the actual volatile sample remains arbitrary despite a preceding harness assignment. Finite combined success never repairs killed invalid paths or establishes a universal heap/callback theorem.

The actual ordinary dhcpClientStateRequesting body is independently selected with unchanged weak contracts, including its retry/send/state effects before CheckTimeout. Those transitive source/helper/backend and callback obligations remain independent of a small timeout fixture. RNG dependencies are considered only through existing functional wrappers; no primitive or security claim is made. No ordinary caller native execution or complete network scheduler proof is claimed. Timeout, missing, empty, malformed or nonzero exports remain diagnostics.

Native original and annotated builds use actual target, clock and no-RTOS lock bodies. The matrix covers wrapped start/delay boundaries, six half-range deltas, NULL callback, already-done, observing and mutating callbacks, pointer replacement, callback clearing and bounded cleared-callback reentry. Full context/canary and both NetContext byte frames are checked; the replacement interface object's bytes are not compared. Read-only NULL/future/already-done cases and sparse NULL are finite host observations. Expected counters become evidence only after exact build/output/symbol/link audit. The IPv4 context is freshly measured at 136 bytes; the IPv6 context's 464-byte geometry is not reused.

Six candidate-only controls are classified separately: NULL and short callback storage violate entry requirements; read-only due storage, callback-freed context, callback-null netContext and initial-null netContext are admitted candidate-domain holes. The actual first source/frame and read/write width are bound to source hashes and numerical allocation bounds. A partial read's start is distinct from its first invalid address; a read-only signal WRITE reports no width. Nonzero process exit alone is not an intended fault or a production-exploit result. Callback ownership and public API applicability remain design questions, with no external-reachability assertion.

The independent exit fixture uses real libc exit(37), fork/waitpid and mandatory shared-memory handshake. The callback clears its designator and sets done7/configTimeout17 before exiting; the target's final done=TRUE is unreached. Four start/delay cases include wrap, and full shared-frame plus parent-clock checks are distinct from normal-return matrix checks. _Exit(99) is only a failure sentinel for unexpected return. These observations establish finite abnormal-exit prefixes, not arbitrary callback or ordinary-caller correctness.

Typed hypotheses, skipped function-pointer validity/alignment guards, unknown-callee termination/effects, weak library/callback contracts and actual volatile initialization obligations remain in raw warning logs. Initial quiet false-post and separate named false-exit controls are bound by exact property/function/behavior identity; goal strings may shorten labels. Named false-exit counts are distinct from the merged positive public guard and aggregate @exits count. A Valid subset is not a false theorem. The readonly modular fixture is an admitted-domain diagnostic, not a successful writability-exclusion control. Finite From rows and computed dependencies come from complete seven-column literal CSVs with multiline continuations and duplicates; WP frame success is not a universal dependency proof.

Every separate setup/proof/native phase starts with a full task/source/config/tool/751-share and 32,376 SDK capture, with exact argv and equal before/after hashes. The 15-second automatic diagnostic baseline has no SDK fingerprint. The wrapper's legacy no_retroactive_primary_or_parse_capture field is retained, although all separate phases are wrapped from their start. Enumerated roots are not a whole-host/dynamic-library/Python-module freeze: libc is pinned, but libm/loader are not comprehensively captured. Historical results cannot certify later source versions.

Dedicated finding reconciliation links the existing dhcp-runtime-boundaries-20261228 record and the freshly attributed native observations. Candidate holes and ownership design questions remain separate from confirmed code repairs; no implementation fix is applied here. The package is self-reviewed only, with reviewed, accepted and certified false pending independent integration.

## Runtime controls

- native-01/negative-null-context: excluded callback-storage entry requirement; first intended memory site matched=True; reported width=None.
- native-01/negative-short-callback: excluded callback-storage entry requirement; first intended memory site matched=True; reported width=8.
- native-01/negative-readonly-due: admitted broad candidate due-storage/helper/lifetime hole; first intended memory site matched=True; reported width=None.
- native-01/negative-callback-free-context: admitted broad candidate due-storage/helper/lifetime hole; first intended memory site matched=True; reported width=8.
- native-01/negative-callback-null-net: admitted broad candidate due-storage/helper/lifetime hole; first intended memory site matched=True; reported width=None.
- native-01/negative-entry-null-net: admitted broad candidate due-storage/helper/lifetime hole; first intended memory site matched=True; reported width=None.

## Formal controls

- proof-01/false-target: named 3/4, aggregate 3/4; false property did not close; partial Valid split goals are not a false theorem.
- proof-01/false-exits: named 1/2, aggregate 3/4; false property did not close; partial Valid split goals are not a false theorem.

## Replay

From CycloneTCP generate a fresh matching diagnostic profile using run_baseline.py --assets --out. primary/run_timeout.py accepts --run --assets --out and --phase setup/proof/native. The same primary driver also provides the separate exit-native phase. Each phase runs under capture_native_sdk.py with fresh inner and outer outputs; all four use the full task as outer --assets; never reuse an old saved Eva state with changed sources. Limits are 120s wall/1s prover/par1. All finite Eva fixtures use program entry (-no-lib-entry). The ordinary-requesting schedule select actual StateRequesting under its unchanged weak contract. No ordinary caller native execution is claimed.

The read-only final-tools/validate_replay.py accepts explicit --baseline, repeated --phase, --assets and fresh --out. It checks captures, ordered argv, nonempty successful exports, bool verdicts, unique two-/four-field goal keys, all seven CSV fields and actual source-bound native first faults without rerunning analysis or tests; solver variance is allowed. Exact false-exit keys remain distinct from other exits properties. First31policy/15feature tests ran after substantive capture closure. All14 prior local seals and the separate initial evidence seal were rehashed.
