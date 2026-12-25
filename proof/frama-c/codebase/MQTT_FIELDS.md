# MQTT client field setters

[Evidence index](mqtt-fields-results.json), [annotation patch](mqtt-fields-annotations.patch), [caller replay](verify_mqtt_fields_context.py), [dependency replay](verify_mqtt_fields_dependencies.py), [native context checks](verify_mqtt_fields_native_contexts.py).

`mqttClientSetVersion`, `mqttClientSetTransportProtocol`, `mqttClientSetTimeout`, `mqttClientSetKeepAlive` and `mqttClientBindToInterface` each pass **13/13 independent WP goals**, totaling **65/65**. All five are registered as proved. The ordinary combined runs contain **55 Valid body properties** and **20 Valid caller requirements**. All **15 From clauses** validate. These functions have no callees.

NULL contexts return ERROR_INVALID_PARAMETER without writes. Otherwise the context must be valid; only the selected field is stored and initialized. The version and transport setters accept the complete unsigned 32-bit enum representation, including unnamed values, because their bodies do not validate the supplied value. Timeouts cover all unsigned 32-bit values and keep-alive covers all 0..65535 values. Native and Frama-C static assertions check these type representations. These are storage contracts, not claims that every stored configuration is usable by later protocol operations.

Interface pointers are stored without reading their pointees; NULL, live unwritten and one-past pointers are covered. No pointee validity, initialization or separation requirement is introduced. The old selected field may be unwritten. Arbitrary packet IDs, an unwritten buffer byte and an unwritten callback field remain unchanged.

All **46 caller controls** validate. Eva proves 37 directly and leaves nine value/preservation equalities Unknown. Complete same-process Typed WP closes them, passing **33/33 supplemental goals** and all **160 selected properties**, including caller requirements and From clauses. All five contexts pass native type checks.

The first run rejected a generated annotation typo in the ERROR_INVALID_PARAMETER identifier; it supplied no proof evidence. The corrected definition and declaration contracts match. Native preprocessing matches the saved baseline, accepted input hashes remain unchanged, and 29 policy tests plus nine feature tests pass. No executable C changed. The profile enables MQTT client and TLS support; the selected bodies contain no transport-feature fallback. Other machine/feature profiles are not certified. Bytes [copy](COPY_MODEL_REVIEW.md) and [128-bit codec](BYTES_CODEC_REVIEW.md) limitations remain open; this checkpoint uses Typed scalar and pointer stores.

Replay from the CycloneTCP root:

```sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/mqtt-fields-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_mqtt_fields_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_mqtt_fields_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_mqtt_fields_native_contexts.py --run FRESH --out FRESH_NATIVE
```
