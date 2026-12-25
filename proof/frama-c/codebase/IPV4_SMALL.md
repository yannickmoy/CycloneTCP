# IPv4 source lookup and filter deletion

Follow-up to [LLDP_PORT_SETTERS.md](LLDP_PORT_SETTERS.md). [Evidence index](ipv4-small-results.json), [annotation and registry patch](ipv4-small-annotations.patch).

Both actual bodies are registered as `proved`:

| Function | Independent goals | Context properties | Caller requirements | From clauses | Controls |
|---|---:|---:|---:|---:|---:|
| ipv4FindSrcAddr | 28/28 | 22 Valid | 36 Valid | 1 Valid | 6 Valid |
| ipv4DeleteMulticastFilterEntry | 4/4 | 6 Valid | 2 Valid | 1 Valid | 5 Valid |

Lookup returns the first matching index or -1 without changing storage. Only the count and active source prefix must be initialized. The existing capacity-four configuration retains every count 0..4 and every address representation; empty lists permit unwritten addresses. Bounds, scanned-prefix and no-match invariants establish the functional result, safety and termination. Count-partitioned calls validate the precise From range, and explicit controls cover absent, final and duplicate-first matches. The signed index proof is specific to capacity four; other nonzero capacities are not certified here.

Deletion writes only the unspecified address and initializes it; the old address and other fields may be unwritten. Its two-call context covers an unwritten address, arbitrary address/reference-count values and preservation of the reference count. Eva alone leaves that relational preservation assertion Unknown; a separate saved-context WP check proves its single goal. All five controls are then Valid.

A zero-capacity lookup control proves its constant -1 body at **2/2 goals**, with an explicit no-RTE exception. The original source translation fails because unrelated preexisting multicast annotations refer to the absent sources array. A temporary analysis view removes only non-target ACSL comments and the unused generated interface unit. It retains the target contract and all executable C; token and native-preprocessing comparisons against both current and saved originals pass. This scoped no-callee control does not claim that the original annotated whole translation unit supports capacity zero.

No new axioms, modeled effects or callees are involved. Per-run hashes remain stable and no executable C changed. Other capacities, asynchronous mutation and generic unsupported WP guards are excluded. The IGMP router-port shift defect remains open. Historical results for other functions in this unit are not recertified by this checkpoint.

Replay from the CycloneTCP root with `python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/ipv4-small-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp`. Exact dependency/control commands, the temporary disabled view and hashes are indexed above.
