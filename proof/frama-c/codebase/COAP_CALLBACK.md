# CoAP DTLS callback registration

[Evidence index](coap-callback-results.json), [annotation patch](coap-callback-annotations.patch), [caller replay](verify_coap_callback_context.py), [actual mutex replay](verify_coap_callback_helpers.py).

`coapClientRegisterDtlsInitCallback` passes **23/23 independent WP goals** and is registered as proved. The ordinary combined run has **13 Valid body properties** and **five Valid caller requirements**. All **three From clauses** validate. The actual pinned no-RTOS osAcquireMutex/osReleaseMutex bodies pass **2/2 closure goals**; these empty helpers are dependency checks, not new meaningful functions.

A NULL context or callback returns ERROR_INVALID_PARAMETER before any context access, including a one-past context paired with NULL callback. Success requires valid context storage, changes and initializes only dtlsInitCallback, and returns NO_ERROR. The old callback field, mutex and unrelated context fields may be unwritten. The callback is stored and never invoked; no callback implementation or handshake behavior is assumed or certified.

All **11 caller controls** validate. Eva proves ten directly; complete same-process Typed WP closes the remaining MID-preservation equality, passing **7/7 supplemental goals** and all **43 selected properties**. Controls cover two compatible callback symbols, nondeterministic selection, replacement, early errors, arbitrary MID preservation, and unwritten response-buffer, mutex and network-context-pointer fields. Native caller type checks pass.

Declaration and definition contracts match under the no-RTOS guard. This proves the recorded DTLS-enabled client profile using the actual no-RTOS backend; it does not certify arbitrary RTOS mutex behavior. Disabling DTLS removes this function's body and is not another proved fallback. Native preprocessing matches the saved baseline, accepted input hashes remain unchanged, and 29 policy tests plus nine feature tests pass. No executable C changed. These are Typed pointer-store proofs; Bytes-model limitations remain open.

Replay from the CycloneTCP root:

```sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/coap-callback-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_coap_callback_helpers.py --run FRESH --out FRESH_HELPERS
python3 proof/frama-c/codebase/verify_coap_callback_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_coap_callback_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_coap_callback_native_context.py --run FRESH --out FRESH_NATIVE
```
