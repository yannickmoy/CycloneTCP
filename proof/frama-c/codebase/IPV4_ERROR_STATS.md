# IPv4 paired error statistics

`ipv4UpdateErrorStats` now has a refined contract proved **90/90 independently**, including **36 runtime checks**. The production runner passes138/138 with the same underlying properties; its switch splitting explains the count. Executable C is unchanged. The previous separated-object contract already passed44/44.

The new contract permits ignored errors with NULL/read-only interfaces and requires only the selected fields to be initialized. It proves exact32-bit modular increments and precise frames. Active calls require either **separate interface/context objects or identical addresses for the selected counters**. Separate counters increment once each; shared counters increment twice. Arbitrary overlap is excluded.

An unrestricted candidate also reached90/90, but is **rejected**. WP accepted a pointer-preservation postcondition contradicted by a native GCC union-overlay diagnostic in which the counter store changes the stored context pointer's bytes. This is a model/fixture compatibility limitation, not a production defect or a claim about all ISO C implementations. A native control confirms that fixture violates the revised overlap requirement. No installed model was changed.

The full-width separate-object caller passes6/6, with170Valid properties, seven assertions, eight dependencies and75call preconditions, plus one deliberately false assertion. The shared-counter caller passes12/12 with155Valid properties, nine assertions and60call preconditions; its union-model warnings remain visible, so it is supplemental evidence. The final canonical caller has61Valid target properties,75valid preconditions and seven valid assertions.

**851,972 native calls** pass ASan/UBSan, including262,144 shared-counter fixtures, wraparound, partially initialized fields, NULL/read-only ignored inputs and whole-object frames. Seven strict callers, five rejected false postconditions, a rejected wrong-one-increment postcondition, body audits and31policy/15feature tests pass. Failed annotation/control drafts remain archived.

[Evidence](ipv4-error-stats-results.json); [patch](ipv4-error-stats-proof.patch).

Replay the reviewed scope:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/ipv4-error-stats-selection.json --out FRESH_MAIN --jobs 2 --prover-jobs 2 --timeout 1 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_ipv4_error_stats.py --run proof/frama-c/codebase/out-ipv4-error-stats-baseline --baseline-tree proof/frama-c/codebase/out-ipv4-error-stats-next/before --scope separate-or-counter --context separate --out FRESH_SEPARATE
python3 proof/frama-c/codebase/verify_ipv4_error_stats.py --run proof/frama-c/codebase/out-ipv4-error-stats-baseline --baseline-tree proof/frama-c/codebase/out-ipv4-error-stats-next/before --scope separate-or-counter --context alias --out FRESH_ALIAS
python3 proof/frama-c/codebase/verify_ipv4_error_stats_native.py --run proof/frama-c/codebase/out-ipv4-error-stats-baseline --out FRESH_NATIVE
~~~

The replay option `--scope unrestricted` is retained only to reproduce the rejected diagnostic; green goals in that mode are not accepted evidence for arbitrary overlap.
