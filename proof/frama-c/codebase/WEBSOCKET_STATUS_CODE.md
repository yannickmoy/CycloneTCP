# WebSocket status-code predicate

[Evidence](websocket-status-code-results.json), [annotation patch](websocket-status-code-annotations.patch).

webSocketCheckStatusCode passes **5/5 independent goals**, including its local-result initialization check, and is registered. Caller replays close **4/4** supplemental goals and **31/31** selected properties, with no Dead properties. Its sole From location validates. Eva proves 21 of 22 caller assertions directly; WP closes the general exact-value assertion.

For every uint16 input, the function returns TRUE exactly for **1000..1003, 1007..1011, and 3000..65535**, and FALSE otherwise. It accepts 5000 and UINT16_MAX; there is no upper-bound check at 4999. This theorem specifies the actual implementation, not protocol compliance. The body calls no helper, accesses no pointed-to storage and modifies no global state. It is a nonconstant predicate with no input restriction or feature-disabled branch.

Native ASan/UBSan controls exhaust all **65536 inputs** and observe **62545 accepted codes**, using a numeric list plus threshold oracle. Formal controls include the full uint16 domain and explicit gap/boundary cases. One strict native caller check, token/native-preprocessing equality, stable hashes, 31 policy tests and twelve feature tests pass. Production C and installed models remain unchanged. No selected cast, union or implicit memory-model hypothesis warning appears.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/websocket-status-code-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_websocket_status_code_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_websocket_status_code_dependencies.py --run FRESH --out FRESH_FROM
python3 proof/frama-c/codebase/verify_websocket_status_code_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_websocket_status_code_native_contexts.py --run FRESH --out FRESH_TYPES
~~~
