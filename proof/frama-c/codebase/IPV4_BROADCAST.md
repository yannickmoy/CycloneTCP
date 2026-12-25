# IPv4 broadcast getter

[Evidence](ipv4-broadcast-results.json), [annotation patch](ipv4-broadcast-annotations.patch).

ipv4GetBroadcastAddr passes **80/80 independent WP goals** and is registered for the default one-address-slot profile. Caller replays close **22/22 supplemental goals and all 106 selected properties**, with no Dead properties. All four From clauses validate. Eva proves ten of sixteen caller assertions directly and WP closes six more.

The implementation selects the first entry whose state is not INVALID, including TENTATIVE and unnamed uint32 states. A separate output receives address OR complemented mask. If the output aliases the address itself, that same formula holds using the entry values. If it aliases the selected subnetMask, the initial address assignment changes the mask before the next read, so the result is **UINT32_MAX**. An initially unwritten aliased mask is safe because it is written before it is read. The proof records actual behavior; production C is unchanged.

NULL interface or output returns ERROR_INVALID_PARAMETER without accessing the other pointer; that other pointer may be one-past. If no address is available, the function returns ERROR_NO_ADDRESS without writing the output, which may also be one-past. Only state fields reached by the search and the address/mask actually read must be initialized. Output validity is required only when a value is written. No blanket interface/output separation is imposed. Full uint32 state, address and mask domains are retained.

Nine loop invariants retain the nonmatching prefix, pending status and required entry values/initialization. One checked body assertion supplies the uint32 complement identity. The scoped strategy decomposes the equality over 33 bits, including the extra zero bit; both resulting children validate. There are no new axioms or assumed helpers.

The first run closed 78/79 goals, leaving the exact value postcondition open. Printed formulas showed filtered initialization-guarded value invariants. Disabling the initialization filter alone left the same goal open and was not adopted. Replacing two value guards with the actual selected-entry condition and adding the complement assertion moved the sole gap to that assertion (79/80). A scalar diagnostic showed that the 32-bit tactic printed a true child without recording it as proved; explicit Qed selection did not fix that result. The 33-bit checked decomposition validated both children, followed by complete full-function and caller replays. No diagnostic partial result was accepted as a proof.

Native ASan/UBSan checks execute **2359300 actual calls**, including **589824 successful mask-alias cases**. Three uint32 address partitions, four state values, patterned masks and three output placements cover separate storage, address alias and mask alias. A bit-by-bit oracle computes expected ordinary results, and complete interface/guarded-output objects are compared. NULL and one-past error paths are included. These finite controls supplement the full symbolic scalar-domain proofs. One strict native caller check, token/native-preprocessing equality, stable input hashes, 31 policy tests and twelve feature tests pass. Other address-list capacities are not certified by this run.

The cyclic header carries a source-contract note; --contract-interfaces imports the full specification after type definitions. The conditional global frame is checked alongside the behavior frames. The selected independent run has no incompatible-cast, union or implicit memory-model hypothesis warning. Installed models are unchanged. Strategy syntax was cross-checked against the [WP manual](https://www.frama-c.com/download/frama-c-wp-manual.pdf#page=51); acceptance rests on the local replay evidence.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/ipv4-broadcast-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_ipv4_broadcast_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_ipv4_broadcast_dependencies.py --run FRESH --out FRESH_FROM
python3 proof/frama-c/codebase/verify_ipv4_broadcast_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_ipv4_broadcast_native_contexts.py --run FRESH --out FRESH_TYPES
~~~
