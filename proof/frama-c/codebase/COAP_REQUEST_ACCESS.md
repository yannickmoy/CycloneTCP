# CoAP request timeout, deletion and response access

[Evidence index](coap-request-access-results.json), [annotation patch](coap-request-access-annotations.patch), [caller replay](verify_coap_request_access_context.py), [dependency replay](verify_coap_request_access_dependencies.py), [actual mutex replay](verify_coap_request_access_helpers.py).

`coapClientSetRequestTimeout` passes **29/29**, `coapClientDeleteRequest` **23/23**, and `coapClientGetResponseMessage` **28/28 independent WP goals**, totaling **80/80**. All three are registered as proved. The ordinary combined runs contain **62 Valid body properties** and **55 Valid caller requirements**. All **five From clauses** validate. The actual pinned no-RTOS mutex helpers pass **2/2 closure goals**; these empty helpers are dependency checks, not new meaningful functions.

The timeout setter accepts NULL with ERROR_INVALID_PARAMETER; otherwise it stores any unsigned 32-bit timeout, initializes only that field and returns NO_ERROR. The deletion function accepts NULL as a no-op; otherwise it only writes and initializes state to UNUSED. Neither requires the old target field to be initialized. A non-NULL request must be valid and contain an initialized valid parent-context pointer, needed to form the mutex address.

The response getter requires a readable request, initialized state and parent-context pointer, and a readable parent context. It returns the address of the parent's response exactly for INIT, OBSERVE or DONE; all other unsigned 32-bit states, including unnamed values, return NULL. It performs no memory writes. A non-NULL result points to readable storage; response contents are allowed to remain unwritten, so this is not a message-content initialization guarantee.

No separation requirement is introduced between request and parent context. All **45 caller controls** validate, including standalone requests and requests embedded in their parent's request array. Eva closes 34 directly; complete same-process Typed WP closes eleven remaining equalities, passing **29/29 supplemental goals** and all **210 selected properties**. Controls cover NULL handling, full-width values, endpoints, repeated deletion, all accepted getter states, an unnamed state, parent-pointer/MID preservation, and unwritten response buffer, response length and mutex storage. All three contexts pass native type checks.

Contracts are definition-side: the parent context is incomplete at request-header declarations, so the former unresolved header candidates were removed and modular replay uses generated interfaces from the definitions. The first run rejected the untyped NULL arm of an ACSL pointer conditional before proof; the specification and its caller assertions now use an explicit CoapMessage pointer cast. No executable C changed.

The checkpoint uses the recorded CoAP client layout and actual no-RTOS backend; arbitrary RTOS mutex behavior and other machine/feature profiles are not certified. Native preprocessing matches the saved baseline, accepted input hashes remain unchanged, and 29 policy tests plus nine feature tests pass. Bytes-model limitations remain open; these proofs use Typed storage and subobject pointers.

Replay from the CycloneTCP root:

```sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/coap-request-access-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_coap_request_access_helpers.py --run FRESH --out FRESH_HELPERS
python3 proof/frama-c/codebase/verify_coap_request_access_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_coap_request_access_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_coap_request_access_native_contexts.py --run FRESH --out FRESH_NATIVE
```
