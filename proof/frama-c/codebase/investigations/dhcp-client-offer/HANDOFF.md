# Repaired-snapshot DHCP Offer investigation

Self-reviewed local submission; reviewed, accepted and certified remain false. Broad target and finite caller contexts remain distinct.

## Exported schedules

| Selection | Valid / exported |
| --- | --- |
| proof-01/independent | incomplete: exit -9, timeout True |
| proof-01/logical-helper | 38/48 |
| proof-01/getter-helper | 149/151 |
| proof-01/endian-helpers | 4/4 |
| proof-01/state-helper | 41/53 |
| proof-01/clock-helper | 2/2 |
| proof-01/lock-helpers | 12/12 |
| proof-01/length-helper | 24/24 |
| proof-01/at-helper | 43/59 |
| proof-01/fixture-error-callback | 2/2 |
| proof-01/modular-callers | incomplete: exit 1, timeout False |
| proof-01/combined-proofOfferMismatch | incomplete: exit 1, timeout False |
| proof-01/combined-proofOfferZero | incomplete: exit 1, timeout False |
| proof-01/combined-proofOfferReadonly | 233/240 |
| proof-01/combined-proofOfferParent | incomplete: exit 1, timeout False |
| proof-01/combined-proofOfferMacMismatch | incomplete: exit 1, timeout False |
| proof-01/combined-proofOfferWrongState | incomplete: exit 1, timeout False |
| proof-01/combined-proofOfferMissing | incomplete: exit 1, timeout False |
| proof-01/combined-proofOfferDispatch | 148/156 |
| proof-01/combined-proofOfferSuccess | incomplete: exit -9, timeout True |
| proof-01/combined-proofOfferCallbackError | incomplete: exit -9, timeout True |
| proof-01/ordinary-dispatcher | 25/60 |
| proof-01/false-target | 0/9 |
| proof-01/missing-requirements | incomplete: exit 1, timeout False |

## Native observations

- native-01/original: checks=7580 direct_calls=873 dispatch_calls=336 parse_callbacks=64 state_callbacks=32 registry_calls=1 packet_frees=1.
- native-01/view: checks=7580 direct_calls=873 dispatch_calls=336 parse_callbacks=64 state_callbacks=32 registry_calls=1 packet_frees=1.

## Scope and limitations

The current repaired snapshot is the source baseline. Independent Offer, actual helper bodies, modular fixture assertions, combined saved-Eva contexts, and ordinary ProcessMessage are separate selections. Every successful export remains contract/model relative; no previous ACK, NAK, getter, NIC, State or buffer result is transferred as a provider certificate. Missing, timed-out, translated-error or empty exports are nonpositive. The broad forwarding candidate is deliberately unfinished and admits unsafe storage/callback inputs; it is not an API safety contract.

The guarded candidate requires the context interface value, actual VLAN logical-interface traversal fields, transaction ID and packet xid. Offer invokes nicGetLogicalInterface before transaction rejection. The yiaddr read requirement is guarded by matching xid. Transaction mismatch and zero offered-address behaviors propose no writes and conditional termination; no MAC/state/index/options/callback/context->netContext/output-storage condition is added for their unused fields. Forward behavior retains open requirements. Candidate no-write/termination clauses are obligations, not established guarantees. The current public NIC declaration is still thinner than the definition/private prototype; parsed merged boundaries are archived and no initialization bridge is inferred.

Actual order is cached interface, logical NIC traversal, xid, zero yiaddr, MAC, SELECTING state, server-ID option lookup and length four, parse callback, error return, copies from cached server-ID payload and live yiaddr, then ChangeState(REQUESTING). A parse callback can change option code/length/payload, yiaddr, state, interface, netContext and index. The earlier packet/state/option guards are not repeated. The finite mutation fixture observes this order; it does not supply an arbitrary-callback preservation contract. The actual State callback unlock/callback/relock path rereads context->netContext and requires its lifetime. Actual volatile time samples are retained without equality to an exit-time or second sample.

The initial finite contexts use -no-lib-entry, actual static initializers and actual helper bodies. Valid, Unknown, Invalid and Dead statuses are retained by property kind; dead successors and helpers hidden by an earlier invalid entry are not caller coverage. Finite parent-chain contexts are not general recursive reachability proofs. Concrete proofOfferReject is independently selected and returns ERROR_FAILURE with no writes; it models that fixture callback only, never a successful backend or arbitrary user callback. Ordinary dispatcher selection retains the other client handlers and their unresolved call requirements. Getter, memcmp/copy, byte initialization, packed fields, Typed union warnings, implicit memory hypotheses, skipped function-pointer checks and Why3 translation failures remain explicit where present.

Native original and annotated views use the same actual target/helpers, real libc copies, actual no-RTOS locks, UDP registry and complete finite context/interface/network/packet/buffer frames. Counts are verified against actual logs, not inferred from a fixture plan. The seven-state/six-mode matrix covers concrete callback mutations and errors; only SELECTING reaches Offer parsing. Index is actually unused by Offer: initial UINT_MAX and callback-written 42 discriminate that fact in the finite tests. A readonly interface with mutable context is a separate positive observation. These finite observations are not universal native correctness or ordinary network reachability.

The direct packet-free callback returning ERROR_FAILURE is distinct from a callback that frees the packet and returns success: the error path returns before the cached payload copy and yiaddr reread, while the success path still reaches those accesses. The ten native controls execute on the annotated view only; positive matrices run on both views. Five native controls violate the guarded entry domain; four forwarding controls are admitted candidate-domain holes; the final callback abort is an explicit excluded behavior with no normal-return claim. Actual sanitizer first diagnostic/frame, source availability/hash and load geometry are retained separately from the first source-bound project callsite. A libc interceptor first fault is not relabeled as the first C source fault; unavailable library source and unreported widths/regions remain unknown. Stack-symbol presence alone does not establish source attribution.

Original setup preserved two pre-existing full-Wall target unused-parameter failures plus two unexpected native-fixture alloc-size errors. The fresh native-fixed view changes only the negative fixture's 16-byte allocation variable to a byte pointer with an explicit call cast, and adds a four-command setup phase; allocation length, intended invalid read, production source tokens, contracts and positive oracles are unchanged. Those four corrected setup commands passed. The first setup reader launch failed before its child/capture because its parent output directory was missing; its argv/log are preserved, and the unchanged reader ran once in fresh output after directory creation. Neither history is proof evidence or a production repair.

All separate setup, corrected native setup, formal and native phases have full before/after source/config/tool/input and 751 installed-share plus 32,376 SDK-file captures. The automatic diagnostic baseline has no native SDK fingerprint and is not retrospectively upgraded. Source tokens, native preprocessing, header/profile selection, parsed C/H/private adjacency, exact ordered argv, full seven-field multiline CSVs, unique two-/four-field goal keys and boolean Valid verdicts are audited. Final readers are mapped and recorded before invocation; tests run only after substantive captures close. Prior sealed tasks remain immutable.

No new implementation defect or external reachability claim is established by the admitted readonly/lifetime controls. They expose unfinished candidate requirements and callback ownership/lifetime design boundaries. Existing repaired capacity/arithmetic/parser findings remain in the dedicated main fixes record; this task changes annotations and private tooling only. The local finding reconciliation links those records and the earlier ACK/NAK callback qualifications. Self-review does not substitute for coordinator review: reviewed, accepted and certified are false.

The mismatch, zero, readonly and dispatcher finite Eva contexts each retain two Unknown Offer entry requirements (nine Valid), along with two Unknown NIC call requirements. Their later Dead branches are not path coverage. Readonly and dispatcher combined exports remain233/240 and148/156; the incomplete independent and other caller attempts do not become proofs from native observations.

A reporting-only metadata preparer launch failed before any child or input capture because its child argv lacked the recorder-required --out argument; only an empty recorder directory was created. A subsequent preparation check wrongly expected that directory absent and stopped before generating its corrected plan; attempting the absent plan also stopped before any child. Original argv/logs and preparer are preserved. Fresh preparation adds the required argument and copies the validator companion modules. No validator, tests, proof or native program was repeated for these corrections.

## Runtime controls

- native-01/negative-null-context: excluded guarded Offer entry-domain control; first intended memory site matched=True; source-bound project callsite matched=True; explicit abort marker=False.
- native-01/negative-null-message: excluded guarded Offer entry-domain control; first intended memory site matched=True; source-bound project callsite matched=True; explicit abort marker=False.
- native-01/negative-null-interface: excluded guarded Offer entry-domain control; first intended memory site matched=True; source-bound project callsite matched=True; explicit abort marker=False.
- native-01/negative-null-netcontext: excluded guarded Offer entry-domain control; first intended memory site matched=True; source-bound project callsite matched=True; explicit abort marker=False.
- native-01/negative-unread-yiaddr: excluded guarded Offer entry-domain control; first intended memory site matched=True; source-bound project callsite matched=True; explicit abort marker=False.
- native-01/negative-readonly-context-forward: admitted unsafe Offer forwarding domain; not rejected precondition; first intended memory site matched=False; source-bound project callsite matched=True; explicit abort marker=False.
- native-01/negative-callback-free-packet-success: admitted unsafe Offer forwarding domain; not rejected precondition; first intended memory site matched=False; source-bound project callsite matched=True; explicit abort marker=False.
- native-01/negative-callback-free-context: admitted unsafe Offer forwarding domain; not rejected precondition; first intended memory site matched=False; source-bound project callsite matched=True; explicit abort marker=False.
- native-01/negative-state-clears-lock: admitted unsafe Offer forwarding domain; not rejected precondition; first intended memory site matched=True; source-bound project callsite matched=True; explicit abort marker=False.
- native-01/negative-parse-abort-sentinel: explicit abort-only callback boundary, no memory/normal-return proof; first intended memory site matched=False; source-bound project callsite matched=False; explicit abort marker=True.

## Replay

Generate a fresh matching profile with run_baseline.py --assets --out from CycloneTCP. primary/run_offer.py accepts --run --assets --out and --phase setup/proof/native, with launch.py/full SDK wrapper. Never load a historical saved state into a fresh source run. Fixed120s wall/1s prover/par1 limits remain unchanged. Formal assets are primary; native assets are native-fixed. The corrected native preparation phase is native-setup and changes no production code or contract. All finite Eva fixtures use program entry (-no-lib-entry) from the first phase.

The read-only final-tools/validate_replay.py accepts explicit --baseline, repeated --phase, --assets and a fresh --out. It checks full captures, exact ordered argv, nonempty successful exports, bool verdicts, unique two-/four-field goal keys, full CSVs and actual source-bound native controls without rerunning analysis or tests; solver variance is allowed.

The first31policy/15feature tests ran after substantive captures. All preceding local seals were rehashed.
