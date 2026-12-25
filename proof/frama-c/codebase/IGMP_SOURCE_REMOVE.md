# IGMP source-address removal

Follow-up to [IGMP_SOURCE_ADD.md](IGMP_SOURCE_ADD.md). [Evidence index](igmp-remove-results.json), [annotation patch](igmp-remove-annotations.patch), [combined replay](verify_igmp_remove_context.py).

The actual `igmpHostRemoveSrcAddr` body is registered as proved with capacity four: **72/72 independent goals**, **47 Valid combined body properties**, **84 Valid caller requirements**, **two Valid From clauses**, and **77 Valid controls**.

The contract permits arbitrary source addresses, retransmission counters and duplicates. It requires a valid list, an initialized count within capacity, and fully initialized active records. Unlike insertion, this function copies whole address/counter records; partially initialized active records are outside this contract. The inactive tail need not be initialized. If the requested address is absent, storage is unchanged. Otherwise the first matching entry is removed, the count decreases by one, the preceding records are preserved, and later active records shift left in order. Each address retains its associated retransmission counter. The new active prefix remains initialized, and the old final slot retains its original contents. No separation or uniqueness assumption is imposed.

Thirteen invariants describe the count, initialized storage, untouched search prefix and the shifting loop's moved/unmoved regions. Both loops have decreasing variants. The frames distinguish absent/removal behaviors and freeze the affected range to the entry count. Complete-record equality expresses preservation of both fields. No executable C is changed.

The 21-call context covers every count 0..4 and removal position on ascending address prefixes with distinct counters, all absent addresses via zero/high ranges, an explicit first-duplicate case, paired address/counter results, the old final slot and unwritten inactive tails. Arbitrary arrays remain covered by the independent contract. From and all concrete assertions are already Valid in the separate dependency run.

The initial saved-Eva replay leaves one exact-shift postcondition unresolved, although its independent proof passes. An attempted Memory strategy in a loaded state reports that the strategy is undefined; that diagnostic is retained and not accepted as a completed proof. The versioned driver therefore runs Eva, From and WP in one process, using the existing Memory strategy (built-in validity/filter tactics and SMT). It closes **21/21 supplemental goals**, with all **219 selected body/caller/control properties Valid**. The first-match postcondition closes with Z3 in that run. No new axiom, lemma or restricted input domain is added, and the raw ordinary replay remains visible.

A zero-capacity no-op control proves **1/1 goal** with an explicit no-RTE exception. Its temporary no-callee view retains the target contract and all executable C, omitting only unrelated annotations and unused interfaces. Token/native comparisons and input freezes pass. This does not certify the original annotated whole translation unit at zero capacity. Other capacities, asynchronous mutation and generic unsupported WP guards remain excluded. There are no callees or assumed effects. Other functions' historical proofs are not recertified.

Replay from the CycloneTCP root:

```sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/igmp-remove-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_igmp_remove_context.py --run FRESH --out FRESH_CONTEXT
```

Exact dependency/control commands, diagnostics and hashes are indexed above.
