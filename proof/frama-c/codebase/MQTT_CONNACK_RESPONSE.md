# MQTT CONNACK receive handling

The explicit no-callback scope passes **201/201 independent goals**, including all **60 runtime goals**, with the original byte-decoder and state-helper bodies. The full caller passes **6/6**; all 1,716 target preconditions, 206 genuine caller assertions and 11 target dependency clauses validate. Arbitrary callbacks remain outside this proof, so the function remains **unreviewed** in the registry.

The contract captures partial reads and refusal behavior. A missing first byte leaves the position unchanged. A missing return-code byte leaves it advanced by one. Two successful reads leave it advanced by two, including when a nonzero code returns `ERROR_CONNECTION_REFUSED`. Code zero returns success and changes state to `MQTT_CLIENT_STATE_PACKET_RECEIVED` only for a pending CONNECT. Every acknowledgement-flags byte is accepted by this implementation; `remainingLen` is unused and trailing bytes are ignored.

The 22 conditional requirements preserve invalid-flags calls with a null context and first-truncation calls with a null source or read-only position. Consumed bytes need initialization and readability; position bounds protect both additions. Separation of the second byte from the position field preserves the return code across the first decoder write. Callback exclusion is required after two fitting reads, including refusal cases. Packet type need be initialized only for code zero, and state writable only for a matching CONNECT. Old state may be unwritten.

The ordinary modular proof remains **166/171**, with helper validity, initialization and frame goals open. Its caller is **8/9**; one read-only fixture assertion is Dead after the unsatisfied decoder precondition. Inlining the unchanged helper bodies closes these gaps. Seven additional assertions are all proved. No assumed statement contract or new axiom replaces the implementation.

**537,265 native calls** pass within scope, covering every pair of acknowledgement flags and return code across matching/wrong types, external/internal buffers, exact/trailing lengths, truncation, invalid flags, read-only contexts and unwritten output fields. Another **524,288 calls** exercise four actual callbacks with every flag/code pair and both pending types. These are counts of calls, including overlapping input groups.

A separate Eva fixture removes the target contract and seven hints, executes the real helpers and known callback bodies, and validates **267 assertions**. Callbacks run before refusal is returned. Their packet-type changes affect a successful state update; changing the input return-code byte does not change the already decoded local decision. Callback position/length markers survive. Concrete function-pointer checks pass, but these finite scenarios do not prove a general callback contract. WP's unsupported function-pointer validity/alignment guards and unknown callback specifications remain outside the no-callback certificate.

Four strict callers, source/preprocessing/body audits, nine negative controls and three positive guard controls pass. Incorrect claims about state, partial position, refusals, acknowledgement flags and trailing length are rejected. Callback, arithmetic and separation controls pass with their guards and fail after removal. Frozen hashes are stable; policy31/features15 pass. Production C/H, registry and installed models are unchanged.

[Evidence and schedules](mqtt-connack-response-results.json), [actual-helper candidate](mqtt-connack-response-inlined-first-proof.patch), [modular candidate](mqtt-connack-response-modular-first-proof.patch).

~~~sh
python3 proof/frama-c/codebase/verify_mqtt_connack_response.py --run proof/frama-c/codebase/out-mqtt-connack-response-baseline --implementation inlined --out FRESH_CONNACK
python3 proof/frama-c/codebase/verify_mqtt_connack_response_native.py --run proof/frama-c/codebase/out-mqtt-connack-response-baseline --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_mqtt_connack_callbacks_eva.py --candidate FRESH_CONNACK --out FRESH_CALLBACKS
~~~
