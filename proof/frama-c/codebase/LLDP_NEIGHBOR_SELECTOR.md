# LLDP neighbor-table selector

Follow-up to [LLDP_GETTERS.md](LLDP_GETTERS.md). [Evidence index](lldp-neighbor-results.json), [annotation and registry patch](lldp-neighbor-annotations.patch).

`lldpCreateNeighborEntry` is registered as `proved`: **41/41 independent goals**, **34 Valid context properties**, **35 Valid caller requirements**, **2 Valid From clauses**, and **9 Valid control assertions**.

The actual loop returns the first neighbor whose information length is zero, or null when every row is occupied. It performs no writes and does not initialize or reserve the selected row. The count retains its full unsigned type range; the table must cover that count and only its occupancy lengths must be initialized. A returned row is readable; callers that subsequently modify it must additionally establish writability. Empty tables require no initialized table pointer and no row storage. No separation requirement or maximum-three-rows restriction is imposed by the contract.

Three loop invariants express bounds, absence of an earlier selection and the scanned nonempty prefix. The frame and decreasing count-minus-index variant establish loop safety and termination. The seven-call context covers an unwritten/null/one-past pointer with zero count, three arbitrary size_t occupancy lengths, a full table, a last-slot vacancy and first-slot priority. Payload, TTL and unrelated context fields stay unwritten. This bounded context supplements the independent arbitrary-count proof.

No callees, external effect assumptions or new axioms are involved. Both From clauses are Valid. Native preprocessing matches the saved pre-annotation source and inputs stayed frozen during each run. No executable C changed. Other configurations and generic unsupported WP alignment/function-pointer checks remain outside this checkpoint.

Replay from the CycloneTCP root with `python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/lldp-neighbor-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp`.

The registered run is the accepted checkpoint; the initial diagnostic override remains preserved with its original provenance.
