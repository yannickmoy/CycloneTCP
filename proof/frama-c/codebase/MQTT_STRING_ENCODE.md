# MQTT string serialization

[Evidence](mqtt-string-encode-results.json), [annotation and replay patch](mqtt-string-encode-annotations.patch).

`mqttSerializeString` remains **unproved generally: 64/71 independent WP goals**. All **15 direct runtime checks** pass, but two callee obligations remain, so full runtime safety is not established. The general caller proves **8/11** supplemental goals, with **156 Valid, 3 Unknown and 2 Partially proven** properties. All **six From locations** validate; twelve of fourteen genuine caller assertions are Valid.

The contract preserves the actual modular `size_t` capacity test. Error paths allow read-only cursor storage and unused NULL pointers. Success requires the actual header and copy extents and the source/destination separation needed by `memcpy`; no nonwrapping scalar bound, 65535-byte limit or cursor/output separation is imposed. The header stores may initialize an initially unwritten payload source. Cursor writes may overwrite the resulting header or payload, so byte-value posts are appropriately conditional. The native oracle observes header writes before source reads and overlays the final cursor afterward. Both contracts match; executable C is unchanged.

The first Memory-strategy attempt timed out. A direct portfolio established 59/71; its printed common runtime VCs omitted requirements declared inside the success behavior. Moving those requirements to equivalent guarded common clauses closes those runtime checks. An equivalent explicit two-byte header-source case closes its caller precondition. A scoped one-second SMT strategy now completes the full schedule at 64/71.

The seven remaining goals are `memcpy` destination validity and separation, three byte-initialization postconditions, the exact payload postcondition and one frame component. Typed signed/unsigned-byte cast warnings remain. Existing `memcpy`/string specifications and generated termination/no-exit clauses are external assumptions; no library model changed.

A separate annotation-only specialization proves **41/41** goals for every rejecting modular-capacity test, including rejecting wraparound values. Its stated caller proves **6/6** supplemental goals, seven genuine assertions, twenty precondition rows and one From clause. A false success assertion is rejected; an independently false success postcondition remains 0/1. The initial Eva-only cursor-equality gap and subsequent combined replay are both retained. Full native preprocessing and C tokens match production for the specialized views.

**6,421,512 in-contract ASan/UBSan calls** pass. They cover arbitrary byte pairs, header/source aliases, cursor/output overlap, source/cursor aliases, disjoint slices within one buffer, read-only errors, one-past zero-length sources, full-width size partitions and lengths 65535–65537. Two strict native caller checks and the 31 policy/15 feature tests pass.

Two separate out-of-contract probes show that wrapping `position + 2 + length` can bypass the capacity test: position `SIZE_MAX-1` with zero length causes an invalid header write; position zero with length `SIZE_MAX-1` reaches an invalid huge copy. Sanitizers reject both. These violate the stated access-extent requirements, are excluded from the positive count and establish no network reachability. A possible defensive guard is `n > bufferLen || bufferLen - n < 2 || stringLen > bufferLen - n - 2`; no executable fix was applied.

Replay from CycloneTCP using `PROFILE=proof/frama-c/codebase/out-mqtt-string-encode-second` and fresh output directories:

~~~sh
python3 proof/frama-c/codebase/verify_mqtt_string_encode_context.py --run PROFILE --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_mqtt_string_encode_errors.py --run PROFILE --out FRESH_ERRORS
python3 proof/frama-c/codebase/verify_mqtt_string_encode_native.py --run PROFILE --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_mqtt_string_encode_native_contexts.py --run PROFILE --out FRESH_TYPES
~~~

Independent runner selection: `mqtt-string-encode-selection.json`. Exact commands, tool versions, frozen hashes, earlier attempts and negative controls are retained. The target stays unreviewed. Each matching contract has ten common requires, two behaviors, four assigns/From clauses expanding to six locations, and eleven ensures; other termination/frame-scope metadata are in the evidence.
