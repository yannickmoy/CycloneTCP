# IPv4 multicast-filter lookup

Follow-up to [IPV4_SOURCE_COMPARE.md](IPV4_SOURCE_COMPARE.md). [Evidence index](ipv4-filter-lookup-results.json), [annotation and registry patch](ipv4-filter-lookup-annotations.patch).

The actual `ipv4FindMulticastFilterEntry` body is registered as `proved` with the four-entry table: **26/26 independent goals**, **20 Valid context properties**, **10 Valid caller requirements**, **1 Valid From clause**, and **7 Valid controls**.

The function returns the first matching row or NULL when no address matches, without changing storage. Only readable interface storage and initialized table addresses are required. Every address bit pattern, including zero and duplicates, is allowed. A nonnull result is guaranteed readable with an initialized matching address; writable returned storage is not promised for a merely readable input. Three invariants track bounds, no selection and the scanned unequal prefix; the frame and decreasing variant establish safety and termination.

The five-call context uses arbitrary addresses and search values, then explicit absent, last-slot, first-duplicate and zero-address cases. Reference counts, source-list counts and the interface's network-context pointer remain unwritten. The function does not validate the multicast address class or skip a zero-address row. The dependency clause conservatively includes address data as well as control inputs.

Native preprocessing equals the saved pre-annotation source, input hashes stayed frozen, and no executable C changed. There are no callees, assumed effects or new axioms. The recorded profile enables IPv4 and uses its default four filter entries; other capacities/configurations, asynchronous mutation and generic unsupported WP guards are excluded. Historical proofs for other functions in the source are not recertified. The source-list duplicate comparison limitation and IGMP router-port shift defect remain open.

Replay from the CycloneTCP root with `python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/ipv4-filter-lookup-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp`. Exact dependency commands and hashes are indexed above.
