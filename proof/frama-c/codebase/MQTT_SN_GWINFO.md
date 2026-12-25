# MQTT-SN GWINFO parser — unresolved

[Evidence](mqtt-sn-gwinfo-results.json), [annotation patch](mqtt-sn-gwinfo-annotations.patch).

mqttSnParseGwInfo remains unregistered. Independent Typed WP passes **37/41** scheduled goals. The initialization and validity checks for the packed GWINFO identifier, its exact output value, and the returned address postcondition remain unresolved. The source cast from a byte buffer to a packed structure with a flexible array member produces an incompatible-pointer-model warning. Caller WP passes **9/10** supplemental goals; 110 selected properties are Valid and two remain Unknown: the identifier postcondition and returned-length dependency clause. Four of five From locations validate. These outcomes are not accepted as a complete independent or context proof.

The candidate contract preserves all size_t declared lengths. Equality of length and position yields ERROR_INVALID_LENGTH without output access; otherwise unsigned subtraction permits success even when length is smaller than position. Success needs only an in-bounds initialized identifier byte, three writable mutually separated output objects, and a readable message with initialized metadata. Outputs may alias input fields. Returned pointer and length refer to entry metadata. No complete-packet, readable returned payload, or network correctness theorem is claimed.

Native ASan/UBSan checks execute **2626052 actual calls**, including **1312000 input/output alias calls**. They cover all 1025 readable positions, all identifier bytes, five declared lengths including SIZE_MAX and subtraction wrap, and empty NULL/one-past output cases through the buffer endpoint. A widened 128-bit arithmetic oracle validates the returned length, and full message/guarded-output frames pass. The formal caller also exercises unread payload bytes and initially unwritten outputs. Native checks support investigation but cannot replace the open formal obligations.

The first caller replay stopped on an ACSL sizeof syntax error; the corrected second replay uses parentheses and retains the original contract and C body. Native-first evidence remains applicable because source/header hashes match. Stable input hashes, executable-token and native-preprocessing equality, one strict native caller check, 31 policy tests and twelve feature tests pass. No production C or installed memory model was changed.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/mqtt-sn-gwinfo-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_mqtt_sn_gwinfo_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_mqtt_sn_gwinfo_dependencies.py --run FRESH --out FRESH_FROM
python3 proof/frama-c/codebase/verify_mqtt_sn_gwinfo_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_mqtt_sn_gwinfo_native_contexts.py --run FRESH --out FRESH_TYPES
~~~
