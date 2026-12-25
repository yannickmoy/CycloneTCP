# NAT port-range forwarding

[Evidence](nat-rule-range-results.json), [annotation patch](nat-rule-range-annotations.patch).

**natSetPortRangeForwardingRule passes 142/142 independent goals.** The registry entry is reviewed. Caller checks pass **51/51** supplemental goals and **364/364** selected properties, with no selected Dead properties. All eleven From clauses validate. Eva proves 89 of 129 assertions; WP closes the remaining forty. Actual netLock/netUnlock and no-RTOS mutex helpers pass **12/12** goals; empty mutex bodies have reviewed no-direct-RTE exceptions.

The contract preserves the implementation's error order: NULL context or private interface returns ERROR_INVALID_PARAMETER without reading context; an out-of-range index returns that error after reading only the count; unsupported protocols then return ERROR_INVALID_PROTOCOL. TCP and UDP success stores all seven fields exactly and initializes them. The private-port maximum equals `(privatePortMin + publicPortMax + 65536 - publicPortMin) % 65536`. Zero ports, inverted public ranges and wrapped private ranges are retained. This specifies actual behavior, not validation of a usable forwarding configuration.

All uint32 index/count/protocol/IP values and uint16 port values are retained. On success, the context's lock and rule pointers must be initialized, the lock context valid, the rule base an object pointer and only the selected entry writable. The written fields must be separated from the context's lock pointer, which is reread afterward. Unused metadata and destination fields may initially be unwritten. The private interface is stored without dereferencing; live and one-past pointers are covered. A NULL private interface permits an unused one-past context, and read-only contexts are permitted on error paths. No full-table capacity or ordered-port-range restriction is added.

The caller covers the early guards, explicit error-count/index sites, all unsupported protocol values through three intervals, four selected slots for TCP and UDP, full independent port/IP values, counts through UINT32_MAX and neighboring protocol frames. It does not represent every allowed heap or index/count combination; the independent proof is separate. All reached lock/mutex properties validate. The first independent and caller attempts passed. Registration changes only the review flag; companion evidence remains bound to the first run's matching source/configuration.

Native ASan/UBSan checks execute **8060963 actual calls** with a wide uint64 modulo oracle. They cover three uint32 IP/protocol/index partitions, four port patterns spanning all uint16 values and inverted/wrapped cases, four selected slots, both supported protocols, 256 context/table patterns, live/one-past private interfaces, early errors, huge declared counts with selected-entry storage, and static const unused/error contexts. Results and complete context/table frames pass per call; net/interface frames pass after each seed group. One strict native caller check, token/native-preprocessing equality, stable input hashes, 31 policy and twelve feature tests pass. No executable C or installed-model changes. This uses the pinned no-RTOS locks and makes no concurrency claim.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/nat-rule-range-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_nat_rule_range_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_nat_rule_range_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_nat_rule_range_helpers.py --run FRESH --out FRESH_HELPERS
python3 proof/frama-c/codebase/verify_nat_rule_range_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_nat_rule_range_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
~~~
