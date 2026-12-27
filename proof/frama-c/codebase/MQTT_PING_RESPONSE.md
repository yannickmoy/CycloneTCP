# MQTT PINGRESP — conditional proof and callback order

`mqttClientProcessPingResp` passes **32/32 independent goals**, including all 11 scheduled runtime checks, **under an explicit no-callback precondition for valid flags**. Its caller passes **6/6**, all 372 caller preconditions and 170 genuine assertions are Valid, and all four target dependency clauses validate. The function remains **unreviewed** because this does not cover arbitrary registered callbacks.

Invalid DUP, QoS or RETAIN flags return `ERROR_INVALID_PACKET` before any context dereference, so the contract permits a null context there. With valid flags it requires readable, initialized callback and packet-type fields and a null callback. The state field need be writable only for a pending PINGREQ; that path sets `MQTT_CLIENT_STATE_PACKET_RECEIVED`. Other valid-flag cases return success without writes and allow read-only contexts. Old output state need not be initialized. `remainingLen` is unused: nonzero values are accepted and it is absent from the dependency clauses.

The actual-body proof removes only `mqttClientChangeState`'s C/H contracts and inlines its unchanged assignment. Its ordinary modular counterpart closes **37/38**, with the original helper's whole-context validity requirement still open; caller **8/8** is conditional on that gap. The indirect callback call remains in the parsed body. WP reports unknown/missing callback-call specifications and unsupported function-pointer validity/alignment guards. The explicit null requirement makes that call unreachable; these results do not prove a reachable indirect call safe.

**459,685 native calls pass within the candidate scope**, covering valid and invalid flags, all 65,535 nonzero 16-bit QoS values, null early exits, read-only idle contexts and partially initialized outputs. A separate **786,432 actual-callback calls** exercise observation, changing packet type to PINGREQ, changing it away, clearing the callback pointer and changing packet position. The whole-frame oracle checks one callback invocation, observation before the state update and the state decision after callback mutations. Lengths zero, one and `SIZE_MAX` are included.

An independent Eva fixture removes the target contract and runs the actual target, state helper and four callback bodies. All **55 assertions** pass across 24 callback scenarios and seven null/invalid-flag cases; its function-pointer validity check is Valid. This is concrete callback evidence, not a proof for arbitrary user callbacks.

Four strict callers, source/preprocessing audits and stable input hashes are recorded. False postconditions, an incorrect received state and a purported nonzero-length rejection all fail as expected. Callback exclusion passes with the null requirement and fails when it is removed. An initial audit stopped on Frama-C's pretty-printed whitespace/indirect-call syntax; the corrected audit and original failure are both retained. Policy31/features15 pass. Production C/H, registry and installed models are unchanged.

[Evidence and schedules](mqtt-ping-response-results.json), [actual-body candidate](mqtt-ping-response-inlined-first.patch), [modular candidate](mqtt-ping-response-modular-first.patch).

~~~sh
python3 proof/frama-c/codebase/verify_mqtt_ping_response.py --run proof/frama-c/codebase/out-mqtt-ping-response-baseline --implementation inlined --out FRESH_BODY
python3 proof/frama-c/codebase/verify_mqtt_ping_response.py --run proof/frama-c/codebase/out-mqtt-ping-response-baseline --implementation modular --out FRESH_MODULAR
python3 proof/frama-c/codebase/verify_mqtt_ping_response_native.py --run proof/frama-c/codebase/out-mqtt-ping-response-baseline --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_mqtt_ping_callbacks_eva.py --candidate FRESH_BODY --out FRESH_CALLBACKS
~~~
