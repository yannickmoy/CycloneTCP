# Callback table insertion — independent pointer check unresolved

[Evidence](net-callback-attach-results.json), [annotation patch](net-callback-attach-annotations.patch).

netAttachLinkChangeCallback passes **35/36** independent goals and netAttachTimerCallback **40/41**. Both remain unregistered. Each has one open goal, `typed_FUNCTION_assert_rte_pointer_value_2`, generated when a stored callback is compared with NULL. Frama-C 33 reports `valid_function not yet implemented` and degenerates this check. No NULL-only restriction, suppressed pointer guard, assumed callback effect or installed-model change is used.

Actual caller replays close **46/46 supplemental goals and 137/137 selected properties**, with no Dead properties. All nine From clauses validate. Eva proves 25 of 26 caller assertions; WP closes the remaining 1. These results are specific to callers using NULL or two actual callback addresses and do not close the independent validity gap.

Insertion selects the first NULL callback in the default six-slot table. A full table returns ERROR_OUT_OF_RESOURCES without writes. Success writes exactly the selected fields, initializes them, and returns NO_ERROR. Link insertion stores interface, callback and parameter. Timer insertion stores zero timerValue, the full uint32 period, callback and parameter. NULL callbacks are accepted: the slot remains free, so a later insertion reuses it. No callback is invoked.

Only callbacks up to the first free slot must be initialized; free payloads and later callbacks may remain unwritten. The context must be readable, and only the selected entry must be writable. Opaque arguments are stored without dereferencing their pointees; NULL, live, one-past and context-self parameters are covered. Exact set-comprehension frames select the first free entry. Four loop invariants and two variants prove prefix search, bounds and termination. Cyclic headers point to source contracts imported after complete type definitions.

The first test caller used a mixed char-pointer/NetContext-pointer conditional that failed strict native type checking and produced a Typed cast warning. Separate assignments fixed native typing, but Typed still merged the different pointed-to types incompatibly. The final formal caller uses NULL/live/one-past character pointers; native tests retain the context-self parameter. The universal contracts are unchanged by this caller refinement. Unnecessary object-pointer preconditions on copied arguments were removed; all functional target goals still pass. The final caller has neither incompatible-cast nor void-object warnings. Production C is unchanged.

Native ASan/UBSan checks execute **184320 actual calls**: 61440 link and 122880 timer insertions. Every occupancy mask is tested with three callback choices, five opaque parameters, four interface choices or eight timer boundaries, and sixteen object patterns. Reverse scanning determines the expected first free slot. Entire contexts and pointees are compared, and invocation counters remain zero. These finite checks supplement the formal proofs; they do not discharge the model gap. Two strict native caller checks, token/native-preprocessing equality, stable hashes, 31 policy tests and twelve feature tests pass.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/net-callback-attach-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_net_callback_attach_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_net_callback_attach_dependencies.py --run FRESH --out FRESH_FROM
python3 proof/frama-c/codebase/verify_net_callback_attach_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_net_callback_attach_native_contexts.py --run FRESH --out FRESH_TYPES
~~~
