# IGMP retransmission-counter decrement

Follow-up to [IGMP_SOURCE_REMOVE.md](IGMP_SOURCE_REMOVE.md). [Evidence index](igmp-decrement-results.json), [annotation patch](igmp-decrement-annotations.patch), [combined replay](verify_igmp_decrement_context.py).

`igmpHostDecGroupRetransmitCounters` is registered as proved with **132/132 independent goals**, **91 Valid combined target properties**, **56 Valid caller requirements**, **eight Valid removal-helper call requirements**, and **38 Valid controls**. From validates five target clauses and two helper clauses. The strengthened actual removal helper is freshly proved at **73/73 independent goals**; these are closure checks, not another newly proved function.

When the group retransmission counter is positive, only that counter changes, decreasing by one. Both source-list counts and all other fields may remain unwritten. When the group counter is zero, the two list counts must be initialized and within capacity four, and active address/counter records must be initialized. The routine processes the ALLOW and BLOCK lists backwards, decrements positive source counters and invokes first-match removal for zero counters. The contract proves runtime safety, termination, bounded write frames, nonincreasing list counts and initialization of the remaining active records. It does not claim an exact filtering rule for lists containing duplicate addresses.

The initial independent attempt proves 130/132 goals. Both failures concern preservation of list-count initialization across the removal-helper call. The helper's existing count-value postcondition does not express initialization in WP's model. Adding the explicit, independently proved postcondition `ensures \initialized(&list->numSources);` closes both caller obligations. No input requirement is strengthened, and no executable C is changed.

Each backward loop has an index bound, nonincreasing count bound, count/row initialization invariants, a frame fixed to the entry count, and variant `i+1`. The empty-list conversion of unsigned zero minus one to signed minus one is analyzed under the x86_64 machine model. Other integer models are not certified by this result.

The contexts include every positive group-counter value with list metadata unwritten, then both lists at each count 0..4 with distinct addresses and counters 0, 1, 2 and UINT_MAX. Controls check removal, paired address/counter movement, decrements, untouched inactive tails and unrelated fields. A duplicate-address case deliberately follows the implementation's first-match removal: the two rows with counters 2 and 1 are both removed. This is coverage of the actual algorithm, not a proof that duplicate lists implement a mathematical counter filter.

The versioned driver generates required RTE/initialization checks for both actual bodies before Eva, then runs From and WP with the existing Memory strategy in the same process. It closes 45/45 supplemental goals and checks all 255 selected target/helper/wrapper properties as Valid, including the control relating an arbitrary positive counter to its decremented result. There are no assumed helper effects, new axioms or changed library models. The raw ordinary target-only replay and all earlier diagnostics remain indexed.

The zero-source-capacity branch passes **11/11 independent goals**, with ordinary RTE coverage. Its temporary view retains the target contract and all executable C, omitting unrelated annotations and an unused interface unit; no callee is reached in that branch. Native preprocessing, view token comparisons and stable input hashes pass. The 29 policy tests and nine feature tests pass. Other capacities, asynchronous mutation and generic unsupported WP guards remain outside this result. Earlier checkpoints are historical and are not recertified by the helper's new postcondition.

Replay from the CycloneTCP root:

```sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/igmp-decrement-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_igmp_decrement_context.py --run FRESH --out FRESH_CONTEXT
```

Exact helper, dependency and disabled-profile commands are indexed above.
