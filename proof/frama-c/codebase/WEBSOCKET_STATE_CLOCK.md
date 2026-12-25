# WebSocket state, timestamp and substates

[Evidence](websocket-state-clock-results.json), [annotation patch](websocket-state-clock-annotations.patch).

**webSocketChangeState passes 17/17 actual-body goals**, after removing only the clock declaration contract and inlining its pinned implementation. The actual clock separately passes **2/2** goals. Ordinary modular verification remains **20/21**: `typed_webSocketChangeState_ensures_3`, timestamp initialization, remains unresolved. The ordinary registry entry remains unreviewed.

The caller passes **7/7** supplemental goals and **43/43** selected properties, with no selected Dead properties. All four target From locations and the clock's From location validate. Eva proves eleven of thirteen caller assertions; WP closes two.

The contract requires a writable WebSocket and initialized systemTicks. It sets the exact full uint32 main state, initializes state/timestamp, and sets both transmit and receive substates to WS_SUB_STATE_INIT with initialization guarantees. All other fields are preserved. Destination fields and unrelated timeout, buffer-length and endpoint fields can initially be unwritten. The caller retains full uint32 states/ticks and repeat calls. No separation requirement or new clock axiom is added.

The proof uses the actual default no-RTOS clock, host clock branches disabled, identity tick conversion and the established per-target addressable systemTicks setting. It makes no exact volatile-time or concurrent-clock claim. Actual-body replay removes only the clock declaration contract, checks token equality, absence of the inlined callee contract/call, and native preprocessing equality. Generated configurations/interfaces/commands and clock view are included in stable hashes.

Native ASan/UBSan checks execute **786432 actual calls** across three uint32 state partitions, four clock cases and 256 context byte patterns. Exact main state/timestamp, both reset substates and complete context/global-clock frames pass. One strict native caller check, token/preprocessing equality, stable hashes, 31 policy and twelve feature tests pass. No executable C or installed-model changes.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/websocket-state-clock-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_websocket_state_clock_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_websocket_state_clock_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_websocket_state_clock_body.py --run FRESH --out FRESH_BODY
python3 proof/frama-c/codebase/verify_websocket_state_clock_helpers.py --run FRESH --out FRESH_HELPERS
python3 proof/frama-c/codebase/verify_websocket_state_clock_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_websocket_state_clock_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
~~~
