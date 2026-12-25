# MQTT-SN, SMTP and WebSocket callback registration

[Evidence](more-callbacks-results.json), [annotation patch](more-callbacks-annotations.patch), [caller replay](verify_more_callbacks_context.py).

mqttSnClientRegisterDtlsInitCallback, smtpClientRegisterTlsInitCallback and webSocketRegisterTlsInitCallback each pass **13/13 independent WP goals**, 39 in total, and are registered. Their full caller replays close **15/15 supplemental goals and all 111 selected properties**. All nine From clauses validate. Of the 33 caller assertions, Eva proves 30 directly and WP closes the remaining three; no Dead property is counted.

Each function rejects a NULL context or callback with ERROR_INVALID_PARAMETER and no memory write. Otherwise it stores the exact callback, initializes that field, returns NO_ERROR and preserves all other memory. The context must be writable only on that successful branch. A one-past context with a NULL callback remains allowed because the function returns before dereferencing it. No previous destination, socket pointer, or other context field needs to be initialized.

The caller controls cover both NULL arguments, each NULL argument alone, a one-past context with a NULL callback, unwritten destinations, a choice of two compatible callback symbols, replacement and rejected replacement. They preserve an arbitrary full-width timeout and leave the socket field unwritten. The callback symbols have matching declarations and are never invoked. No callback body or effect contract is assumed or certified; these results concern storage, not TLS/DTLS protocol implementation.

The optional TLS/DTLS features are enabled so the real bodies and fields are compiled. Proofs use Typed memory without union, incompatible-cast, flexible-array or implicit separation warnings. There are no callees. Generic unsupported alignment/function-pointer checks are retained; the targets do not invoke function pointers. Native caller type checks, exact preprocessing equivalence, unchanged-input checks, 29 policy tests and nine feature tests pass. No executable C or installed model changed.

Three primary contracts and matching header copies contain three guarded validity requirements, twelve postconditions, nine From clauses, six behaviors, three termination and three no-exit clauses. No local assertion, loop annotation or helper lemma was added. The first attempt caught a generated annotation identifier substitution during parsing; it was corrected before the successful second run and fresh registered run. Earlier evidence for other functions is not recertified.

Replay from the CycloneTCP root into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/more-callbacks-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_more_callbacks_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_more_callbacks_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_more_callbacks_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXT
~~~
