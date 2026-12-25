# IGMP source-address lookup

Follow-up to [IGMP_GROUP_MATCH.md](IGMP_GROUP_MATCH.md). [Evidence index](igmp-lookup-results.json), [annotation and registry patch](igmp-lookup-annotations.patch).

The actual `igmpHostFindSrcAddr` loop is registered as `proved` with capacity four: **28/28 independent goals**, **22 Valid context properties**, **36 Valid caller requirements**, **1 Valid From clause**, and **6 Valid controls**.

The contract proves the first matching source index, or -1 when no source matches, without changing storage. It requires a readable list, initialized count within its configured capacity, and initialized addresses only in the active prefix. Every address bit pattern and every count 0..4 is retained. The empty prefix may leave every address unwritten; retransmission counters are never read. Three invariants track bounds, absence of a match and the scanned unequal prefix; the frame and decreasing count-minus-index variant establish safety and termination. The signed loop-index proof is specific to the recorded four-entry configuration; larger capacities are not certified here.

The nine-call context covers every permitted count at separate call sites, arbitrary addresses, empty/absent cases, a final-slot match and first-match priority with duplicates. A prior joined-count call made From compare a variable-sized declared dependency range against the union of possible reads and left it Unknown. Separating count cases validates the same precise contract without dropping any permitted count. Context evidence supplements the independent contract and does not enumerate every allocation.

A separate zero-capacity control proves the constant -1 body at **2/2 goals**, with an explicit no-RTE exception. The first attempt failed on an unrelated generated ipv4AddSrcAddr interface referring to a field absent at capacity zero. Repeating this no-callee target without that unused generated interface unit preserves its source contract and closes the control. Native parsing and byte-identical preprocessing also pass for both configurations. The disabled constant result is not counted as the enabled lookup proof.

No callees, assumed external effects or new axioms are involved. Per-run hashes remain stable and no executable C changed. Other capacities, asynchronous mutation and generic unsupported WP alignment/function-pointer checks remain outside this checkpoint. The previously reproduced router-port shift defect is still unresolved.

Replay from the CycloneTCP root with `python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/igmp-lookup-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp`. Exact dependency/disabled-control commands and hashes are indexed above.
