# IPv4 local-host lookup

[Evidence](ipv4-local-host-results.json), [annotation patch](ipv4-local-host-annotations.patch).

ipv4IsLocalHostAddr passes **54/54 independent goals** and is registered. The general caller closes **28/28** supplemental goals, with **123 Valid selected properties and one Unknown From clause**. Its empty-list and table dependency clauses validate. A separate caller spans the complete 24-bit suffix of 127/8 and validates the remaining loopback clause plus all four of its assertions. These are separate contextual checks: the original mixed-context From row remains Unknown. No Dead property is counted as a proof.

Every 127/8 address returns TRUE without accessing the context. NULL, live and one-past context pointers are covered. For non-loopback addresses, an empty interface list returns FALSE without reading its table pointer. A nonempty list returns TRUE exactly when any reached address slot has VALID state and a matching key. Full uint32 interface counts, keys and enum states are admitted in the target contract. The default profile has one address slot per interface. Only the states and VALID-state address fields in the reached prefix require initialization; the suffix after an early match may be unwritten. The function writes no objects.

Four loop invariants and two decreasing variants prove traversal and exact membership. The first run closed 53/54 goals. The remaining pointer-value goal lacked a validity hypothesis because WP filtered a clause combining initialization and validity. Splitting that clause into two logically equivalent requirements closed all 54 without changing the accepted inputs or disabling initialization checks. Source C and installed models are unchanged.

The full-address caller exercises NULL/one-past loopback contexts, an empty list with an unwritten pointer, a three-interface early match with unwritten suffix, inactive entries with unwritten addresses and full uint32 state/key choices. Eva proves 9 of its 13 assertions directly; WP closes the rest. Explicit loopback call sites, a bitwise-domain experiment and equality propagation did not close the mixed From row; the extra domains were not retained. The separate loopback caller forms addresses with all 24 suffix bits unconstrained, and confirms that context metadata remains uninitialized.

Native ASan/UBSan checks execute **303106 actual calls**: counts 0..3, every occupancy mask, three inactive states, seven key choices and 256 object patterns; 65536 loopback addresses each with NULL and one-past contexts; and empty lists with NULL/one-past table pointers. Numeric first-octet and reverse-membership oracles validate results, and complete context/interface-table frames pass. These native checks are bounded and do not replace the universal WP result. Native-second remains applicable because final production source/header hashes match; subsequent changes affect only callers/drivers and registration.

Native token/preprocessing equality, one strict native general-caller check, stable input hashes, 31 policy tests and twelve feature tests pass. No helper contract, incompatible-cast, union or implicit memory-model hypothesis is used. The cyclic header carries a source-contract note; --contract-interfaces imports the full contract after structure definitions.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/ipv4-local-host-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_ipv4_local_host_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_ipv4_local_host_dependencies.py --run FRESH --out FRESH_FROM
python3 proof/frama-c/codebase/verify_ipv4_local_host_loopback_dependencies.py --run FRESH --out FRESH_LOOPBACK_FROM
python3 proof/frama-c/codebase/verify_ipv4_local_host_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_ipv4_local_host_native_contexts.py --run FRESH --out FRESH_TYPES
~~~

The general context driver intentionally exits nonzero while its original From row remains Unknown; consult both dependency reports as described above.
