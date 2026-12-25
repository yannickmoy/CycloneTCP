# IPv4 classification

[Evidence](ipv4-classification-results.json), [annotation patch](ipv4-classification-annotations.patch).

ipv4IsTentativeAddr passes **23/23** independent goals and ipv4GetAddrScope **19/19**. Both are registered. Caller replays close **22/22** supplemental goals and **73/73** selected properties, with no Dead properties. Both From clauses validate. Eva proves 12 of 17 caller assertions directly; WP closes the rest.

The tentative predicate returns TRUE exactly when a table entry has TENTATIVE state and the requested address. The reviewed default configuration has one address slot. All uint32 state/key values are admitted. Address fields need initialization only for reached tentative entries; states and addresses after a first match may be unwritten. The caller demonstrates uninitialized address storage under INVALID, VALID and unnamed states. The interface must be readable. No fields are written.

Scope is interface-local for 127/8, link-local for the all-ones broadcast address, 224.0.0/24 or 169.254/16, and global otherwise. The proof covers all uint32 addresses, including unspecified zero and unnamed/reserved ranges according to the actual implementation; it does not assert routing policy or protocol conformance.

The first scope run closed its runtime checks but left the simplified exact-value postcondition open. Splitting paths left one mask implication. An isolated positive-implication check closed with Qed; a checked source assertion states that the Local Network Control Block implies multicast membership. The final function proof uses this assertion and path splitting. No axiom, imported scalar theorem, memory-model change or weakened contract is involved. Exploratory bitwise tactics were not adopted. The tentative proof uses two loop invariants and a decreasing variant.

Native ASan/UBSan controls execute **1835008 actual calls**: 786432 tentative checks across three uint32 state partitions, equal/unequal keys and explicit tentative controls; 1048576 scope checks spanning every 16-bit pair combined with eight boundary pairs in both positions. Expected scope is computed from numeric octets without the implementation's masks. Complete interface frames pass. These native controls are bounded; partial initialization is checked by formal callers. Two strict native caller checks, token/native-preprocessing equality, stable input hashes, 31 policy tests and twelve feature tests pass.

Cyclic public headers carry source-contract notes; the runner imports full contracts after structure definitions with --contract-interfaces. Production C and installed models are unchanged. No helper calls or selected incompatible-cast, union or implicit memory-model hypothesis warnings appear.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/ipv4-classification-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_ipv4_classification_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_ipv4_classification_dependencies.py --run FRESH --out FRESH_FROM
python3 proof/frama-c/codebase/verify_ipv4_classification_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_ipv4_classification_native_contexts.py --run FRESH --out FRESH_TYPES
~~~
