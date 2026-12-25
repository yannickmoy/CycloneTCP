# MQTT packet-ID update: actual behavior proved, next-ID mismatch reproduced

[Evidence index](mqtt-packet-id-results.json), [annotation patch](mqtt-packet-id-annotations.patch), [caller replay](verify_mqtt_packet_id_context.py), [native setter/formatter control](verify_mqtt_packet_id_native.py).

`mqttClientSetPacketId` passes **19/19 independent WP goals** for its actual update rule, with **15 Valid combined body properties**, **18 Valid caller requirements**, and all **three From clauses**. A complete caller replay passes **7/7 supplemental goals** and all **57 selected properties**. All **14 caller controls** validate; Eva closes 12 directly and WP closes the two remaining value/preservation checks. There are no callees in the setter.

This does **not** establish that the next packet uses the requested identifier. The setter branches on the old stored ID. On success, it writes `requested - 1` if the old ID exceeds 1, and UINT16_MAX otherwise. A native test calls the actual setter and actual SUBSCRIBE formatter, linked with the actual serializers and endian functions under UBSan. With old ID 0 or 1 and request 17, the setter writes 65535 and the formatter emits ID 1. With old ID 2 or 65535, the same request emits ID 17. All calls return NO_ERROR. The test checks the encoded packet bytes, not just context metadata.

The 16 native cases combine old IDs {0, 1, 2, 65535} and requests {1, 2, 17, 65535}. Six cases disagree with the requested next ID; ten positive controls agree. This is a finite semantic counterexample, not a proof of all formatter behavior or a memory-corruption finding. The initializer's source stores old ID 0, but its complete behavior is outside this proof. No C fix was made, and this function is not registered as an unqualified success.

The contract retains all old uint16 IDs and all nonzero requested IDs. A non-NULL context requires valid storage and initialized packetId only when the request is nonzero. NULL contexts and zero requests return ERROR_INVALID_PARAMETER without writes, including a one-past context or an otherwise unwritten context with zero request. There is no artificial old-ID restriction to hide the mismatch. The only modified field is packetId; caller controls preserve arbitrary metadata and unwritten buffer/callback fields.

Declaration and definition contracts match. Native preprocessing matches the saved baseline, caller native type checks pass, and accepted inputs remain unchanged. The 29 policy tests and nine feature tests pass. Production C is unchanged. This uses Typed; the recorded Bytes-model limitations remain open.

Replay from the CycloneTCP root:

```sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/mqtt-packet-id-selection.json --target-overrides proof/frama-c/codebase/mqtt-packet-id-targets.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_mqtt_packet_id_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_mqtt_packet_id_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_mqtt_packet_id_native_context.py --run FRESH --out FRESH_NATIVE_CONTEXT
python3 proof/frama-c/codebase/verify_mqtt_packet_id_native.py --run FRESH --out FRESH_NATIVE_CONTROL
```

The main runner's unreviewed_target exit is intentional: the actual-behavior proof and demonstrated next-ID mismatch are recorded separately.
