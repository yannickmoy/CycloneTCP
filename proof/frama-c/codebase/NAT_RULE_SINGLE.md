# Single-port NAT forwarding wrapper

[Evidence](nat-rule-single-results.json), [annotation patch](nat-rule-single-annotations.patch).

**Actual-body verification passes 166/166 goals** for natSetPortForwardingRule, after removing the range setter's declaration/definition contracts from temporary views and inlining its actual body. The caller contract is retained. The actual range setter separately passes **142/142** goals and the lock/mutex helpers **12/12**. Empty mutex bodies have reviewed no-direct-RTE exceptions.

Ordinary modular verification remains **39/43**. The open goals are `typed_natSetPortForwardingRule_assert_rte_initialization` and `typed_natSetPortForwardingRule_{absent,outside,unsupported}_assigns_normal_part1`. These are return-value initialization and three error-path frames. The ordinary registry entry remains unreviewed; actual-body acceptance is separate.

Caller checks pass **51/51** supplemental goals and **337/337** selected properties, with no selected Dead properties. All eleven wrapper From clauses and all eleven range-callee From clauses validate. Eva proves 89 of 129 assertions; WP closes forty. Five range-callee posts that remain Unknown in Eva are covered by the separate 142-goal independent callee proof with valid call requirements.

The contract retains NULL context/private-interface errors, index errors before protocol errors, TCP/UDP success, and full uint32 index/count/protocol/IP and uint16 port domains. Success stores equal public endpoints and equal private endpoints, the exact protocol/interface/IP, and initializes all seven fields. Only selected rule storage is required. Rule-base object provenance and separation of the written fields from the reread lock pointer are explicit. Unused metadata and destination fields may be unwritten. NULL private interface permits an unused one-past context; the stored private interface itself may be one-past because this setter never dereferences it. This verifies the setter, not the later usability of a forwarding configuration.

The first actual-body replay was rejected at the parsed-body guard before WP: Frama-C's default preprocessor starts with -I., so it selected the original header instead of the stripped view and retained an inline contract. The corrected replay puts the view directory first in the preprocessor command. Token equality, native preprocessing equality, absence of the residual callee call, and absence of inline statement contracts all pass. The failed setup is preserved and contributes no proof goals. Production executable C and installed models are unchanged.

Native ASan/UBSan checks execute **8060963 actual wrapper calls**, linking the actual range setter and no-RTOS locks. They cover full-width port patterns, three uint32 IP/protocol/index partitions, four selected slots, both supported protocols, 256 object patterns, live/one-past private interfaces, early errors, huge declared counts with selected-only storage and static const unused/error contexts. Exact results, endpoints and complete context/table frames pass per call; net/interface frames pass after each seed group. Matching-profile unsigned 32-bit protocol/index/count and 16-bit port representations are separately checked. One strict native caller check, stable input hashes, 31 policy and twelve feature tests pass. No concurrency claim is made.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/nat-rule-single-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_nat_rule_single_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_nat_rule_single_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_nat_rule_single_helpers.py --run FRESH --out FRESH_HELPERS
python3 proof/frama-c/codebase/verify_nat_rule_single_body.py --run FRESH --out FRESH_BODY
python3 proof/frama-c/codebase/verify_nat_rule_single_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_nat_rule_single_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
~~~
