# MLD source lookup: independent proof complete, caller validation open

Follow-up to [IGMP_SOURCE_DECREMENT.md](IGMP_SOURCE_DECREMENT.md). [Evidence index](mld-lookup-results.json), [annotation patch](mld-lookup-annotations.patch).

`mldNodeFindSrcAddr` passes **52/52 independent WP goals** under the existing local string model, with **27 Valid target properties** in the ordinary combined replay and **four Valid requirements on `memcmp`**. From validates both dependency clauses. The full caller context still has **124 Valid and 14 Unknown target requirements**, and **13 Valid and 15 Unknown controls**. The target remains `reviewed: false` in the registry and is not counted as a completed independent-and-context checkpoint.

The contract permits count 0..4, arbitrary initialized active IPv6 address bytes and all search-address bytes. Retransmission counters and the inactive tail need not be initialized. A zero count returns -1 without accessing the search pointer, including NULL and one-past pointers. Positive counts require readable initialized search storage. Aliases with stored addresses are allowed; there is no separation requirement. The function returns the first matching index or -1 and modifies no storage.

Exact nonmatching prefixes are expressed using the installed `memcmp` logic function; its existing zero-equivalence axiom identifies this with a difference in the 16 character bytes. A returned match additionally guarantees equality of all 16 character bytes. An explicit, proved instance of that existing axiom exposes the comparison equivalence at each iteration. No new axiom or reduced input domain is introduced. Character-byte comparison is equivalent to unsigned-byte equality for the modeled address representation.

The first unsigned-byte formulation proves 48/51 goals. Switching the equivalent byte view to character loads closes the matching postcondition (49/51). Adding the proved axiom instance gives 50/52 but does not close the negative existential formulas. Expressing those equivalent nonmatch predicates directly with the library logic function closes 52/52. Bounds, the initial -1 result, the scanned prefix, a frame and a decreasing variant are all verified. The failed formulations and printed goals remain indexed.

The result assumes the project-local `string-no-non-escaping` model and Frama-C's generated `memcmp` termination/exit clauses. It does not verify the deployed libc implementation or the omitted danglingness requirements from the stock model. Eva has no installed `memcmp` builtin here and uses its specification; it cannot evaluate the logic function's exact result. These library and model limits are separate from verification of the lookup body.

The context covers empty-list pointer cases, arbitrary bytes at full count, every count/position on distinct byte patterns, aliases to stored addresses, duplicate first-match selection and first-byte mismatch. Fixed initialization loops were expanded without removing byte values or cases. Even with explicit writes, quantified initialization requirements and matching-result controls remain unresolved in wrapper WP. The large wrapper runs hit their 120-second wall limit; incomplete schedules are not accepted as proofs. A same-process Memory-strategy replay also times out. Isolated cases, freshly stored counts and the standard nondeterministic byte-range initializer were investigated separately and remain diagnostic; their exact outcomes are indexed. They do not replace the original caller obligations.

The attempted negative alias control is inconclusive: its true matching assertion also remains unproved. Its rejected/unknown false assertion therefore is not accepted as a successful negative control. No unresolved caller fact or control is silently promoted to Valid.

A separate zero-capacity constant-return branch passes **2/2 goals**, with an explicit no-RTE exception. Its temporary view preserves executable C and the target contract but removes unrelated annotations and an unused interface unit. Native preprocessing, view token comparisons and accepted-run input freezes pass. The 29 policy tests and nine feature tests pass. This does not certify the whole annotated translation unit at zero capacity. The enabled proof uses Bytes on x86_64; other capacities/machine models, generic unsupported WP guards and unreviewed library behavior are outside the claim. Earlier checkpoints are historical and are not recertified.

Replay the primary attempt from the CycloneTCP root:

```sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/mld-lookup-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
```

Exact dependency, diagnostic and control commands are indexed above.
