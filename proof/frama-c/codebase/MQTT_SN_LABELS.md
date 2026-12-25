# MQTT-SN label lookups: complete caller checks, independent proof open

[Evidence](mqtt-sn-labels-results.json), [annotation patch](mqtt-sn-labels-annotations.patch), [caller replay](verify_mqtt_sn_labels_context.py), [exhaustive native controls](verify_mqtt_sn_labels_native.py).

mqttSnGetMessageName and mqttSnGetReturnCodeDesc each close **7/10 independent WP goals** and remain unregistered. The three open postconditions concern the returned string's length bound, readable extent and initialized extent. Pointer selection, exact Unknown fallback bytes, termination, frames and generated runtime checks close. No input precondition or narrowed uint16 domain is introduced.

The full caller replays close **4/4 supplemental goals and all 176 selected properties**. They exercise every one of the 30 message labels and four return-code labels at separate constant call sites, plus an arbitrary remaining uint16 value and UINT16_MAX fallback. All 144 exact-pointer, text, readable-storage and initialization assertions are Valid in Eva, and both From clauses validate. This complete finite input partition remains recorded as caller evidence, separate from the unresolved independent proof.

Both targets use Typed memory, constant initializers and an explicit per-target alias-vars option for the selected immutable pointer table. The first run exposed an implicit result-versus-table separation hypothesis; it is not accepted. The second independent and full caller runs remove that hypothesis. No union/cast warning or callee assumption is accepted. Existing local string-model assumptions and exact tool/input hashes are retained in the evidence.

Native GCC with address/undefined-behavior sanitizers executes all 65,536 values for each function: **131,072 actual calls**. It checks exact table pointer selection, bounded string lengths, Unknown bytes and stable fallback storage. All pass. Native caller types and preprocessing equivalence pass. Those source-identical native/dependency runs precede the WP-only alias configuration correction and are explicitly retained with their production hashes.

Diagnostics preserve the unsuccessful table-initialization assertions and 30-way range split without adopting them. A four-way checked range split improves the return-code lookup to 9/10 goals, leaving initialized storage open; this partial experiment is not registered. A minimal pointer-table literal control proves its length, readability and initialization. A separate direct-array strlen control exposes an unsupported unsized-array logic cast and Why3 type mismatch, so it is not interpreted as a counterexample to string semantics. Further checked length-hint and exact-length contract experiments are retained with their own statuses; no unproved assertion is imported into the production proof.

The final production annotations contain two definition-only contracts, ten postconditions, two From clauses, two unconditional termination clauses and two no-exit clauses. Table identifiers are not declared in the public header, so the two old candidate header contracts were removed and generated interfaces carry the reviewed definition contracts. No body assertion, lemma, executable C or installed model changed. Input hashes, 29 policy tests and nine feature tests pass.

Replay from the CycloneTCP root into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/mqtt-sn-labels-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_mqtt_sn_labels_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_mqtt_sn_labels_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_mqtt_sn_labels_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXT
python3 proof/frama-c/codebase/verify_mqtt_sn_labels_native.py --run FRESH --out FRESH_NATIVE
~~~
