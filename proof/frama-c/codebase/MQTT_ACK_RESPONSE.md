# MQTT PUBACK, PUBCOMP and UNSUBACK receive handlers

The explicit no-callback scopes close **106/106 independent goals for PUBACK** and **105/105 each for PUBCOMP and UNSUBACK**, with both actual helper bodies. This includes all **44/43/43 runtime goals**. Each full caller passes **6/6**, all 680 caller preconditions and 76 genuine assertions are Valid, and all seven target dependency clauses validate. All three functions remain **unreviewed** for arbitrary callbacks.

The contracts preserve early exits: invalid flags need no context; short packets need no readable source bytes or initialized callback/type/state fields. A read-only position field is allowed on the short path. Successful reads require two initialized source bytes, a writable position, position at most `SIZE_MAX-2`, and source bytes separated from the position field. That separation retains the existing deserializer's caller boundary. The callback must be null only after a fitting read. Packet ID need be initialized only when the pending packet type matches; state need be writable only for a matching identifier, and old state may be unwritten.

Successful decoding advances the position by exactly two. A matching pending type and decoded ID sets `MQTT_CLIENT_STATE_PACKET_RECEIVED`; otherwise state is preserved. `remainingLen` is unused, and these handlers do not require the two decoded bytes to consume the entire packet. The fixtures include trailing bytes that need not be initialized or read.

The first PUBACK modular attempt closed **84/88**, with two strong helper-validity preconditions, one initialization and one short-path frame still open. Its caller is **8/9** because the helper contract requires a writable position even for a read-only error case. Inlining both unchanged helper bodies removes those modular restrictions. Activating the existing `CoreShift` tactic closes the signed shift check; four additional **proved** assertions expose the incoming 16-bit range, decode status, updated position and decoded identifier. They close the remaining state/frame goals. The earlier attempt that selected a strategy without invoking `tip` is retained as an unsuccessful configuration attempt.

The helper C/H contracts are omitted only in isolated views. No assumed statement contract or new axiom replaces the implementation. Saved scripts show checked `Wp.shift` transformations and validated prover children. The indirect callback call remains in the source. WP reports unsupported function-pointer validity/alignment guards and unknown callback specifications; callback exclusion is proved under the explicit precondition, not a proof of reachable arbitrary callbacks.

**1,187,100 native calls pass within the candidate scope**, including every uint16 ID across all three handlers, matching/wrong IDs and types, external and embedded byte arrays, truncation, invalid flags, read-only errors and unwritten outputs. Another **786,432 actual-callback calls** check that decoding and position advancement occur before the callback and that its packet-type/ID changes affect the later state decision. Callback position changes and clearing its own pointer are also preserved. Checks use original source bodies, ASan/UBSan, an independent byte oracle and complete initialized frames.

Separate Eva fixtures remove the target contracts and execute the real helper and callback bodies. Each validates **106 assertions**, or 318 total, including concrete function-pointer checks. These are finite callback scenarios, not a general callback certificate.

Ten strict callers and source/preprocessing/body audits pass. Nine false/state/position postconditions are rejected. The callback, arithmetic-bound and source/position separation controls pass with their guards and fail when those guards are removed. Frozen hashes are stable; policy31/features15 pass. Production C/H, registry and installed models are unchanged.

[Evidence and exact schedules](mqtt-ack-response-results.json), [PUBACK candidate](mqtt-ack-response-PubAck-proof.patch), [PUBCOMP candidate](mqtt-ack-response-PubComp-proof.patch), [UNSUBACK candidate](mqtt-ack-response-UnsubAck-proof.patch).

~~~sh
python3 proof/frama-c/codebase/verify_mqtt_ack_response_cuts.py --run proof/frama-c/codebase/out-mqtt-ack-response-baseline --implementation inlined --function PubAck --out FRESH_ACK
# Repeat with PubComp and UnsubAck.
python3 proof/frama-c/codebase/verify_mqtt_ack_response.py --run proof/frama-c/codebase/out-mqtt-ack-response-baseline --implementation modular --function PubAck --out FRESH_MODULAR
python3 proof/frama-c/codebase/verify_mqtt_ack_response_native.py --run proof/frama-c/codebase/out-mqtt-ack-response-baseline --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_mqtt_ack_callbacks_eva.py --candidate FRESH_ACK --function PubAck --out FRESH_CALLBACKS
~~~
