# MQTT SUBACK receive handling

The explicit no-callback scope passes **256/256 independent goals**, including all **76 runtime goals**, with the three original helper bodies. The full caller passes **6/6**; all 4,025 target preconditions, 449 genuine caller assertions and 14 target dependency clauses validate. Arbitrary callbacks remain outside this proof, so the function remains **unreviewed** in the registry.

The contract describes partial updates precisely. A missing identifier leaves the position unchanged. A missing return-code byte leaves it advanced by two. A complete read advances it by three even when trailing bytes or an invalid return code cause rejection. Codes 0, 1, 2 and 128 return success; a matching pending SUBSCRIBE identifier also records that code and sets `MQTT_CLIENT_STATE_PACKET_RECEIVED`. `remainingLen` is unused. Output state and stored code need not be initialized before a matching update.

The 25 conditional requirements preserve early errors with a null context for bad flags, a null source for first truncation, and a read-only position on that truncation path. Source readability and initialization are required only for consumed bytes. Arithmetic bounds protect both decoder additions. Source bytes must be separate from the position field; the third-byte requirement protects its value across the first decoder's write. Callback/type/ID/output requirements apply only on paths that use those fields. Callback exclusion applies only after complete valid parsing.

The ordinary modular proof remains **221/226**, with a stronger deserializer write requirement on an error path, the state helper's whole-context requirement, initialization and frame goals open. Its caller is **8/9**; one read-only fixture assertion is Dead after the unsatisfied helper precondition. Inlining the unchanged byte, short and state helper bodies closes these gaps. Eight additional assertions are all proved. The existing `CoreShift` tactic is actually invoked through `tip`, with checked `Wp.shift` children. No new axiom or assumed statement contract replaces a body.

**1,724,849 native calls** pass within the candidate scope, including every uint16 identifier with all four accepted codes, all 256 codes, truncation, trailing bytes, invalid flags, read-only errors and unwritten output fields. Another **1,048,576 calls** exercise four actual callbacks. They confirm that callbacks see the advanced position and can affect the later type/ID match; the handler stores its locally decoded code after the callback. These are counts of calls, including overlapping input groups.

A separate Eva fixture removes the target contract and all eight hints, executes the real helpers and known callback bodies, and validates **270 assertions**. Its concrete function-pointer checks pass. This finite callback evidence does not establish a general callback contract. WP's unsupported function-pointer validity/alignment guards and unknown callback specifications remain explicitly outside the no-callback certificate.

A separate **512-case native alias diagnostic** demonstrates why third-byte separation matters on GCC x86_64 little-endian object representations. When the third source byte aliases the first byte of `packetPos`, decoding the identifier changes that return-code byte before it is read. Initial position 0 changes code 0 to 2; initial position 1 changes accepted code 1 to rejected code 3; initial position 126 changes rejected code 126 to accepted code 128. Twelve cases change acceptance and two change an accepted code. These cases are outside the candidate contract and are a platform-specific diagnostic, not a general alias proof.

Four strict callers, source/preprocessing/body audits, seven negative controls and three positive guard controls pass. The negatives reject false results, incorrect stored code, incorrect partial position, rejection of code 128, and removal of callback/arithmetic/separation guards. Frozen hashes are stable; policy31/features15 pass. Production C/H, registry and installed models are unchanged.

[Evidence and schedules](mqtt-suback-response-results.json), [actual-helper candidate](mqtt-suback-response-inlined-first-proof.patch), [modular candidate](mqtt-suback-response-modular-first-proof.patch).

~~~sh
python3 proof/frama-c/codebase/verify_mqtt_suback_response.py --run proof/frama-c/codebase/out-mqtt-suback-response-baseline --implementation inlined --out FRESH_SUBACK
python3 proof/frama-c/codebase/verify_mqtt_suback_response_native.py --run proof/frama-c/codebase/out-mqtt-suback-response-baseline --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_mqtt_suback_callbacks_eva.py --candidate FRESH_SUBACK --out FRESH_CALLBACKS
python3 proof/frama-c/codebase/verify_mqtt_suback_alias_native.py --run proof/frama-c/codebase/out-mqtt-suback-response-baseline --out FRESH_ALIAS
~~~
