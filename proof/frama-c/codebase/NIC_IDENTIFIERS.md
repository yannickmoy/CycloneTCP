# NIC identifiers through bounded parent chains

[Evidence](nic-identifiers-results.json), [annotation patch](nic-identifiers-annotations.patch), [caller replay](verify_nic_identifiers_context.py), [dependency replay](verify_nic_identifiers_dependencies.py), [native controls](verify_nic_identifiers_native.py), [disabled branches](verify_nic_identifiers_disabled.py).

`nicGetSwitchPort`, `nicGetVlanId` and `nicGetVmanId` are registered as independently proved, with **57/57 goals each: 171 total**. The enabled implementations have no callees. They are read-only and terminate because their uint32 loop counter is bounded by the initial network context's uint32 interface count, including cyclic parent graphs and self-links.

The contracts require readable initial interface/network-context storage and initialized fields actually read. For a positive count, the initial interface belongs to a readable pool, each pool member's selected identifier and parent are initialized, and every non-NULL parent stays in that pool. No acyclicity, driver initialization, padding initialization or pool/network separation is required. All uint32 counts and raw uint8/uint16 identifier values remain in the specified domain. With count zero, the root can be outside any pool; its parent and the network pool pointer may remain unwritten.

The universal functional postconditions establish that the returned value belongs to an initialized field of a readable interface reachable from the original root. A nonzero root identifier, a NULL root parent, and count zero have exact root-value guarantees. For positive counts the value also occurs in the configured pool. First-nonzero selection over arbitrary graphs is not separately formalized as an equivalence; the native controls check concrete inheritance and precedence cases. Ten invariants per loop retain bounds, membership, initialization, pointer safety, reachability and the exact root cases. The three reachability-step assertions are proved. The existing structural inductive relation is reused; no new axiom or assumed lemma is added.

The complete caller replays pass **47/47 supplemental goals each: 141 total**, and **all 564 selected properties**. Ordinary runs have 129 Valid body properties; their 24 remaining Unknown caller requirements are discharged in the complete replay. All **six From clauses** validate. The **105 caller assertions** comprise 45 behavior/frame/initialization checks and 60 checked proof facts. Eva proves 54 directly and WP closes 51; the proof facts are not additional production-function successes.

Caller coverage includes arbitrary NULL/in-pool parents, every starting node of a three-node pool, full field-value ranges, inherited identifiers, cycles, self-cycles, maximum raw identifiers, NULL-parent termination, and count zero with an external root and unwritten parent/pool pointer. The first dependency analysis lost precision for an interval-selected starting node. Separate call sites for all three starting nodes retain every case and validate From; isolated diagnostics confirm that the imprecision followed the starting pointer rather than the parent graph. Identifier fields are listed as both data and control dependencies. Checked context and closed-pool assertions before calls stabilize the quantified caller obligations without changing function requirements or prover budgets. Earlier open obligations are retained.

Native GCC/UBSan checks execute **919,296 actual calls**. They exhaust every uint8 switch-port value and every uint16 VLAN/VMAN value in seven fixed layouts: terminal root, one/two-link inheritance, cycle, self-cycle, root precedence, and zero count. Expected values are explicit for each layout; no replacement traversal oracle is used. These are finite graph/count controls, not exhaustive heap coverage. Native caller types and production preprocessing equivalence also pass.

With all parent-interface features disabled, the three actual constant-return branches pass **6/6 separate goals, 19 Valid properties and ten controls**, including NULL, one-past and unwritten object arguments. These stubs are not counted as new proved functions. Their lack of direct RTE-generating operations is an explicit exception. A header view omits only the parent-chain annotation that becomes empty in this configuration; native preprocessing confirms the selected bodies are identical. No active definition or installed model is changed.

A [VMAN-only configuration check](verify_nic_identifiers_vman_mix.py) enables VMAN while disabling VLAN, virtual interfaces and port tagging. Native compilation fails both before and after the annotations because `NetInterface.parent` is absent although the VMAN getter uses it. Preprocessed executable C is identical. That feature mixture is outside the accepted result; no prerequisite or C fix was added. Other untested mixtures and machine layouts remain outside this checkpoint.

All accepted inputs stayed unchanged; 29 policy tests and nine feature tests pass. No executable production C changed. Typed memory is used. Generic unsupported WP alignment/function-call guard classes and unrelated legacy physical-interface contract-merge warnings remain visible. There are no indirect calls in these getters, selected caller properties all validate, and no Dead/unreachable property is counted as positive evidence. Results are source-bound to the recorded x86_64 enabled profile and the separate disabled replay.

The first Qed-only print accidentally reused the second diagnostic replay's CSV/save paths; an explicit artifact note identifies those files. That run is not accepted evidence. Its original portfolio log/report/result remain retained, later prints use isolated paths, and all final artifacts come from fresh directories.

Replay from the CycloneTCP root into fresh directories:

```sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/nic-identifiers-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_nic_identifiers_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_nic_identifiers_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_nic_identifiers_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXT
python3 proof/frama-c/codebase/verify_nic_identifiers_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_nic_identifiers_disabled.py --run FRESH --out FRESH_DISABLED
python3 proof/frama-c/codebase/verify_nic_identifiers_vman_mix.py --run FRESH --out FRESH_VMAN_MIX
```
