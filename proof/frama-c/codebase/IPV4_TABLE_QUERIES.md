# IPv4 table queries

[Evidence](ipv4-table-queries-results.json), [annotation patch](ipv4-table-queries-annotations.patch).

ipv4IsHostAddrValid passes **19/19** independent goals and arpFindEntry **25/25**. Both are registered. Caller replays close **24/24** supplemental goals and **98/98** selected properties, with no Dead properties. Both From clauses validate. Eva proves 15 of 19 caller assertions directly and WP closes the remaining four.

The host predicate returns TRUE exactly when an address state is VALID. The reviewed default configuration has one address slot. All representable uint32 enum states are admitted; address values and unrelated interface fields need not be initialized.

ARP lookup returns the first entry whose state is not NONE and whose IPv4 key matches, or NULL if no entry matches. The default cache has eight slots. Free entries need no initialized key, and slots after the first match may remain unwritten. The caller demonstrates both cases, full uint32 state/key domains, duplicate keys and successive removal of the earliest matches. Key zero and unnamed active states are retained. The interface itself must be readable; these functions do not admit NULL interfaces.

There are no helper calls or assumed helper effects. Four loop invariants and two decreasing variants establish exact values, bounds and termination. Cyclic public headers carry source-contract notes; the runner imports the complete contracts after structure definitions with --contract-interfaces. Production C and installed models are unchanged.

Native ASan/UBSan controls execute **983040 actual calls**: 196608 host checks across three uint32 state partitions and 786432 ARP checks across every occupancy mask, three active states, 256 object/key patterns, duplicate keys and missing keys. Independent reverse scans compute expected results, and whole interface objects are compared for unintended writes. These native controls are bounded; partial initialization is checked by the formal callers. Two strict native caller checks, token/native-preprocessing equality, stable input hashes, 31 policy tests and twelve feature tests pass.

The first independent run already closed all target goals. Its ARP caller failed to parse a nested pointer/null conditional in an assertion; adding explicit pointer types fixed that test annotation without changing the target contract or C. The second caller run passed all checks. No selected incompatible-cast, union or implicit memory-model hypothesis warning appears.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/ipv4-table-queries-selection.json --out FRESH --jobs 2 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_ipv4_table_queries_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_ipv4_table_queries_dependencies.py --run FRESH --out FRESH_FROM
python3 proof/frama-c/codebase/verify_ipv4_table_queries_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_ipv4_table_queries_native_contexts.py --run FRESH --out FRESH_TYPES
~~~
