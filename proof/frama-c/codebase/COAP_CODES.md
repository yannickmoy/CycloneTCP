# CoAP code accessors: unresolved packed-header cast

[Evidence](coap-codes-results.json), [candidate annotation patch](coap-codes-annotations.patch), [caller replay](verify_coap_codes_context.py), [native checks](verify_coap_codes_native.py).

All four functions remain **unproved and unregistered**. The client and server wrapper schedules close locally, but depend on the unresolved coapGetCode contract.

| Function | Independent goals | Full caller replay |
|---|---:|---:|
| coapGetCode | 22/25 | 23/24 |
| coapClientGetMethodCode | 33/33 | 41/42 |
| coapClientGetResponseCode | 33/33 | 41/42 |
| coapServerGetMethodCode | 34/34 | 41/42 |

Typed WP hides the definition of the header pointer when the byte buffer is cast to the packed CoapMessageHeader. Its independent raw-accessor goals retain an unconstrained header_0, leaving typed_coapGetCode_assert_rte_initialization_3, typed_coapGetCode_assert_rte_mem_access_3 and typed_coapGetCode_present_ensures_2 open. The printed Qed-only diagnostic is retained. The full caller replays keep the raw accessor and its runtime checks in scope; none closes its exact-result obligation. No model warning is suppressed or accepted, and no defective Bytes-model substitution is used.

The first wrapper attempts generated a default helper frame and left a malformed-input frame obligation open. An explicit conditional overall frame now prevents generated assigns and closes those wrapper obligations. The two client wrappers perform only NULL checks and forwarding calls, so have no direct RTE-generating operation; the ordinary runner reports invalid_report for missing direct RTE coverage. A separate integrity check uses an explicit no-direct-RTE exception for these two wrappers only. That exception does not discharge the helper or promote the wrappers to accepted proofs. The server wrapper has its own field-address obligation. All reviewed registry flags remain false.

The candidate contracts preserve NULL/error guards, lengths below the four-byte header size, every unsigned code byte, and arbitrary reported lengths including SIZE_MAX. Only byte 1 must be initialized on success; header bytes 0, 2 and 3 and the message position may be unwritten. Raw malformed calls may have NULL or one-past outputs. Wrapper NULL-output calls may have a one-past or otherwise unwritten parent because the guard returns before reading it. There is no separation requirement or artificial upper length bound. Success stores the incoming code byte; errors preserve output storage. The server accesses its embedded request message.

Eva validates eleven result dependency clauses but leaves all four code-output dependency clauses Unknown. The exact clause statuses and caller assertions are retained. The additional overall frame is a write-effect specification, not a separately established data-dependency theorem.

GCC/UBSan checks execute **32,812 actual calls**: all 256 code bytes, four fill patterns, eight length choices including SIZE_MAX, and malformed/NULL/one-past cases. They check exact outputs and complete parent-object frames using separate output storage. They do not exhaust overlapping-output cases or resolve the formal memory-model blocker. Native context types, preprocessing equivalence, unchanged-input checks, 29 policy tests and nine feature tests pass. No executable C or installed model changed.

The initial second-run native jobs were started before the server profile existed and failed before input freezing or compilation. Fresh native-second-complete and native-context-second-complete directories contain the successful final-input runs; the incomplete directories are not proof evidence.

Replay from the CycloneTCP root into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/coap-codes-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_coap_codes_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_coap_codes_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_coap_codes_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXT
python3 proof/frama-c/codebase/verify_coap_codes_native.py --run FRESH --out FRESH_NATIVE
~~~

Wait for the first command to finish before invoking the supplemental commands. Nonzero formal exits are expected for the unresolved properties.
