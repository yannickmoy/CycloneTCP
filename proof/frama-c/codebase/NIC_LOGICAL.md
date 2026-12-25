# Logical network-interface traversal

[Evidence](nic-logical-results.json), [annotation patch](nic-logical-annotations.patch).

With VLAN enabled, `nicGetLogicalInterface` remains unproved at **34/44 independent goals**, including **10/15 RTE checks**. Supplemental Eva/WP passes 15/26 goals with 53 Valid, 11 Partially proven and 13 Unknown selected properties. Pointer-value/byte-memory obligations, the memcmp comparison and callers' quantified reachability requirements remain open. The registry flag stays false; no enabled dependency proof is claimed.

The contract describes a bounded parent walk without requiring acyclicity or membership in a contiguous interface pool. It uses the original context's interface count throughout. Readability and initialization are required for the initial context pointer/count, MAC bytes encountered before the bound, and parent fields only when an encountered MAC address is zero. A zero bound skips MAC/parent reads. A nonzero address skips its parent read. The final permitted step may return a node without reading that node. The exact-step inductive relation captures those paths; storage validity remains a separate requirement.

Three loop invariants, a loop frame and a decreasing variant are added. The four bound/variant obligations pass, but dependent successes do not replace the missing comparison and memory obligations. The enabled contract bounds writes to the return value; a precise From relation is still absent. Typed emits structure/byte and union warnings, while Eva cannot evaluate the external memcmp logic well enough to settle all return assertions. No libc model or axiom was changed.

ASan/UBSan pass **3,538,948 enabled calls**. They enumerate all 64 three-node parent graphs, eight zero/nonzero address masks, bounds 0 through 8, three roots and all 256 byte seeds. An independent bytewise traversal oracle checks the result; full context/node byte frames remain unchanged. Additional calls check zero count with unwritten MAC/parent, UINT_MAX with an immediate match or NULL parent, and a final-step return of an unwritten node. The actual function body and exact source-extracted MAC_UNSPECIFIED_ADDR constant are linked; no function is replaced.

A separate **VLAN-disabled** profile proves the identity branch at **2/2 scheduled goals**, validates seven Eva properties and one From clause, and passes 1,280 native calls. Its normalized body is exactly `return interface;`. It accepts NULL, unwritten, one-past and read-only input pointers without dereferencing them. This supplementary result does not prove enabled VLAN traversal. The no-direct-RTE exception is explicit for this pure return branch; extra console bookkeeping goals are not counted.

A negative enabled zero-count control uses the actual body with only its candidate annotations removed, preserving executable tokens. It validates the real return/frame and rejects a false NULL result. The fourteen unreachable loop checks are recorded as Dead, not successes.

The first disabled experiment exposed an empty annotation block. Moving the guard into executable preprocessing then failed the unchanged source-integrity gate before proof. The final annotation-only layout keeps the reflexive reachability case in every configuration and guards only the VLAN-specific predicate/step. Fresh enabled and disabled runs pass parsing and executable-token checks. Native caller types, preprocessing equality, frozen-input checks, 31 policy tests and 15 feature tests pass. No executable source or source-integrity rule changed.

Replay from CycloneTCP into fresh directories, completing the main run before companions:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/nic-logical-selection.json --out FRESH --jobs 2 --prover-jobs 2 --timeout 1 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_nic_logical_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_nic_logical_dependencies.py --run FRESH --out FRESH_DEPS
python3 proof/frama-c/codebase/verify_nic_logical_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_nic_logical_native_contexts.py --run FRESH --out FRESH_TYPES
python3 proof/frama-c/codebase/verify_nic_logical_disabled.py --run FRESH --out FRESH_DISABLED
~~~

The enabled main and supplemental commands remain unproved. An empty set of enabled From clauses is not counted as a dependency proof.
