# NAT port-forwarding rule removal

[Evidence](nat-rule-clear-results.json), [annotation patch](nat-rule-clear-annotations.patch).

**natClearPortForwardingRule passes 45/45 independent goals.** The registry entry is reviewed. Caller checks pass **6/6** supplemental goals and **199/199** selected properties, with no selected Dead properties. All four From clauses validate, and all 52 caller assertions are Valid in Eva. Actual netLock/netUnlock and no-RTOS mutex helpers pass **12/12** goals; empty mutex bodies have reviewed no-direct-RTE exceptions.

NULL or an out-of-range index returns ERROR_INVALID_PARAMETER without writes. Success returns NO_ERROR, sets exactly the selected protocol to NONE and initializes it. All uint32 indices and declared counts are retained. The contract requires only the selected entry's writable storage, not storage for the entire declared count. Rule and lock pointers need initialization only on success. A readable context suffices on the error path, including const contexts. The stored rule base must be an object pointer on success, and the written protocol must be separated from the context's lock pointer, which is reread afterward. Other rule fields may be unwritten.

The first independent attempt passed 44/45, leaving `typed_natClearPortForwardingRule_assert_rte_pointer_value_2`. Its printed goal required provenance of the stored rule base; validity of base+index alone did not establish that the base belonged to an object. The final guarded object-pointer requirement makes that input obligation explicit without requiring the whole declared table. All caller obligations pass.

The first caller used two related symbolic bounds. Eva lost count<=index and explored an impossible path into an uninitialized lock pointer. The caller proof retained an unsupported alignment obligation. A checked bound assertion and interprocedural octagon experiment did not resolve it; these attempts are preserved, and octagon is not adopted. The final caller uses empty-table/full-index, full-count/UINT32_MAX-index and four-entry/out-of-range-index error sites. It covers the full scalar domains separately, not every ordered count/index pair from the original caller. Four selected-slot cases retain full counts index+1..UINT32_MAX, unwritten destination fields, marked neighboring protocols and repeated calls. This caller refinement does not narrow the independently proved contract.

Native ASan/UBSan checks execute **1179666 actual calls**: three uint32 index partitions, counts 0..4, NULL errors, 256 context/table patterns, unused pointer bytes on error, selected slots with huge declared counts but four-entry backing, and two static const out-of-range contexts. Exact results and complete context/table/net frames pass. One strict native caller check, token/native-preprocessing equality, stable input hashes, 31 policy and twelve feature tests pass. No executable C or installed-model changes. The proof uses the pinned no-RTOS lock implementation; no concurrency claim is made.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/nat-rule-clear-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_nat_rule_clear_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_nat_rule_clear_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_nat_rule_clear_helpers.py --run FRESH --out FRESH_HELPERS
python3 proof/frama-c/codebase/verify_nat_rule_clear_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_nat_rule_clear_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
~~~
