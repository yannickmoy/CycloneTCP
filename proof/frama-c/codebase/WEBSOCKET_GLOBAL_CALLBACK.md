# WebSocket global callback setter

[Evidence](websocket-global-callback-results.json), [annotation patch](websocket-global-callback-annotations.patch).

webSocketRegisterRandCallback passes **12/12 independent goals** under **Typed+raw** and is registered. Caller replays close **4/4** supplemental goals and **22/22** selected properties, with no Dead properties. All three From locations and all six caller assertions validate.

NULL input returns ERROR_INVALID_PARAMETER and preserves the previous global callback. Non-NULL input returns NO_ERROR, copies the exact pointer into webSockRandCallback and initializes that storage. No input object is dereferenced and no callback is invoked. There are no callback-effect assumptions or new preconditions. This result proves registration behavior, not the behavior or suitability of a callback later invoked elsewhere.

The default Typed run closed all goals but emitted an implicit requirement separating the callback address from its global storage. It was not accepted. A focused Typed+raw replay retained all twelve goals and removed that hypothesis; the complete target and caller runs then passed with the same setting. This uses the installed Typed model without its logic-variable optimization. It introduces no unsafe cast option, modified model or assumed separation clause.

The first report was also rejected for missing RTE coverage. A scoped no-direct-RTE exception is reviewed here: the body only compares/copies a function-pointer parameter, assigns a declared global object and returns constants. It has no input-pointer dereference, arithmetic, allocation or indirect call that would generate an RTE guard. Twelve nonempty value, initialization, behavior and frame goals remain; this is not an empty or constant-return function.

Native ASan/UBSan checks execute **2304 actual calls** across three old and new callback choices (NULL and two real functions) and 256 global socket-table byte patterns. Exact callback/return values and complete socket-table frames pass, and the callback invocation counter stays zero. One strict native caller check, token/native-preprocessing equality, stable input hashes, 31 policy tests and twelve feature tests pass. First-run native/dependency evidence remains source-identical; only proof configuration changed afterward. Production C and installed models are unchanged.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/websocket-global-callback-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_websocket_global_callback_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_websocket_global_callback_dependencies.py --run FRESH --out FRESH_FROM
python3 proof/frama-c/codebase/verify_websocket_global_callback_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_websocket_global_callback_native_contexts.py --run FRESH --out FRESH_TYPES
~~~
