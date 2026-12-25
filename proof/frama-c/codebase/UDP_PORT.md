# UDP port lookup

[Evidence](udp-port-results.json), [annotation patch](udp-port-annotations.patch), [caller replay](verify_udp_port_context.py), [native checks](verify_udp_port_native.py).

udpIsPortInUse closes **52/53 independent WP goals** and remains unregistered. The sole open goal is `typed_udpIsPortInUse_assert_rte_pointer_value_3`, generated for comparing a stored function pointer with NULL. Frama-C 33 reports `valid_function not yet implemented` and degenerates that goal to requiring a NULL callback. No NULL-only precondition, removed pointer check, assumed callback effect or installed-model change was used to close it.

The contract states the exact Boolean result: a UDP socket or non-NULL receive callback has the queried port. It requires a readable network context, initialized socket types and callback pointers, and initialized port fields only for active entries. Other metadata and inactive ports may be unwritten. It writes no memory and terminates. The two fixed-capacity loops have bounds, Boolean, initialization and scanned-prefix invariants. The declaration contract is omitted because core/udp.h is included before NetContext is complete; generated interfaces carry the definition contract. There are five requirements, two postconditions, one From statement, eight invariants, two loop frames and two variants.

The final constructed caller closes **15/15 supplemental goals and all 494 selected properties**, with no Dead selected property. All 365 call preconditions are Valid. From validates its one dependency clause. Eva proves 78 of 80 caller assertions directly and WP closes the two sentinel assertions. Compatible callback addresses are stored and compared but never invoked; no bodyless callback effect is assumed. The context uses the recorded capacities of 16 sockets and 20 callbacks, checked explicitly by preprocessing.

Caller coverage is deliberately explicit: full uint16 queries against empty tables preserve unwritten port fields; subsequent active-entry tests initialize all port fields, check a full uint16 matching port at each table position, and check a stored-port-53/query-54 miss at each position. Unrelated metadata remains unwritten. This caller theorem does not cover every heap admitted by the independent contract.

Earlier symbolic-miss and partially initialized active-table runs lost reachability. They are retained, not counted as successes. A short symbolic control returned only a hit abstractly and made the miss assertion Invalid or unreachable; disabling memoization and initializing all ports did not resolve that symbolic case. Removing the selected function annotations in a diagnostic view retained both abstract outcomes, with Unknown caller assertions. The attempted cvalue option was reported as `@default,cvalue`, so it is not evidence that all auxiliary domains were disabled. A constant miss with initialized ports retained the intended paths; that combination was adopted for the final caller. These probes identify an analysis/annotation interaction, not a proved defect in the C lookup or a general tool-unsoundness claim.

**328,835 native calls pass under ASan/UBSan**, including every uint16 query port with empty tables, cyclic socket and callback hit positions, next-port misses including wraparound, sixteen boundary ports at every one of the 36 table positions, duplicate hits, and an inactive UINT32_MAX socket type. Every call preserves the complete 20,432-byte network context and invokes no callback. Native tests use initialized object patterns; formal empty-table controls separately cover unwritten inactive ports. Native evidence uses the same final production C/header hashes and is not an exhaustive proof of all table combinations.

Production token checks, native preprocessing equivalence, strict caller type checks, stable input hashes, 30 policy tests and nine feature tests pass. No incompatible-storage-cast, union or implicit-separation warning occurs. The unsupported function-pointer predicate remains visible in the independent result. The ordinary fourth run follows a header parse failure, an initial lost-path run, and a constant-miss-only refinement that still lost paths. Existing proofs of other functions remain historical and source-bound.

Replay from the CycloneTCP root into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/udp-port-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_udp_port_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_udp_port_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_udp_port_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXT
python3 proof/frama-c/codebase/verify_udp_port_native.py --run FRESH --out FRESH_NATIVE
~~~
