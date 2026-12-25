# IPv6 global-address state getter

[Evidence](ipv6-global-state-results.json), [annotation patch](ipv6-global-state-annotations.patch).

ipv6GetGlobalAddrState is registered with **12/12 independent WP goals** under its actual wrapped-index semantics. Caller replays close **8/8** supplemental goals and **46/46** selected properties, with no Dead properties. Both From clauses validate. Eva proves six of nine caller assertions directly and WP closes three more.

The implementation tests and reads `(uint_t)(index + 1)`. With the reviewed 32-bit uint_t, **UINT_MAX wraps to zero and reads address slot 0**, which ipv6GetLinkLocalAddrState uses for the link-local address. A caller with a preferred state in slot 0 returns PREFERRED for UINT_MAX, not INVALID. The formal assertion and three native controls confirm this behavior. These proofs do not establish that every oversized global-address index is rejected; that stronger expectation is false. No C fix was made.

For NULL or an incremented index outside the three-slot table, the result is INVALID without dereferencing the interface. An invalid-index interface may therefore be one-past. For the readable branch, only the selected state must be initialized. The previous all-state initialization requirement is relaxed accordingly. Full uint32 indices and representable enum states are retained, and the interface is never modified. The caller demonstrates UINT_MAX with only slot 0 initialized, followed by fully symbolic indices and independent symbolic values in all three slots.

The public header is part of a cyclic structure dependency. Its note points to the source contract, which --contract-interfaces imports after NetInterface is complete; generated interface units are pinned in the run evidence. There is one primary contract and no duplicated full header contract.

Native ASan/UBSan checks execute **1179651 actual calls**. They cover three 65536-value uint32 index partitions over three complete object patterns, paired NULL calls, and one-past invalid-index interfaces. A widened 64-bit arithmetic oracle computes the wrapped slot, and complete interface objects are compared. Stable hashes, token/native-preprocessing equality, strict native caller type checking, 31 policy tests and twelve feature tests pass. No helper, body hint or installed-model change was needed, and no selected incompatible-cast, union or implicit memory-model hypothesis warning appears.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/ipv6-global-state-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_ipv6_global_state_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_ipv6_global_state_dependencies.py --run FRESH --out FRESH_FROM
python3 proof/frama-c/codebase/verify_ipv6_global_state_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_ipv6_global_state_native_contexts.py --run FRESH --out FRESH_TYPES
~~~
