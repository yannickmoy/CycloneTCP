# MQTT Will-message setter — ordered writes and scoped proof

`mqttClientSetWillMessage` remains **unreviewed**. Its general modular proof passes **146/163**, and the explicit library-body diagnostic passes **236/247** at both one and ten seconds per prover; its full caller is **49/53**. A scope that excludes positive, fitting, nonnull payload copies passes **243/243 independent goals** and **49/49 caller goals**. This scoped result covers zero-length success and payload errors that still write the topic; it does not prove the general payload-copy path.

The setter copies the topic before checking the payload. A positive length with a null message returns `ERROR_INVALID_PARAMETER` even for `SIZE_MAX`. A nonnull overlong payload returns `ERROR_INVALID_LENGTH` without reading that source. Both errors leave the new topic in place while preserving metadata and payload. Length zero succeeds with a null or unused source and updates length, QoS and retain. The contract does not invent QoS or retain validation.

The candidate preserves ordered aliases. The topic source can lie in the later payload destination; the payload source can lie in the first topic destination and then receives the newly copied bytes. Only the actual copy source/destination pairs must be separate. Successful payload requirements include initial source initialization. The output clauses distinguish bytes changed by the topic copy from separated entry-state bytes. Metadata is required writable only when the function reaches those assignments.

The general gaps include `memcpy` validity/separation, copy contents/initialization and frames. WP hides the cast from the unsigned-byte payload array to the character pointer used by `memcpy`; the printed validity goal contains different uninterpreted pointer terms at the requirement and call. Both installed copy specifications also omit initialization guarantees. Inlining their unchanged installed C model bodies leaves four loop-establishment obligations open, so downstream green results remain conditional. This is a library-model diagnostic, not native libc verification.

The no-payload model closes all its added hints. Its caller validates **1,332 preconditions and 349 genuine assertions**. Eight dependency clauses are Valid and three topic-output clauses remain Unknown. Its 42 scheduled runtime goals include unreachable payload-copy checks; those are not evidence for the excluded path. The earlier null/long-topic scope passes **163/163**, caller **78/78**, with all 60 caller preconditions, five assertions and two dependencies Valid. General modular caller execution timed out at 180 seconds without a complete report.

**1,157,153 original-body native calls pass** with ASan/UBSan and an ordered byte-frame oracle: 278,784 regular, 41,472 error paths, 735,488 payload sources inside the topic buffer, 69,632 topic sources inside the future payload, 2,304 metadata-byte sources, 768 null combinations, 28,416 read-only early errors and 289 unwritten outputs. Metadata representation aliases are GCC x86_64 diagnostics; these checks do not certify arbitrary byte/word interactions in Typed.

Five strict callers, source/preprocessing audits, four rejected false postconditions and loop/scope controls are recorded. The scoped negative-variant check rejects both `strcpy` goals; its two unreachable `memcpy` goals pass vacuously. Policy31/features15 pass and frozen inputs are stable. Production C/H, registry and installed models are unchanged. The two initial annotation parse failures and all timeout/open reports are retained.

[Evidence and schedules](mqtt-will-message-results.json), [general candidate](mqtt-will-message-general-third.patch), [no-payload candidate](mqtt-will-message-no-payload-model-first.patch), [library-model annotations](mqtt-will-message-library-model-view.patch).

~~~sh
python3 proof/frama-c/codebase/verify_mqtt_will_message.py --run proof/frama-c/codebase/out-mqtt-will-message-baseline --out FRESH_MODULAR
python3 proof/frama-c/codebase/verify_mqtt_will_message.py --run proof/frama-c/codebase/out-mqtt-will-message-baseline --scope early --out FRESH_EARLY
python3 proof/frama-c/codebase/verify_mqtt_will_model_quick.py --run proof/frama-c/codebase/out-mqtt-will-message-baseline --out FRESH_MODEL
python3 proof/frama-c/codebase/verify_mqtt_will_no_payload_model.py --run proof/frama-c/codebase/out-mqtt-will-message-baseline --out FRESH_NO_PAYLOAD
python3 proof/frama-c/codebase/verify_mqtt_will_native.py --run proof/frama-c/codebase/out-mqtt-will-message-baseline --out FRESH_NATIVE
~~~
