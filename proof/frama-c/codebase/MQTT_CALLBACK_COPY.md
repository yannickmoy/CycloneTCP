# MQTT callback structure copy

[Evidence](mqtt-callback-copy-results.json), [annotation patch](mqtt-callback-copy-annotations.patch).

mqttClientRegisterCallbacks passes **14/14 independent goals** and is registered. Caller replays close **7/7** supplemental goals and **66/66** selected properties, with no Dead properties. All three From locations validate. Eva proves nine of eleven caller assertions directly; WP closes the two aggregate-equality assertions and the target aggregate-equality postcondition that Eva cannot evaluate.

A NULL context returns ERROR_INVALID_PARAMETER without reading callbacks; NULL, unwritten and one-past sources are retained for this error case. A non-NULL context requires a readable initialized source and writable destination. Source and destination structures may be identical; otherwise their storage must be separate, as required for C aggregate assignment. The copy preserves every callback field, initializes the destination, returns NO_ERROR and leaves other context fields untouched. There is no NULL-source error branch. Individual callback fields may be NULL. No callback is invoked and no external callback effects are assumed.

The reviewed profile enables MQTT TLS and contains ten callback pointer fields without padding, checked by static assertions. Formal callers choose NULL/A/B independently for each signature-correct field, then check separate copy, self-copy and all-NULL replacement. The source contract uses aggregate initialization/equality; no field is silently excluded. Other feature layouts are not separately certified here.

Native ASan/UBSan checks execute **118101 actual calls**: all 3^10 field choices with separate and exact-alias source, plus three NULL-context cases. Fieldwise expected values, complete context/source frame checks and a zero-invocation counter pass across 256 context-byte patterns. One strict native caller check, token/native-preprocessing equality, stable input hashes, 31 policy tests and twelve feature tests pass. Production C and installed models remain unchanged. No selected incompatible-cast, union or implicit memory-model hypothesis warning appears. Generic unsupported RTE categories for alignment/function calls do not hide an indirect call in this body, which only compares context, copies a structure and returns constants.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/mqtt-callback-copy-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_mqtt_callback_copy_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_mqtt_callback_copy_dependencies.py --run FRESH --out FRESH_FROM
python3 proof/frama-c/codebase/verify_mqtt_callback_copy_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_mqtt_callback_copy_native_contexts.py --run FRESH --out FRESH_TYPES
~~~
