# IPv6 address-state update

[Evidence](ipv6-state-change-results.json), [annotation patch](ipv6-state-change-annotations.patch).

ipv6ChangeAddrState passes **6/6 independent goals** and is registered for the default configuration **without IPV6_CHANGE_ADDR_STATE_HOOK**. Caller replays close **7/7** supplemental goals and **31/31** selected properties, with no Dead properties. Its sole From location validates. Eva proves three of six caller assertions directly; WP closes the remaining three.

The input entry must be readable and its state initialized. Only a genuinely changed value requires writable state storage. The exact final state equals newState, and the conditional write frame is empty when old and new states match. Full uint32 enum representations, including unnamed states, are retained. Other fields may remain unwritten and are unchanged. No helper is called in the reviewed configuration; an application-defined hook is outside this proof. Definition and declaration contracts share the hook guard.

The first revision passed ten independent goals but retained an Unknown From clause on a redundant changed behavior after From merged changed/unchanged calls. The final contract removes the duplicate behavior clauses and keeps the equivalent conditional global frame, exact value guarantee and guarded writability requirement. No input restriction or extra assumption was added.

The formal caller checks full-width old/new values, repeated equal state, untouched lifetime fields, and a const-qualified view of mutable storage. Native controls additionally call the unchanged branch on six actual static const objects. They do not attempt to modify read-only storage.

Native ASan/UBSan checks execute **786438 actual calls**: three uint32 old-state partitions, equal/zero/max/high-bit-flipped new states, 256 complete-entry byte patterns, and six static const controls. Exact state and complete object-frame checks pass. One strict native caller check, token/native-preprocessing equality, stable hashes, 31 policy tests and twelve feature tests pass. Production C and installed models remain unchanged. No selected cast, union or implicit memory-model hypothesis warning appears; this function accesses the scalar state field, not the address union.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/ipv6-state-change-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_ipv6_state_change_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_ipv6_state_change_dependencies.py --run FRESH --out FRESH_FROM
python3 proof/frama-c/codebase/verify_ipv6_state_change_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_ipv6_state_change_native_contexts.py --run FRESH --out FRESH_TYPES
~~~
