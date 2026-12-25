# IPv4 first-address getters

[Evidence](ipv4-first-getters-results.json), [annotation patch](ipv4-first-getters-annotations.patch), [caller replay](verify_ipv4_first_getters_context.py), [state-separated dependency replay](verify_ipv4_first_getters_state_dependencies.py).

Three newly reviewed wrappers pass **76/76 independent WP goals**: ipv4GetHostAddr 30, ipv4GetSubnetMask 23, ipv4GetDefaultGateway 23. Fresh indexed-callee proofs close **204/204 goals** (92, 56, 56), and the actual core/no-RTOS lock helpers close **12/12**. The wrappers only forward to the indexed function with index zero, so the reviewed no-direct-RTE exception is appropriate: call requirements are proved and runtime guards are generated and proved in the actual callees. No guard is suppressed and no empty stub is counted as a new proof.

The contracts preserve NULL-error behavior, exact first-slot values, successful output initialization and memory frames. The host getter returns zero for every state except VALID and only requires address initialization in that VALID state. Output may alias the source field or other suitable fields; separation is required only from the interface's network-context pointer so unlock still uses that pointer. Error cases do not require validity of the unused interface/output pointer. Other interface fields and the no-RTOS mutex may remain unwritten.

The initial wrapper attempts left one NULL-error frame goal open each: WP's union of behavior frames allowed a hypothetical output write even in the NULL-interface case. A separate annotation-only proof view added an explicit conditional global frame to wrapper and indexed callee; all 122 host-pair goals then passed, with identical native preprocessing and C tokens. The final change adds the corresponding redundant frame to all three pairs. It requires no additional input condition and does not permit writes on NULL-error paths. The actual indexed bodies prove the new frames.

The caller replays close **92/92 supplemental goals** with **405 Valid properties**, two original Unknown host From clauses and three Dead checks. Each Dead check belongs to the indexed getter's invalid-index memory write, unreachable through an index-zero wrapper; none is a caller assertion or call requirement, and none is counted as a success. Independent indexed proofs also cover invalid indices.

The original host dependency join is retained. A supplemental caller partitions the full uint32 state domain into 0..1, VALID=2 and 3..UINT32_MAX at separate call sites, with initialized address data required only for VALID. It also calls the indexed getter's NULL and invalid-index paths directly. All **five host-wrapper and seven host-callee From locations**, plus **98 call requirements**, validate. The subnet-mask and gateway wrappers each validate their three From locations in the original callers. This combines the original caller proofs with explicit supplemental dependency evidence rather than relabeling Unknown or Dead properties.

Across the three main callers, Eva proves 27 of 39 assertions directly and WP closes twelve more. They exercise NULL with one-past unused pointers, full uint32 data and host state, initially unwritten output, self/cross-field output aliases, preserved metadata, and untouched unrelated fields. The ASan/UBSan campaign passes **36,864 actual calls** through the wrappers, indexed getters and actual lock bodies: three getters, 256 uint32 byte patterns, eight state values and six call cases. Complete interface and network-context byte comparisons check side effects.

This scope uses the documented feature profile with IPv4 enabled and the actual pinned no-RTOS mutex implementation. It does not certify other RTOS backends or concurrency. The definition-only wrapper contracts have 19 requirements, 15 postconditions, eleven From locations, seven behaviors, three conditional global frames, termination and no exit. Three matching global frames were added to the indexed contracts; no body hints, new axioms or executable C changes were made.

Stable input hashes, native preprocessing equivalence, three strict native caller checks, 30 policy tests and eleven feature tests pass. No incompatible-cast, union or implicit-separation warning is accepted. Earlier proofs remain source-bound historical records; the 204 indexed-callee goals here are fresh closure checks, not three additional newly proved functions.

Replay from the CycloneTCP root into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/ipv4-first-getters-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/ipv4-first-getters-closure-selection.json --out FRESH_CLOSURE --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_ipv4_first_getters_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_ipv4_first_getters_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_ipv4_first_getters_state_dependencies.py --run FRESH --out FRESH_STATE_DEPENDENCIES
python3 proof/frama-c/codebase/verify_ipv4_first_getters_helpers.py --run FRESH --out FRESH_HELPERS
python3 proof/frama-c/codebase/verify_ipv4_first_getters_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_ipv4_first_getters_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXT
~~~

The context script intentionally exits nonzero while preserving its raw Unknown/Dead properties; use the documented review and supplemental dependency report when assessing this checkpoint.
