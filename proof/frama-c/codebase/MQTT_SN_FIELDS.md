# MQTT-SN field stores and return-code getter

[Evidence](mqtt-sn-fields-results.json), [annotation patch](mqtt-sn-fields-annotations.patch), [caller replay](verify_mqtt_sn_fields_context.py).

Seven functions pass **100/100 independent WP goals**, **60/60 supplemental caller goals and all 272 selected properties**. All **22 From locations** validate. Eva proves 57 of 84 caller assertions directly and WP closes the remaining 27. No Dead property is counted.

| Function | Independent goals |
| --- | ---: |
| mqttSnClientSetTransportProtocol | 13 |
| mqttSnClientRegisterPublishCallback | 13 |
| mqttSnClientSetPredefinedTopics | 20 |
| mqttSnClientSetTimeout | 13 |
| mqttSnClientSetKeepAlive | 13 |
| mqttSnClientBindToInterface | 13 |
| mqttSnClientGetReturnCode | 15 |

The five simple setters reject only NULL context, store the exact value and initialize their target field. The transport enum and time values cover their full unsigned 32-bit representation, including unnamed enum values and both endpoints. A NULL publish callback is accepted. Interface pointers may be NULL, live or one-past. No callback is invoked and no pointee is read.

The predefined-topic setter additionally rejects a NULL table with nonzero size before reading the context. That error path therefore permits a non-NULL one-past context. NULL table with zero size succeeds; non-NULL table pointers and the complete uint_t size range are stored without reading or validating table contents. The contract does not invent a table-extent or initialization requirement that the function itself does not need.

The getter rejects NULL context or output without reading either object. On success it requires only the initialized readable source field and writable output, then returns the exact entry-state code. It permits exact self-aliasing with context->returnCode and has no separation requirement. Unrelated context fields need not be initialized. Its frame explicitly permits only the output write.

The 31 caller calls exercise those guards and domains with initially unwritten fields, two compatible callback symbols, opaque one-past pointers, maximum topic count, an invalid table/context pair that must return before dereference, and getter self-alias. They preserve arbitrary uint32 surrounding sentinels, a full uint16 message ID, and unwritten socket and client-identifier fields. These bounded caller checks are distinct from the universal independent contracts.

There are seven primary contracts and seven matching header copies: nine requirements, 30 postconditions, 22 From statements and fourteen complete/disjoint behaviors, with termination and no exit. No body hints, helper contracts or new axioms were added. Native static assertions confirm the enum/time widths. The enabled MQTT-SN/DTLS profile, native preprocessing equivalence, seven strict native caller type checks, stable input hashes, 30 policy tests and eleven feature tests pass. No incompatible-cast, union, implicit-separation or unsupported function-validity warning occurs in the accepted proofs. No separate native execution campaign is claimed. No executable C or installed model changed, and historical caller proofs are not automatically renewed.

Replay from the CycloneTCP root into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/mqtt-sn-fields-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_mqtt_sn_fields_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_mqtt_sn_fields_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_mqtt_sn_fields_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXT
~~~
