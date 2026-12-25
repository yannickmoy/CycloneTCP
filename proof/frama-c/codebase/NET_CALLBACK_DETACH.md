# Callback-table removal

[Evidence](net-callback-detach-results.json), [annotation patch](net-callback-detach-annotations.patch).

Independent proofs remain open: **netDetachLinkChangeCallback 56/59**, **netDetachTimerCallback 60/62**. The five residual goals are pointer-value checks. In the link function, pointer_value_2 asks for NULL-or-object provenance of a stored interface, pointer_value_3 reaches unsupported valid_function on a stored callback, and pointer_value_4 asks for stored opaque-parameter object provenance. The timer function has the corresponding callback and parameter obligations (pointer_value_2 and pointer_value_3). The printed diagnostic is retained. No NULL-only restriction, unsafe cast, new axiom or model modification was used to close these obligations. Both targets remain unreviewed in the independent registry.

The contracts describe a full scan that clears every matching entry, not just the first. NULL callbacks can match, including entries otherwise regarded as free. A writable context is required. Each compared field must be initialized only when its short-circuit guard is reached: link entries always read interface, then matching-interface callbacks, then matching-callback parameters; timer entries read callbacks and then matching-callback parameters. Matching fields are initialized to NULL or zero. Unmatched entry fields and unrelated context storage are outside the write frame. Timer counters need not be initialized before clearing. No callback is invoked.

All nine From locations validate in the final caller. Final supplemental caller totals: {"eva_assertions_Unknown": 12, "eva_assertions_Valid": 40}. Both ordinary supplemental caller replays timed out after 120 seconds; the two six-iteration unfolded diagnostics also timed out. No complete caller proof is claimed. These caller results do not replace the five independent obligations.

The first caller used six independent symbolic choices together with conditionally unwritten storage. Eva lost correlations and emitted initialization alarms; its supplemental link replay timed out, and the superseded timer replay was deliberately terminated while retaining its status and hashes. The revised caller separates a rotating fully initialized table from a deterministic partially initialized table, retaining duplicate clearing and unread fields. Native controls cover the full independent per-slot product. Separate six-iteration unfolding diagnostics are retained under unrolled-context; they do not replace the ordinary independent proof and are not counted as complete caller evidence. The first native build rejected a mixed char*/NetContext* conditional; explicit conversions to void* fixed the harness without changing production code.

Native ASan/UBSan checks execute **624816 actual calls** (589824 link, 34992 timer): every per-slot match/mismatch combination, NULL/A/B callback choices, NULL/live/one-past/self-context opaque parameters, NULL/live/one-past interfaces, and four complete-object byte patterns. Expected changes derive from slot-generation modes. Complete context frames and zero callback invocations pass. Two strict native caller checks, token/native-preprocessing equality, stable input hashes, 31 policy tests and twelve feature tests pass. Production C and installed models remain unchanged.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/net-callback-detach-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_net_callback_detach_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_net_callback_detach_dependencies.py --run FRESH --out FRESH_FROM
python3 proof/frama-c/codebase/verify_net_callback_detach_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_net_callback_detach_native_contexts.py --run FRESH --out FRESH_TYPES
~~~
