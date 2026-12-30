# Repaired-snapshot DHCPv6 relay initialization investigation

Self-reviewed local submission; reviewed, accepted and certified remain false. Guarded contracts and actual source are investigated afresh; independent target and helper/caller evidence remain distinct, and union-model warnings prevent general proof acceptance.

## Exported schedules

| Selection | Valid / exported | Scope |
| --- | --- | --- |
| proof-01/independent | incomplete: exit -9, timeout True | Typed target/caller/byte-clear diagnostic; union and helper cuts separate |
| proof-01/event-helpers | 6/6 | actual no-RTOS event bodies; skipped alignment/function-pointer RTE categories remain qualified |
| proof-01/deinit | 13/18 | Typed target/caller/byte-clear diagnostic; union and helper cuts separate |
| proof-01/modular-callers | incomplete: exit -9, timeout True | Typed target/caller/byte-clear diagnostic; union and helper cuts separate |
| proof-01/combined-proofInitNullContext | incomplete: exit -9, timeout True | Typed target/caller/byte-clear diagnostic; union and helper cuts separate |
| proof-01/combined-proofInitNullSettings | incomplete: exit -9, timeout True | Typed target/caller/byte-clear diagnostic; union and helper cuts separate |
| proof-01/combined-proofInitMissingServer | incomplete: exit -9, timeout True | Typed target/caller/byte-clear diagnostic; union and helper cuts separate |
| proof-01/combined-proofInitCountErrors | incomplete: exit -9, timeout True | Typed target/caller/byte-clear diagnostic; union and helper cuts separate |
| proof-01/combined-proofInitFirstNull | incomplete: exit -9, timeout True | Typed target/caller/byte-clear diagnostic; union and helper cuts separate |
| proof-01/combined-proofInitZeroAddress | incomplete: exit -9, timeout True | Typed target/caller/byte-clear diagnostic; union and helper cuts separate |
| proof-01/combined-proofInitSuccess | incomplete: exit -9, timeout True | Typed target/caller/byte-clear diagnostic; union and helper cuts separate |
| proof-01/false-target | 9/11 | negative control; inspect named clauses |
| proof-01/false-event | 0/1 | negative control; inspect named clauses |
| proof-01/missing-requirements | 74/94 | negative control; inspect named clauses |

## Native observations

- native-01/original: calls=888 successes=769 errors=119.
- native-01/view: calls=888 successes=769 errors=119.

## Scope and limitations

This is the repaired-snapshot `dhcpv6RelayInit` investigation in the measured IPv6/relay/no-RTOS profile. `DHCPV6_TRACE_LEVEL` is undefined and evaluates to zero at preprocessing; the actual parsed target contains no logging call. The source TRACE_INFO precedes NULL validation, so no enabled-logging theorem is claimed. Functional memory, return, frame and dependencies only; reviewed/accepted/certified remain false.

Seven candidate requirements follow reached reads: server pointer, count, first-NULL client prefix, sixteen address bytes, and then writable context/task scalar fields/server-interface netContext only after all guards. NULL parameters, server/count/client errors, zero address, readonly destinations on early returns and unused pointed-interface fields remain represented. No downstream socket, task, client-interface or NetContext pointee validity/initialization is required merely to store a pointer. Entry fields and arbitrary successfully aliased layouts are not certified by these candidate requirements.

Actual memset clears the context before settings/interface values are reread. No blanket separation requirement excludes those aliases. Conditional copied-value postconditions instead have an explicit sufficient separation guard; this does not prove memory safety for other layouts. The three-way separation guard also separates the two read-only source regions from each other; that is a conservative postcondition restriction, not an asserted necessary input condition. Two loop annotations, four invariant clauses and their frames/variants are independent obligations. In particular copied-prefix and count bounds cannot be treated as alias-preservation guarantees because they were written into annotations. The unconditional ready-result/event/clear guarantees remain conjectural wherever helper or alias obligations stay open. Aggregate task copying prevents a whole-context initialization claim across padding.

`osCreateEvent` and `osDeleteEvent` are actual no-RTOS bodies with newly matched C/H contracts. The former stores FALSE and returns TRUE; the latter does nothing and need not dereference its pointer. Their independent schedules and actual retained RelayDeinit schedule remain distinct from target call obligations. The real no-RTOS create success is not a fabricated resource provider, and native observations do not cover another backend's failure/cleanup behavior. Deinit's byte-clear and target memset/memcmp depend on the exact existing local string model. Actual IPV6_UNSPECIFIED_ADDR is supplied by the unchanged IPv6 source, with explicit WP init-const; no constant initialization bridge is added.

Typed union unsoundness warnings and byte/field initialization, array-copy, dependency and alias limitations remain model qualifications. Successful goals under those warnings do not yield an accepted API certificate. Complete exported goal identities are counted separately from console automatic categories. A timeout, nonzero exit, empty/missing or incomplete export is diagnostic only. False-target and false-event controls are assessed by their named properties; the latter deliberately merges an inconsistent postcondition with the preserved positive header and retains that merge warning. Missing-storage/initialization controls are classified clause by clause; a const-local control that happens to close is ineffective, not repaired by native evidence.

The seven callers are synthetic API fixtures; current source search finds only the production definition/declaration. No production call site was found. NULL, missing server, invalid counts, first NULL, zero address and ready initialization are separate finite contexts. Dead/pruned successors and an Eva exit0 do not establish all paths or all caller preconditions. Finite From clauses and full seven-column CSV continuations are retained, independently of WP frames.

Native original and annotated views use the exact unchanged target, no-RTOS helpers and IPv6 constant with real libc; no successful backend replacement. Predictions are 888 calls per view: 769 successful and119 errors. The matrix includes counts1..8, scalar extremes, NULL/live/one-past stored pointers, repeated resets, readonly-source success, readonly-context early errors and untouched neighboring objects. Task aggregate padding is excluded from the zero-byte oracle. Positive output is evidence only when the actual compiled run matches; finite observations are not proof of arbitrary aliasing or all inputs.

Four candidate-only sanitizer controls intentionally violate reached settings/interface/destination storage requirements. Each is bound to the actual first fault, access width and allocation geometry. For memset faults the actual helper frame and exact target callsite are separate: target presence somewhere in a stack is not a target fault-site match. Reported diagnostic region address and logical load/store start are retained separately; the diagnostic address may lie inside an allocation when the access straddles its end. No production defect or external reachability follows from these excluded controls.

Source and header snapshots, exact annotation-only patch, generated profile, commands, actual used files, installed751-file Frama-C/Why3 trees and32,376 SDK/toolchain files are frozen before and after each separate setup/proof/native phase. The automatic15s baseline lacks an SDK fingerprint. Declared captures are not whole-host/dynamic-library/Python-module freezes: libc is pinned, libm/loader are not comprehensively captured. Historical packages remain immutable and source-bound; no earlier proof is transferred.

The event-helper export is counted by its actual unique JSON obligations. Automatic termination/exit categories in the console are separate; skipped alignment and function-pointer RTE categories are retained in raw warnings. These empty/store-only helpers contain no function-pointer invocation, but no broader alignment-model soundness theorem is inferred.

The actual absent-behavior false post exports11 split obligations: nine Valid branches and two open branches. This is not a proved false postcondition; the full named property remains open. The event false post exports one open obligation. These controls are retained as failure-to-prove checks, not a proof of model soundness.

The fixed broad independent target, modular caller batch and all seven combined selections reached120-second wall limits without completed exports. They remain missing-schedule diagnostics, not partial certificates. The missing-requirement batch exported74/94: the intended server-field, reached-slot, task-field and writable-context obligations are open, alongside additional address/guard/model obligations. These are coupled negative checks, not isolated proofs that each requirement is necessary. No substantive refinement or retry was used.

Actual native controls distinguish reported and logical addresses: short settings READ8 starts at16 and reports invalid23 in a23-byte allocation; short interface READ8 starts0 and reports invalid1 in one byte. The short-context memset is a1592-byte operation whose destination is allocation base0, while ASan reports access/invalid offset1. Its logical destination is bound through the exact compiled fixture pointer and target memset expression, independently of the reported interceptor address. Readonly context faults in real libc memset with a WRITE signal and no reported width.

The first archive/test reader stopped before tests because it reconstructed annotation patches in sorted traversal order while the original generator used the recorded source-lineage order. audit-tests-01 exit1 and unchanged-input capture are retained. The corrected v2 reader changes only that iteration order; audit-tests-02 runs the first actual31policy and15feature tests. No proof, native or portable-validator run was repeated.

## Runtime controls

- native-01/negative-short-settings: excluded reached readable/settings/interface or writable destination storage requirement; first intended memory site matched=True; reported width=8.
- native-01/negative-short-context: excluded reached readable/settings/interface or writable destination storage requirement; first intended memory site matched=True; reported width=1592.
- native-01/negative-readonly-context: excluded reached readable/settings/interface or writable destination storage requirement; first intended memory site matched=True; reported width=None.
- native-01/negative-short-interface: excluded reached readable/settings/interface or writable destination storage requirement; first intended memory site matched=True; reported width=8.

## Formal controls

- proof-01/false-target: named 9/11, aggregate 9/11; false property did not close; partial Valid split goals are not a false theorem.
- proof-01/false-event: named 0/1, aggregate 0/1; false property did not close; partial Valid split goals are not a false theorem.

## Replay

From CycloneTCP use run_baseline.py --assets --out for a fresh15s diagnostic profile. primary/run_init.py --run --assets --out --phase setup/proof/native provides the fresh sequence. Each phase runs under capture_native_sdk.py with the full task as outer --assets and fresh outputs. Fixed120s wall/1s prover/par1; no old saved state transferred. All seven finite Eva fixtures use program entry; default loop merging is retained. WP init-const explicitly exposes the actual unspecified-address constant definition, differing from the historical automatic baseline no-init-const setting.

Read-only final-tools/validate_replay.py accepts explicit --baseline, repeated --phase and corresponding repeated --sdk, --assets and fresh --out. It checks ordered argv, unique nonempty goals/boolean verdicts, complete seven-column CSVs and native first-site/geometry, while permitting solver variance without analysis/test execution. First31policy/15feature tests ran after substantive closure. All16 prior local seals and the initial evidence seal were rehashed. No source or model patch was installed.
