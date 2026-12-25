# IGMP group selectors

Follow-up to [MULTICAST_DECODERS.md](MULTICAST_DECODERS.md). [Evidence index](igmp-selectors-results.json), [annotation patch](igmp-selectors-annotations.patch), [caller replay](verify_igmp_selector_callers.py).

All three actual functions pass **137/137 independent WP goals**, with **123 Valid combined body properties**, **159 Valid caller requirements**, **five Valid From clauses**, and **34 Valid controls**.

| Function | Independent goals | Combined body | Caller requirements | Controls |
| --- | ---: | ---: | ---: | ---: |
| `igmpHostFindGroup` | 31/31 | 25 Valid | 15 Valid | 6 Valid |
| `igmpRouterFindGroup` | 49/49 | 44 Valid | 60 Valid | 12 Valid |
| `igmpSnoopingFindGroup` | 57/57 | 54 Valid | 84 Valid | 16 Valid |

Each returns the first active entry with exactly the requested address, or NULL if none exists. Snooping also requires the exact port. Address zero is an ordinary exact address, unlike the wildcard behavior of `igmpHostMatchGroup`. The postconditions establish readable returned storage and initialized selected fields, not writable storage. There are no writes or callees and no separation requirements.

The host uses the configured four-row array. Router and snooping contracts retain every unsigned table count, with a readable full array for positive counts. Zero count requires no initialized group pointer and accepts unwritten, NULL and one-past pointers. Only states must be initialized throughout the table; addresses are needed for active rows, and snooping ports only for active rows whose address matches. Unrelated metadata remains unwritten. All state representations and requested address/port values remain allowed. Bounds, an unselected-pointer invariant, scanned-prefix exclusion and a decreasing variant prove the loops without narrowing dynamic counts.

Actual-body contexts cover arbitrary data in four host rows and one/two/three dynamic rows, three empty-pointer cases, inactive entries with unwritten addresses, last-row and first-duplicate matches, exact zero address, port mismatch and nonmatching addresses with unwritten ports. They establish bounded context coverage only; the independent contracts provide the arbitrary-count result.

Eva alone cannot establish 14 universally quantified conditional-initialization requirements at particular caller sites. The versioned saved-state replay closes all **14/14 supplemental goals**, yielding the 159 Valid caller requirements above. It selects caller requirements and assertions explicitly. An earlier unfiltered wrapper replay also asked for harness termination; eleven loop-termination goals remain unresolved there because the finite test loops have no WP variants. That diagnostic is retained, and wrapper termination is not claimed. Production termination is included in each independent proof. All positive control assertions are already Valid in Eva, including the deliberately unwritten irrelevant fields. No assertions, helpers or missing caller requirements are assumed to close the selected checks.

From validates the declared dependencies separately. Native preprocessing matches the saved pre-annotation sources and every accepted run retains stable input hashes. No executable C changed. The 29 policy tests and nine feature tests pass. The profile enables the relevant IPv4/IGMP bodies under x86_64; disabled features, other capacities/machine models and generic unsupported WP guards are outside this result. Earlier proofs are historical, source-bound results and are not recertified by this batch.

Replay from the CycloneTCP root:

```sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/igmp-selectors-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_igmp_selector_callers.py --run FRESH --out FRESH_CALLERS
```

Exact dependency and diagnostic commands are indexed in the evidence record.
