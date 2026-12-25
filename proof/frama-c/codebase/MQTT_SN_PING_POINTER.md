# MQTT-SN PINGREQ pointer extraction — unresolved

[Evidence](mqtt-sn-ping-pointer-results.json), [annotation patch](mqtt-sn-ping-pointer-annotations.patch).

mqttSnParsePingReq remains unregistered. Typed WP passes **10/11** scheduled goals; the exact-pointer postcondition `typed_mqttSnParsePingReq_ensures_2` remains open. The actual conversion from the unsigned-byte buffer through void* to const char* produces incompatible-pointer-type warnings in Typed. These results are not accepted as a complete independent proof. Caller WP passes **3/5** supplemental goals, with 37 Valid, two Unknown and three Partially proven selected properties; exact pointer checks remain unresolved. Both From clauses validate in the stated contexts.

The candidate contract requires a readable message with initialized pos, pos within the array or its one-past endpoint, and writable output-pointer storage. It imposes no payload initialization, no initialized/bounded declared length and no message/output separation. Only pos is read; the parser always returns NO_ERROR and exposes a pointer into the buffer. This establishes no packet validity, readable client-ID string or NUL-termination guarantee. The first annotation parse used an array inside old where ACSL needed an explicit address; the final expression uses the entry address of buffer[0].

Native ASan/UBSan checks execute **6303744 actual calls**: all 1026 offsets through one-past, 256 object-byte patterns, eight declared lengths including SIZE_MAX and lengths smaller than pos, and three old output pointers. Exact pointers and complete message/guarded-output frames pass. Formal callers leave payload bytes and declared length unwritten. Seven of nine caller assertions pass in Eva, with the pointer comparisons unresolved formally. Stable hashes, native token/preprocessing equality, strict native caller type checking, 31 policy tests and twelve feature tests pass.

A separate Region-model probe aborts while translating the string axiomatic header: "Attempt to load int without region". It exports no proof schedule and is not accepted. No installed model, production C or unsafe pointer-cast option was changed; the known Bytes-model limitations are not bypassed.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/mqtt-sn-ping-pointer-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_mqtt_sn_ping_pointer_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_mqtt_sn_ping_pointer_dependencies.py --run FRESH --out FRESH_FROM
python3 proof/frama-c/codebase/verify_mqtt_sn_ping_pointer_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_mqtt_sn_ping_pointer_native_contexts.py --run FRESH --out FRESH_TYPES
~~~
