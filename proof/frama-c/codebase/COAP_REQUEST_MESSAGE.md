# CoAP request-message getter: proof remains open

[Evidence](coap-request-message-results.json), [annotation patch](coap-request-message-annotations.patch), [actual-body replay](verify_coap_request_message_body.py), [native controls](verify_coap_request_message_native.py).

`coapClientGetRequestMessage` reaches **137/138 independent actual-body WP goals**. The unresolved goal is `typed_coapClientGetRequestMessage_assert_rte_pointer_value_7`, at the state helper's comparison of `request->callback` with NULL. WP reports `\valid_function` as unimplemented and classifies this goal as degenerated. It is not accepted as proved. The ordinary modular attempt also remains open because the general state-change helper has no verified effect contract.

The getter accepts INIT, OBSERVE, DONE, RESET, TIMEOUT and CANCELED states, changes state to INIT and returns the request's message address. Other unsigned 32-bit states return NULL without writes. The contract requires readable request/parent storage and initialized parent pointer/state. Only an accessible request requires writable state and an initialized callback pointer. Message bytes, length, callback parameter and timeout may remain unwritten. No request/parent separation is required. NULL request is not supported by the actual body.

The actual helper is inlined at its constant INIT argument, using an annotation-only view that removes its old unresolved candidate contracts from declaration and definition. It has no removed preconditions. Parsed output confirms no helper call or assumed helper statement contract remains; native preprocessing and C tokens match. The full helper body is retained. The INIT transition neither signals an event nor invokes a callback, although it compares the callback pointer. Its general callback/event paths remain unproved. Warnings about missing callback targets and unsupported function-pointer checks are retained, not waived.

The complete same-process caller replay passes **46/46 scheduled WP goals** and all **18 controls**, including arbitrary states, NULL/live compatible callbacks, busy requests with unwritten callbacks, parent-embedded requests and unwritten message/parameter storage. Its selected property table has **109 Valid, three Unknown From clauses and 25 Dead rows**. Dead rows belong to paths excluded by the constant INIT transition and are not positive proof evidence. The three dependency clauses are still unresolved after merged caller states; this is not a complete contextual certificate. An explicit busy-state preservation postcondition exposes the unchanged-state frame to the caller; it does not restrict inputs.

Native GCC/UBSan checks of the actual getter, helper and pinned no-RTOS backend pass **48 combinations** of twelve states, NULL/non-NULL callbacks and standalone/embedded storage; callbacks are invoked zero times. These finite controls do not replace the missing universal obligation. The native caller type check passes. The two actual empty mutex helpers pass 2/2 closure goals; they are not new meaningful function successes.

All recorded final inputs remained unchanged. The production change is annotation-only. The 29 policy tests and nine feature tests pass. The registry remains unreviewed and the queue records the explicit model/dependency blocker. Earlier diagnostics are preserved, including a Qed-only printed-goal run; its lower solver count is diagnostic, not a regression in the portfolio result.

Replay from the CycloneTCP root, using fresh output directories:

```sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/coap-request-message-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_coap_request_message_body.py --run FRESH --out FRESH_BODY
python3 proof/frama-c/codebase/verify_coap_request_message_body.py --run FRESH --out FRESH_CONTEXT --context
python3 proof/frama-c/codebase/verify_coap_request_message_helpers.py --run FRESH --out FRESH_HELPERS
python3 proof/frama-c/codebase/verify_coap_request_message_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_coap_request_message_native_context.py --run FRESH --out FRESH_NATIVE_CONTEXT
```

The main proof and two body/context replay commands intentionally return nonzero while these obligations remain unresolved, after preserving their reports.
