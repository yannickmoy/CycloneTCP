# Timer-query safety and bounds

[Evidence](timer-query-bounds-results.json), [annotation patch](timer-query-bounds-annotations.patch).

**Actual-body proofs pass:** netTimerExpired closes **16/16** goals and netGetRemainingTime closes **20/20** after inlining the actual pinned clock body with its declaration contract removed. The clock separately closes **2/2** goals. Ordinary modular proofs remain **19/20** and **23/24**, respectively; the residual goals are `typed_netTimerExpired_assert_rte_initialization_2` and `typed_netGetRemainingTime_assert_rte_initialization_2`, both for use of the clock result. Both ordinary registry entries remain unreviewed. Actual-body results are recorded separately.

Caller replays close **15/15** supplemental goals and **105/105** selected properties, with no Dead properties. Both target From locations validate, and the clock's From location validates in both caller profiles. Eva proves eleven of fifteen caller assertions directly; WP closes the remaining four.

The proved guarantees are runtime safety, termination, a pure frame, normalized TRUE/FALSE expiry results, FALSE/zero for stopped timers, TRUE expiry for an active zero-interval timer, and remaining time in 0..interval for an active timer. These are bounded functional guarantees, not an exact deadline theorem for an asynchronously changing volatile clock. The timer only needs readable storage. Its running flag must be initialized; startTime and interval need initialization only while running. The clock is always read, so its initialization requirement applies even to stopped timers. Full signed running flags, including negative values, and all uint32 start/interval values are retained. Read-only timers are allowed.

The first remaining-time From check was Unknown on indirect dependencies. The final clause explicitly lists clock, startTime and interval as both data and control dependencies, matching their use in arithmetic and the branch condition. Direct dependencies already semantically permit control dependencies; this is an equivalent explicit form that resolves the installed From check, not a widened dependency theorem. No input restriction or executable change was added.

The body replay strips only the existing clock declaration's contract, checks token equality, inlines without inline-stmt-contracts, and inspects parsed callers for residual clock calls or statement contracts. Native preprocessing of the original declaration and stripped view is identical. The default no-RTOS clock uses host-OS branches disabled and identity tick conversion; addressable systemTicks avoids an implicit Hoare separation requirement. Installed models are unchanged.

Native ASan/UBSan checks execute **7864322 actual calls** (3932161 per function). Three uint32 tick partitions, five signed flags, equal/before/after/half-range start cases, zero/one/max/full-width intervals, 256 object patterns and static const stopped timers pass exact result checks against a wide uint64 modular-arithmetic oracle. Complete timer/global-tick frame checks pass in the single-threaded native run. Two strict native caller checks, token/native-preprocessing equality, stable hashes, 31 policy tests and twelve feature tests pass. No selected cast, union or implicit memory-model hypothesis warning appears.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/timer-query-bounds-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_timer_query_bounds_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_timer_query_bounds_dependencies.py --run FRESH --out FRESH_FROM
python3 proof/frama-c/codebase/verify_timer_query_bounds_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_timer_query_bounds_native_contexts.py --run FRESH --out FRESH_TYPES
python3 proof/frama-c/codebase/verify_timer_query_bounds_helpers.py --run FRESH --out FRESH_CLOCK
python3 proof/frama-c/codebase/verify_timer_query_bounds_body.py --run FRESH --out FRESH_BODY
~~~

Generated-input bookkeeping and refreshed body/helper/dependency evidence: [clock replay audit](CLOCK_BODY_FREEZE_AUDIT.md).
