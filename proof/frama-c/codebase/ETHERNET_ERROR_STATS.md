# Enabled Ethernet error statistics

`ethUpdateErrorStats` is reviewed with **29/29 independent goals**, including **9 runtime checks**. The production runner passes47/47; switch splitting accounts for the different count, and both runs cover the same21underlying properties. Executable C is unchanged.

The contract proves the exact five-error-code mapping, selected-counter-only writes, initialization and32-bit modular increments. It retains the full signed error domain and full counter range. Only the selected counter must be valid and initialized; ignored errors allow NULL or read-only interfaces.

The original automatic profile disabled interface statistics, leaving empty updates. That zero-goal diagnostic is retained and rejected as evidence for enabled counters. The runner now explicitly enables `NET_IF_STATS_SUPPORT` for `core/ethernet_misc.c`; native preprocessing and proof runs use the same profile. Earlier results retain their original hashes and are not implicitly recertified.

The full symbolic caller passes21/21 goals:80Valid properties, eight assertions, three dependencies and36call preconditions, plus one deliberately false assertion. The final canonical caller has23Valid target properties, all36call preconditions and eight assertions Valid. It uses a negative ignored-error interval and near-wrap counter values. An earlier canonical run reported `context_proved` despite six unknown call preconditions; that raw result remains archived.

**655,368 native calls** pass ASan/UBSan, including every recognized error, full-width counter/error samples, wraparound, partially initialized interfaces, NULL and read-only ignored inputs, and whole-object frames. Five strict callers, four rejected false postconditions, parsed-body/preprocessing audits and31policy/15feature tests pass.

[Evidence](ethernet-error-stats-results.json); [patch](ethernet-error-stats-proof.patch).

Replay:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/ethernet-error-stats-selection.json --out FRESH_MAIN --jobs 2 --prover-jobs 2 --timeout 1 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_ethernet_error_stats.py --run proof/frama-c/codebase/out-ethernet-error-stats-enabled-baseline --baseline-tree proof/frama-c/codebase/out-ethernet-error-stats-next/before --out FRESH_SYMBOLIC
python3 proof/frama-c/codebase/verify_ethernet_error_stats_native.py --run proof/frama-c/codebase/out-ethernet-error-stats-enabled-baseline --out FRESH_NATIVE
~~~
