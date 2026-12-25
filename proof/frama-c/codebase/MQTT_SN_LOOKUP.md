# MQTT-SN topic identifier lookups

[Evidence](mqtt-sn-lookup-results.json), [annotation patch](mqtt-sn-lookup-annotations.patch).

mqttSnClientFindTopicId passes **31/31 independent WP goals** and mqttSnClientFindPredefTopicId passes **47/47**, 78 total. Both are registered. Caller replays close **33/33 supplemental goals and all 198 selected properties**, with no Dead properties. All five From clauses validate. Caller assertions: {'Valid': 26, 'Unknown': 3} directly from Eva; the complete replays close all remaining Unknown assertions.

The contracts specify earliest-match selection or NULL. Identifier zero returns NULL without reading the context, allowing NULL or one-past contexts on that branch. The embedded table returns an address inside the context without reading or initializing the name payload. For predefined topics, only the first matching pointer must be initialized and NULL or an object/one-past pointer. Later duplicate names and payload bytes may be unwritten. A zero predefined count does not read the table pointer, so even an unwritten pointer is allowed. No valid-string guarantee is invented.

Both functions terminate over their complete declared domains. The embedded table has its configured fixed size (10). The predefined count and index are both unsigned uint_t; when the count is UINT_MAX, the loop exits at that value before an increment can wrap. The contract does not cap that count or execute an enormous table in native controls.

Native ASan/UBSan checks execute **458,757 actual calls**. They exercise every uint16 key against three embedded-table patterns and four predefined-table lengths (0, 1, 3, 7), plus zero-ID NULL/one-past contexts and an empty one-past table. A reverse traversal independently selects the earliest match. Duplicate names, NULL and one-past returned pointers are included; complete context and external-table byte comparisons verify the tested frames. The formal contracts establish no writes universally under their preconditions.

The first embedded caller replay left only the harness termination clause open: its initialization loop had no variant. Adding a checked bound, frame and variant to that harness loop closes the retry. Production contracts and executable C were unchanged by this refinement. Initial failed evidence is retained. The predefined caller passed on the first attempt.

Two strict native caller type checks, native preprocessing equivalence, stable-input checks, 30 policy tests and 11 feature tests pass. Typed memory and installed models are recorded; no installed model changed and neither selected function calls a helper. Existing contract-merge/frame warnings concern the unrelated mqttSnClientGenerateMessageId and do not certify that function. Generic unsupported alignment/function-pointer checks are retained; the selected independent runs have no incompatible cast, union, flexible-array or implicit separation warning.

Replay from the CycloneTCP root into fresh directories (complete the first command before the others):

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/mqtt-sn-lookup-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_mqtt_sn_lookup_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_mqtt_sn_lookup_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_mqtt_sn_lookup_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXT
python3 proof/frama-c/codebase/verify_mqtt_sn_lookup_native.py --run FRESH --out FRESH_NATIVE
~~~
