# NAT port-forwarding rule lookup

[Evidence](nat-rule-match-results.json), [annotation patch](nat-rule-match-annotations.patch).

**natMatchPortForwardingRule passes 96/96 independent goals** and is registered as reviewed. The caller passes **33/33** supplemental goals and **369/369** selected properties, with no selected Dead properties. The one From clause validates. Eva proves 21 of 27 caller assertions; WP closes six.

The contract proves termination, no memory writes, and the exact earliest match, or NULL when no rule matches. Inbound traffic is selected when the packet interface equals the public interface; it matches protocol and the inclusive public-port interval. Outbound matching also requires the private interface and source IP, then the inclusive private-port interval. Two fully defined predicates express those conditions; they are not new axioms or assumed helper theorems. Returned non-NULL pointers are readable entries in the input table.

Requirements preserve the implementation's short circuits. Context, packet, count and direction-pointer fields must be readable/initialized; positive counts need an initialized table pointer. Rule storage and fields are required only along the reached prefix through the first match. Inbound mismatching protocols need no port fields; a failed lower-bound comparison needs no upper bound. Outbound mismatches similarly stop before protocol, IP, or port fields as applicable. Interface values must be NULL or object pointers, including one-past pointers, and are never dereferenced. No separation requirement is introduced. Read-only storage is allowed. Full uint32 count/protocol/IP and uint16 port domains, inverted intervals and zero protocol are retained. Unlike a protocol-filtered lookup, a rule whose protocol is NONE can match a packet with protocol zero when its range matches; the theorem describes that actual behavior.

The caller covers empty tables with pointer/protocol unwritten; every interface/protocol/IP/lower-bound short circuit; first matches with UINT32_MAX declared count and prefix-only storage; and two-entry symbolic full-width protocol/IP/port/range tests with exact first-match assertions. It includes NULL/live/one-past interface values and unused interface/lock fields. This finite set of heaps and dependency checks is separate from the independent proof. The first independent and caller attempts passed; registration changed only the review flag and companion evidence retains the first run's matching source/configuration.

Native ASan/UBSan checks execute **7864328 actual calls**. The main sweep spans three uint32 protocol/IP partitions, all uint16 query ports, both directions, counts 0..4, and distinct public/private interval patterns including wrapped endpoints and inverted intervals. A match-bitmask/lowest-index oracle checks duplicate and absent matches; complete context/packet/table frames are checked per sweep call. Additional controls cover huge-count first matches with prefix-only storage, actual static-const contexts/rule, empty NULL/one-past table pointers, and final interface frames. One strict native caller check, token/preprocessing equality, stable hashes, 31 policy and twelve feature tests pass. No executable C or installed-model changes.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/nat-rule-match-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_nat_rule_match_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_nat_rule_match_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_nat_rule_match_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_nat_rule_match_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
~~~
