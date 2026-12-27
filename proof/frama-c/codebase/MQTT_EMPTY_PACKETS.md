# MQTT PINGREQ and DISCONNECT formatting

Both `mqttClientFormatPingReq` and `mqttClientFormatDisconnect` remain unproved. Each closes **85/102 independent goals with the actual serializer body**, including **48/58 runtime checks**. The remaining obligations concern packed-header/flexible-array access, byte initialization, exact wire bytes and frames. No production code, installed model or general helper specification was changed.

The contracts require only the two written buffer bytes, writable packet pointer/length and a valid buffer-base pointer. They specify successful return, packet pointer at buffer+3, length two, exact C0/00 or E0/00 bytes and output initialization. Unrelated context fields and output bytes need not be initialized. The approved profile has MQTT enabled, a 1,024-byte context buffer and a five-byte maximum header.

The actual-body view omits both serializer contracts and inlines its unchanged C. Its original general loop annotations are replaced by five checked invariants for the actual zero-length calls; no statement contract or new assumption replaces the implementation. All four bitfield stores, length-byte write, conditional OR, loop and final position write remain. The full caller closes **12/12**, with 113 Valid properties, 17 Dead properties, two Unknown dependencies and one deliberately false assertion. All eight genuine caller assertions pass. This does not resolve the independent packed-memory gaps.

The final modular wrappers close **26/29 each**, including 7/8 runtime checks, while relying on the previously incomplete generic serializer contract. Earlier grouped byte frames closed 27/29; splitting the two byte dependencies introduces one additional frame automation gap. Modular caller6/6 remains qualified by the helper and dependency gaps. In both views, the length-byte dependency retains a spurious SELF term around the conditional OR; no fictitious old-byte dependency or initialization requirement was added. Packet pointers now specify both direct and indirect context dependencies.

**262,146 native wrapper calls** and **131,074 direct serializer calls** pass ASan/UBSan, exact wire/pointer/length checks and whole-object byte frames. Tests include 131,072 embedded context layouts, 16 packed offsets and uninitialized outputs. Both original source units are compiled without omissions or replacement helpers.

Eight strict caller compilations, four rejected false postconditions, parsed-body/source/preprocessing audits, stable hashes, 31 policy tests and 15 feature tests pass. Both baseline timeouts and the initial ACSL array/pointer parse failure are retained. Neither function is marked reviewed.

[Evidence](mqtt-empty-packets-results.json); [modular candidate](mqtt-empty-packets-modular-proof.patch); [actual-body candidate](mqtt-empty-packets-inlined-proof.patch).

~~~sh
python3 proof/frama-c/codebase/verify_mqtt_empty_packets.py --run proof/frama-c/codebase/out-mqtt-empty-packets-baseline --implementation modular --out FRESH_MODULAR
python3 proof/frama-c/codebase/verify_mqtt_empty_packets.py --run proof/frama-c/codebase/out-mqtt-empty-packets-baseline --implementation inlined --out FRESH_BODY
python3 proof/frama-c/codebase/verify_mqtt_empty_packets_native.py --run proof/frama-c/codebase/out-mqtt-empty-packets-baseline --out FRESH_NATIVE
~~~
