# CoAP request-state transitions

The **NULL-callback scope closes 57/57 independent goals**, including all 25 runtime checks. Actual event and mutex helpers close 6/6. The broader scope admitting live callbacks on non-invoking transitions closes **56/57**: the function-pointer comparison retains WP's unsupported valid_function/degenerated check. Arbitrary callback-invoking transitions remain outside these formal contracts; the function stays unreviewed.

The contracts preserve every uint32 state value, partial initialization, NULL parent contexts outside TRANSMIT and embedded requests. They add no separation requirement. The exact state postcondition describes the ordered state and event writes, including coincident field addresses permitted by the contract model. A base-address/offset comparison avoids Typed's loss of pointer-cast terms. All original callback/event/lock paths remain; a checked false assertion establishes callback exclusion in the selected scopes.

The broader caller closes **35/35**, with 116 Valid, 17 Dead and one deliberately false assertion: eleven genuine assertions and all four dependency clauses validate. A checked pre-call initialization fact closes the original late-local caller gap. The synchronous caller closes **34/34**, with 59 Valid, 17 Dead and one deliberately false assertion; three genuine assertions and four dependency clauses validate. These caller results do not replace the missing universal function-pointer obligation. Dead rows belong to excluded callback paths.

**548,866 native calls** pass ASan/UBSan: 541,186 within the no-invocation scope and 7,680 callback-invoking diagnostics. Tests include 274,432 embedded layouts, complete request/context frames, fullwidth state patterns, all named states, partial NULL-parent inputs and 2,048 event signals. Diagnostic callbacks validate status/error propagation, retransmission retention and automatic request release. Original bodies are used without omissions or replacement helpers.

Eight strict callers, two rejected false posts, token/preprocessing/body audits, stable hashes and 31 policy/15 feature tests pass. Production sources, installed models and registry remain unchanged. Earlier state-postcondition/cast/caller failures are retained; Qed-only baseline 8/28 is diagnostic.

[Evidence](coap-request-state-results.json); [broader candidate/replay patch](coap-request-state-proof.patch); [proved NULL-callback candidate](coap-request-state-synchronous-proof.patch).

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_coap_request_state.py --run proof/frama-c/codebase/out-coap-request-message-final --scope no-invocation --out FRESH_SCOPE
python3 proof/frama-c/codebase/verify_coap_request_state.py --run proof/frama-c/codebase/out-coap-request-message-final --scope synchronous --out FRESH_SYNC
python3 proof/frama-c/codebase/verify_coap_request_state_context.py --proof-run FRESH_SCOPE --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_coap_request_state_native.py --run proof/frama-c/codebase/out-coap-request-message-final --out FRESH_NATIVE
~~~
