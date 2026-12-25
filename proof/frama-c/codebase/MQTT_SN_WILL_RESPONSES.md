# MQTT-SN will-response byte parsers

[Evidence](mqtt-sn-will-responses-results.json), [annotation patch](mqtt-sn-will-responses-annotations.patch).

mqttSnParseWillTopicResp and mqttSnParseWillMsgResp each pass **28/28 independent WP goals**, 56 total, including 24 RTE goals. Both are registered. Caller replays close **16/16 supplemental goals and all 190 selected properties**, with no Dead properties. All six From locations validate. Eva proves 16 of 22 caller assertions directly and WP closes six more.

Each packed response structure contains exactly one uint8_t return-code field and has size/alignment one. Under the memory preconditions, a declared length equal to position returns ERROR_INVALID_LENGTH without modifying or dereferencing the output. Otherwise the function returns NO_ERROR, copies the single byte at the entry position into the enum output and initializes it. All 256 byte values are preserved, including values without named enum constants.

The contract retains the actual unsigned subtraction semantics: length < pos wraps, so these parsers can return success in that case. No requirement pos <= length or length <= buffer capacity is imposed. Safety instead requires the position to be within the buffer on a successful byte read, and only that byte to be initialized. At length == pos, position may equal the complete array capacity (1025 in this profile), and the output may be NULL or one-past. Arbitrarily large declared size_t lengths are included. These results do not establish that the metadata describes a valid complete MQTT-SN packet.

Output validity is required only on the success branch. The value postcondition refers to the entry byte using the Pre state; no blanket message/output separation requirement is introduced. Caller/native checks use separate output storage, so full-message preservation in those checks is not an extra universal alias guarantee. The function's frame permits only the output write.

Native ASan/UBSan checks execute **2628104 actual calls**. They cover every one of 1025 readable positions, every byte value, five lengths (equal, next, zero, SIZE_MAX and SIZE_MAX-1), and both functions. All empty positions through the one-past endpoint additionally use NULL and one-past outputs. Full messages and guarded output objects are compared, and old outputs are preserved on errors. Formal callers leave unrelated buffer bytes and initial output storage unwritten.

Stable input hashes, executable-token and native-preprocessing equality, strict native caller checks, 30 policy tests and twelve feature tests pass. No callee, installed model, production body hint or executable C change was needed. No incompatible-cast, union or implicit memory-model hypothesis warning is reported for the selected proofs. The byte-packed casts have alignment one and the functions make no indirect calls.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/mqtt-sn-will-responses-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_mqtt_sn_will_responses_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_mqtt_sn_will_responses_dependencies.py --run FRESH --out FRESH_FROM
python3 proof/frama-c/codebase/verify_mqtt_sn_will_responses_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_mqtt_sn_will_responses_native_contexts.py --run FRESH --out FRESH_TYPES
~~~
