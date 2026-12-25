# MQTT and Modbus callback registration

[Evidence index](callback-stores-results.json), [annotation patch](callback-stores-annotations.patch), [caller replay](verify_callback_stores_context.py), [dependency replay](verify_callback_stores_dependencies.py), [native context checks](verify_callback_stores_native_contexts.py).

`mqttClientRegisterTlsInitCallback`, `mqttClientRegisterPublishCallback` and `modbusClientRegisterTlsInitCallback` each pass **13/13 independent WP goals**, totaling **39/39**, and are registered as proved. The ordinary combined runs contain **33 Valid body properties** and **13 Valid caller requirements**. All **nine From clauses** validate. The targets have no callees and do not invoke the registered callbacks.

All three reject a NULL context. MQTT TLS registration also rejects a NULL callback before accessing the context, allowing a one-past context on that early error path. MQTT publish registration and Modbus TLS registration accept and store NULL callbacks. Successful stores require valid context storage; the old callback field may be unwritten. Only that field is changed and initialized. The contracts do not assume any callback implementation, callback effect, or handshake behavior.

All **26 caller controls** validate. Eva proves 23 directly, and complete same-process Typed WP closes three preservation equalities, passing **15/15 supplemental goals** and all **96 selected properties**. Controls cover two compatible callback symbols, nondeterministic selection, replacement, per-function NULL behavior, arbitrary packet/transaction-ID preservation and an unwritten buffer byte. Callback symbols have matching declarations and are never called; their bodies are not proof dependencies. All three native contexts pass pointer/signature type checks.

Definition and declaration contracts match. Native preprocessing matches the saved baseline, accepted input hashes remain unchanged, and 29 policy tests plus nine feature tests pass. No executable C changed. TLS support is enabled for both clients in the recorded profile. Disabling TLS removes the two TLS-registration bodies; those absent functions are not additional proofs. Other machine/feature profiles are not certified. These are Typed pointer-store proofs; the separately recorded Bytes-model limitations remain open.

Replay from the CycloneTCP root:

```sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/callback-stores-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_callback_stores_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_callback_stores_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_callback_stores_native_contexts.py --run FRESH --out FRESH_NATIVE
```
