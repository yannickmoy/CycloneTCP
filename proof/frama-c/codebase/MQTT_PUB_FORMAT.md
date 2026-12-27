# MQTT publication acknowledgements — fixed wire format and buffer boundaries

`mqttClientFormatPubAck`, `mqttClientFormatPubRec`, `mqttClientFormatPubRel` and `mqttClientFormatPubComp` remain **unreviewed** in the normal 1,024-byte profile. Each closes **128/146 independent goals** with both actual serializer bodies, including **77/87 runtime checks**. Remaining goals concern packed-header/flexible-array accesses, exact byte contents, initialization and frames. The grouped actual-body attempt timed out at 180 seconds without a complete independent report; the four fresh individual schedules are complete.

Each contract requires only a valid buffer-base pointer, writable bytes 3–6, and writable packet pointer/length. Outputs need not be initialized. Successful output is four bytes: `40 02 idHi idLo`, `50 02 idHi idLo`, `62 02 idHi idLo`, or `70 02 idHi idLo`; the packet pointer is buffer+3 and its length is four. The ID is passed by value.

The actual-body views omit both C/H contracts of `mqttSerializeShort` and `mqttSerializeHeader`, inline their unchanged source, and retain every header-bitfield store, length-byte write and loop. Five checked header-loop invariants specialize its calls to a remaining length of two. No assumed statement contract replaces either helper. The ordinary modular runs close **49/52** for PUBACK/PUBREC/PUBREL and **48/52** for PUBCOMP; they remain conditional on the still-unreviewed generic header serializer.

Each individual full caller is **8/9**, and the aggregate is **26/30**. The residual target postconditions specify the two packet-ID bytes. All 96 aggregate caller preconditions and 160 genuine caller assertions are Valid, but that does not replace the missing independent proofs. Sixteen target dependency clauses are Valid and eight remain Unknown: each formatter's result and length byte. Helper dependency rows are counted separately.

**Explicit buffer sizes 1 and 6 pass 140/140 goals per formatter**, or 560/560 per profile. The first short serializer returns `ERROR_BUFFER_OVERFLOW` before writing any context bytes. These contracts require only the buffer-base pointer and allow read-only contexts. All later header/write obligations are unreachable; their scheduled runtime checks are not success-path evidence. Each profile's caller passes **2/2**, with 32 preconditions, 64 assertions and all four dependencies Valid. Changing the control's buffer macro to seven makes all four header-unreachability claims fail, as expected.

The native suites exercise **786,432 default-profile formatter calls**, covering every uint16 ID in ordinary, embedded and unwritten contexts. They also check 1,048,576 direct short serializations and 16,384 header serializations at 16 packed offsets. A further **5,767,168 formatter calls** cover configured sizes 1–7 and 1024, including read-only error contexts for every ID at sizes 1–6. The default profile repeats some earlier cases; these are call counts, not disjoint input counts. The oracle uses division/remainder for ID bytes, exact pointer/length checks and whole initialized frames. ASan/UBSan pass with both original source units and no stubs.

Eight strict callers, twelve rejected false postconditions, eight rejected negative variants, four positive/negative scope controls, source/preprocessing audits and stable input hashes are recorded. Policy31/features15 pass. Production C/H, registry and installed models are unchanged; no scoped result was promoted to a general proof.

[Evidence and exact schedules](mqtt-pub-format-results.json), [actual-body candidate](mqtt-pub-format-inlined-first.patch), [modular candidate](mqtt-pub-format-modular-first.patch), [small-buffer candidate](mqtt-pub-format-small-one.patch).

~~~sh
python3 proof/frama-c/codebase/verify_mqtt_pub_format.py --run proof/frama-c/codebase/out-mqtt-pub-format-baseline --implementation modular --out FRESH_MODULAR
python3 proof/frama-c/codebase/verify_mqtt_pub_format_individual.py --run proof/frama-c/codebase/out-mqtt-pub-format-baseline --implementation inlined --function PubAck --out FRESH_ACK
# Repeat individual proof with PubRec, PubRel and PubComp.
python3 proof/frama-c/codebase/verify_mqtt_pub_format_buffers.py --run proof/frama-c/codebase/out-mqtt-pub-format-baseline --implementation inlined --buffer-size 1 --out FRESH_SMALL
# Repeat small-buffer proof with size 6.
python3 proof/frama-c/codebase/verify_mqtt_pub_format_native.py --run proof/frama-c/codebase/out-mqtt-pub-format-baseline --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_mqtt_pub_format_buffers_native.py --run proof/frama-c/codebase/out-mqtt-pub-format-baseline --out FRESH_BUFFERS_NATIVE
~~~
