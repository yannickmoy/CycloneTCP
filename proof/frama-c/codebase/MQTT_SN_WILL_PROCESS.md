# MQTT-SN will-response processing

[Evidence](mqtt-sn-will-process-results.json), [annotation patch](mqtt-sn-will-process-annotations.patch), [actual-parser replay](verify_mqtt_sn_will_process_body.py).

mqttSnClientProcessWillTopicResp and mqttSnClientProcessWillMsgResp each pass **87/87 independent target goals** with the actual parser body inlined, **174 total**. Separate closure rechecks the two parser contracts at **56/56 goals**. Caller replays close **24/24 supplemental goals and all 412 selected properties**, including 38 assertions and 216 processor preconditions. There are no Dead properties. All sixteen processor From locations and six parser locations validate. Eva proves 24 assertions directly and WP closes fourteen more.

Ordinary modular proofs remain **63/65 per processor**. Open goals are `typed_FUNCTION_assert_rte_initialization` and `typed_FUNCTION_update_ensures_6`: initialization of the local scalar result and the stored output after the modular parser call. Actual parser bodies close those obligations without an initialization assumption. The registry remains unreviewed for the processors; the queue records separate actual-body success. The already registered parser functions are not counted as new targets here.

An empty response (length equals position) returns ERROR_INVALID_LENGTH and permits NULL or one-past client context because no client state is read. Otherwise the processor returns NO_ERROR. It reads state first, and reads msgType only when state is SENDING_REQ. Only the matching WILLTOPICUPD/WILLMSGUPD request causes an update: state becomes RESP_RECEIVED, msgType becomes the matching response type, returnCode receives the input byte and keepAliveCounter becomes zero. Other states/message types preserve the entire client context. Previously unwritten return code/counter fields are accepted; every uint32 state/type and every byte response code remains in scope.

Parser memory requirements retain all size_t declared lengths, including length < position and wrapped subtraction. Only the byte actually accessed must be initialized. A successful parse does not certify complete packet metadata. The processor value postcondition captures the entry byte; there is no blanket context/message separation requirement. Both separate messages and the common context.message alias are exercised.

The first actual-body proofs passed 77 goals each, but three caller assertions per function remained open for state/type/error-path preservation. Redundant conditional global frames now explicitly restrict all four writes to the entry matching-update condition. Their ten additional actual-body obligations per processor pass. Original behavior frames, From clauses and input requirements remain unchanged. The final caller run closes every property; no branch, enum value or length case was removed.

Actual-body views remove only the selected parser contract and inline its actual C without statement contracts. Processor contracts remain intact. No branch-exclusion assertions, helper stubs, installed-model repairs or executable C edits are used. Standalone parser closure is also retained.

Native ASan/UBSan checks execute **4718600 actual calls** over three uint32 state/type partitions, matching and mismatching counterparts, all byte codes, empty/nonempty responses and separate/embedded message storage. Additional controls cover wrapped lengths, the final readable buffer byte, SIZE_MAX metadata, and NULL/one-past contexts on empty responses. Complete client and message objects are compared.

Stable input hashes, executable-token/native-preprocessing equality, strict native caller checks, 30 policy tests and twelve feature tests pass. No incompatible-cast, union or implicit memory-model hypothesis warning is reported for the selected proofs. Context logs retain WP's alignment-support notice for the embedded message and byte-packed cast, but both alignment properties are Valid in the retained Eva/combined report; neither is omitted or counted from an Unknown status. No indirect call occurs on these paths.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/mqtt-sn-will-process-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_mqtt_sn_will_process_body.py --run FRESH --out FRESH_BODY
python3 proof/frama-c/codebase/verify_mqtt_sn_will_process_body.py --run FRESH --out FRESH_CONTEXT --context
python3 proof/frama-c/codebase/verify_mqtt_sn_will_process_helpers.py --run FRESH --out FRESH_HELPERS
python3 proof/frama-c/codebase/verify_mqtt_sn_will_process_dependencies.py --run FRESH --out FRESH_FROM
python3 proof/frama-c/codebase/verify_mqtt_sn_will_process_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_mqtt_sn_will_process_native_contexts.py --run FRESH --out FRESH_TYPES
~~~
