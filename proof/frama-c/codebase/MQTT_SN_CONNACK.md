# MQTT-SN CONNACK byte parser

[Evidence](mqtt-sn-connack-results.json), [annotation patch](mqtt-sn-connack-annotations.patch).

mqttSnParseConnAck passes **28/28 independent goals**, including 12 RTE goals, and is registered. Caller replays close **8/8 supplemental goals and all 95 selected properties**, with no Dead properties. All three From locations validate. Eva proves eight of eleven caller assertions directly and WP closes three more.

The packed response contains one byte. When length equals position, the function returns ERROR_INVALID_LENGTH without accessing the output; position may be one-past the array and the output NULL or one-past. Otherwise it copies the byte at the entry position into the enum output and returns NO_ERROR. All 256 byte values are retained, including unnamed enum values. Only the byte actually read and the position/length fields must be initialized.

The proof covers actual unsigned subtraction semantics: length < pos wraps and can produce success. Full size_t declared lengths are retained without pos <= length or length <= capacity restrictions. The safety contract instead requires an in-bounds readable byte on the success branch. This does not establish that the metadata describes a valid complete MQTT-SN packet.

No blanket message/output separation is imposed. The output value refers to the entry byte; only the output may be written. Caller/native tests use separate output storage, so their full-message preservation checks do not claim preservation under every possible alias.

Native ASan/UBSan checks execute **1314052 actual calls**: every byte at each of 1025 readable positions, five declared lengths including subtraction wrap and SIZE_MAX, and NULL/one-past outputs at every empty position through the one-past endpoint. Full message and guarded output frames pass. The formal caller leaves unused buffer bytes and initial output storage unwritten.

Stable input hashes, executable-token and native-preprocessing equality, one strict native caller check, 31 policy tests and twelve feature tests pass. Production C and installed models are unchanged. No helper contract or body hint is used, and no selected incompatible-cast, union or implicit memory-model hypothesis warning appears.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/mqtt-sn-connack-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_mqtt_sn_connack_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_mqtt_sn_connack_dependencies.py --run FRESH --out FRESH_FROM
python3 proof/frama-c/codebase/verify_mqtt_sn_connack_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_mqtt_sn_connack_native_contexts.py --run FRESH --out FRESH_TYPES
~~~
