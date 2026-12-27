# MQTT PUBREC/PUBREL response generation

The general proofs remain open: **311/329 for PUBREC** and **305/323 for PUBREL**, including runtime scores **127/137** and **126/136**. Both functions remain **unreviewed**. Packed-header memory/functional obligations and one output-header dependency per target remain unresolved. The initial 180-second general attempts are preserved; the quoted schedules use fresh longer replays of the unchanged proof commands and sources.

Each full caller passes **12/12**. All 2,501 target preconditions and 410 genuine caller assertions validate. Seventeen target dependencies validate; the two `buffer[3..4]` clauses remain Unknown. These caller results do not replace the missing independent proofs.

The early-rejection scopes in the ordinary 1024-byte profile close **329/329 for PUBREC** and **323/323 for PUBREL**, with callers **58/58** and **57/57**. Separate explicit buffer profiles close **319/319 for PUBREC at size 1** and **315/315 for PUBREL at size 6**, each with caller **7/7**. Packed-header paths are unreachable in these scopes, so their scheduled checks are vacuous. The scopes establish their stated error behavior rather than successful response generation.

PUBREC expects QoS 0 and generates PUBREL; PUBREL expects QoS 1 and generates PUBCOMP. Invalid flags allow a null context. A short identifier allows a null source and a read-only position field. A fitting read consumes two initialized bytes, separate from the position field, and advances the position by two. The candidate excludes a callback only on that fitting path. Output fields need writability only for successful formatting; old outputs may be unwritten.

Successful formatting sets the outgoing pointer to `buffer+3`, length to four, position to zero and state to `MQTT_CLIENT_STATE_SENDING_PACKET`. PUBREC sets the pending type to PUBREL; PUBREL preserves it, even when it was unwritten. The identifier comes from the saved decoded value, including when incoming bytes overlap the output header/data. The contract does not impose input/output buffer separation. `remainingLen` is unused and trailing bytes are ignored. With buffers below seven bytes, formatting returns overflow after the input position has already advanced; it makes no further writes under the no-callback scope.

The modular PUBREC attempt is **107/112**, with caller **8/9**, and assumes a formatter candidate whose own packed-header proof remains open. Actual-body views omit the C/H contracts for the formatter, decoder, two serializers and state helper, then inline their original code. Four decoded-value assertions are proved. Five specialized header invariants are checked rather than assumed; any open obligation still conditions dependent results. No new axiom or assumed statement contract replaces a body.

**6,702,856 scoped native calls** pass over buffer sizes 1, 6, 7 and 1024, plus **2,097,152 separate callback calls**. They cover every uint16 identifier, external/embedded input, overlap with outgoing bytes, truncation, invalid flags, read-only errors and partially initialized fields. Checks use original C, ASan/UBSan, an independent byte oracle and complete initialized frames. Counts include overlapping input groups.

Separate Eva fixtures remove the target contracts and four target hints and validate **876 callback assertions** across default and small-buffer profiles. Callbacks see the decoded identifier and advanced position. Input-byte mutations do not alter the saved identifier. Successful formatting overwrites packet redirection and position markers; formatting failure preserves callback mutations. PUBREC replaces a callback's pending type, while PUBREL preserves it. These finite scenarios do not establish an arbitrary-callback contract. WP's unsupported function-pointer validity/alignment guards remain outside the no-callback proof.

Thirteen strict callers, source/preprocessing/body audits, thirteen negative controls and seven positive guard controls pass. Incorrect result, position and wire claims are rejected. Callback, arithmetic, separation and early-formatter guards are checked with removals; small-buffer header exclusion fails when only the macro is changed to seven. Frozen hashes are stable; policy31/features15 pass. Production C/H, registry and installed models are unchanged.

[Evidence, exact schedules and candidate patches](mqtt-qos2-response-results.json).

~~~sh
python3 proof/frama-c/codebase/verify_mqtt_qos2_response.py --run proof/frama-c/codebase/out-mqtt-qos2-response-baseline --implementation inlined --function PubRec --out FRESH_PUBREC
python3 proof/frama-c/codebase/verify_mqtt_qos2_response_replay.py --candidate FRESH_PUBREC --out FRESH_LONG
# Repeat with PubRel; use --scope short or --buffer-size 1/6 for explicit error scopes.
python3 proof/frama-c/codebase/verify_mqtt_qos2_response_native.py --run proof/frama-c/codebase/out-mqtt-qos2-response-baseline --buffer-size 1024 --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_mqtt_qos2_callbacks_eva.py --function PubRec --candidate FRESH_PUBREC --out FRESH_CALLBACKS
~~~
