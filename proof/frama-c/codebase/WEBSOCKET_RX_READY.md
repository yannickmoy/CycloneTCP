# WebSocket receive-readiness

[Evidence](websocket-rx-ready-results.json), [annotation patch](websocket-rx-ready-annotations.patch).

**webSocketIsRxReady passes 25/25 independent goals, including seven runtime obligations.** The actual SDK tlsIsRxReady body passes all eleven independent goals, including three runtime obligations. Caller replay passes nine supplemental goals and all 62 selected properties. All four wrapper/helper From clauses validate. The independent wrapper/helper proofs have no selected cast, union, implicit-separation or flexible-array warning. **Combined caller acceptance remains false:** creating the actual read-only TLS aggregate triggers a Typed union-model warning in the harness, despite all selected properties passing. The entry also has no assigns contract; it is not called by either selected function.

Scope is the project's **WebSocket TLS-enabled, DTLS-disabled profile**. Readiness is exactly FALSE for a NULL TLS pointer, otherwise TRUE iff rxBufferLen is nonzero. Full size_t counts are permitted. There are no writes, buffer accesses, cryptographic operations or transport calls. The wrapper requires a readable initialized tlsContext pointer and, when non-NULL, an object pointer with readable initialized rxBufferLen. The rest of both contexts may be uninitialized, and read-only contexts are supported. A NULL WebSocket handle is outside this contract; the actual TLS helper itself accepts NULL. Other feature profiles, including DTLS, remain open.

The initial replay reached 24/25 goals: Typed could not derive validity of the loaded TLS object pointer from field readability alone. An explicit guarded object-pointer requirement was added and propagated to callers; this is a caller obligation, not a proved property of arbitrary pointer bits. From also required explicit indirect dependencies on the same count fields already named directly. No additional read region was introduced. A Qed-only printed diagnostic preserves the original pointer obligation. All affected runs were repeated afterward.

Twelve caller assertions check NULL TLS, empty and arbitrary counts, exact results, input preservation, unrelated uninitialized fields, actual read-only contexts and direct helper NULL input. Eva proves ten directly; WP proves the remaining two. The actual SDK source is included without modifying or substituting its implementation. The new proof-local helper declaration is checked against that body, including NULL behavior and both dependency clauses.

ASan/UBSan tests pass **196867 WebSocket calls and 196609 direct helper calls**. They exercise all low16 counts at three size_t high patterns, including zero and SIZE_MAX; compare complete context frames; check 256 uniform WebSocket byte patterns with NULL TLS; and include minimally initialized and actual read-only contexts. This finite enumeration is separate from the universal contract proof.

Executable-token/preprocessing comparisons, frozen hashes, one strict native caller check, 31 policy tests and twelve feature tests pass. Installed models and executable C remain unchanged. The registered replay uses the same production sources, helper model, SDK and generated configuration as the second companion batch, with only review flags changed.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/websocket-rx-ready-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_websocket_rx_ready_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_websocket_rx_ready_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_websocket_rx_ready_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_websocket_rx_ready_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
python3 proof/frama-c/codebase/verify_websocket_rx_ready_helpers.py --run FRESH --out FRESH_HELPERS
~~~
