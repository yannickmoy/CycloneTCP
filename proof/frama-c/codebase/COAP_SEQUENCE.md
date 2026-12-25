# CoAP notification ordering

[Evidence index](coap-sequence-results.json), [annotation patch](coap-sequence-annotations.patch), [caller replay](verify_coap_sequence_context.py), [native arithmetic oracle](verify_coap_sequence_native.py).

`coapClientCheckSequenceNumber` passes **31/31 independent WP goals** and is registered as proved. The ordinary combined run has **20 Valid body properties** and 32 Valid caller requirements, with one initialization requirement initially Unknown. Complete same-process caller replay closes that requirement and all remaining controls, passing **10/10 supplemental goals** and all **84 selected properties**. All **two From clauses** validate. There are no callees.

The contract proves the exact existing comparison, a FALSE/TRUE result, termination and no memory writes. It requires a readable request and initialized state. Only OBSERVE state requires initialized sequence and retransmit timestamp; those fields may remain unwritten in every other state. The accepted domain includes all unsigned 32-bit state, sequence and time values, including unnamed states and sequences exceeding 24 bits. This describes the C behavior; it is not a separate protocol-compliance theorem for arbitrary 32-bit serials.

The sequence threshold is 0x800000: a strictly smaller forward difference is accepted, a strictly larger reverse difference is accepted, and equality at either half-range boundary is rejected unless the time condition succeeds. The time condition uses the existing 32-bit wrap and signed comparison. A timestamp exactly at the 128000-tick deadline is rejected, the following tick is accepted, and a difference of exactly 2^31 is rejected. Native/static controls pin the unsigned 32-bit time/state representation and the reviewed GCC signed-conversion behavior.

All **19 caller controls** validate. Eva proves 16 directly; the full replay closes three remaining equalities. Controls include serial wrap, timestamp wrap, exact deadline and half-range boundaries, arbitrary values, field preservation, and unwritten context/callback pointers. An independent native oracle uses widened 64-bit arithmetic and explicit modulo, linked to the actual production function. All **5,184 observing combinations** agree (2,930 accepted and 2,254 rejected), and six non-observing controls accept with sequence/time fields unwritten. These finite native controls complement the independent proof.

The first run rejected the generated ACSL clause order before proof; that diagnostic is retained. Definition and declaration contracts now match. Native preprocessing matches the saved baseline, caller native type checks pass, and accepted inputs remain unchanged. The 29 policy tests and nine feature tests pass. No executable C changed. The profile enables COAP_CLIENT_SUPPORT and COAP_CLIENT_OBSERVE_SUPPORT; disabling either removes this function's body and is not another proved fallback. Other machine/feature profiles are not certified. These are Typed proofs; the separate Bytes-model limitations remain open.

Replay from the CycloneTCP root:

```sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/coap-sequence-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 5 --wall-timeout 180 --eva-timeout 90 --context-wp-timeout 120 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_coap_sequence_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_coap_sequence_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_coap_sequence_native_context.py --run FRESH --out FRESH_NATIVE_CONTEXT
python3 proof/frama-c/codebase/verify_coap_sequence_native.py --run FRESH --out FRESH_NATIVE
```
