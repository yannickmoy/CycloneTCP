# MQTT-SN client DISCONNECT handler

[Evidence](mqtt-sn-disconnect-handler-results.json), [annotation patch](mqtt-sn-disconnect-handler-annotations.patch).

`mqttSnClientProcessDisconnect` remains independently open: **24/25 modular goals**, with parser-return initialization unresolved. Inlining the actual parser gives **51/53 goals**, with packed two-byte initialization/access unresolved; 21 runtime/initialization goals are included. Neither result closes the independent [parser investigation](MQTT_SN_DISCONNECT.md).

The actual-parser caller view passes **9/9 supplemental WP goals and all 156 selected properties**, including all 20 caller assertions and 22 handler runtime properties generated before Eva (including pointer alignment). The actual swapInt16 helper separately passes its two goals. The combined result is accepted only for this stated context and body view. The modular-parser caller still has 14/15 goals and 187 Valid/one Unknown property: the unused exact decoded-duration postcondition in the parser. Its unresolved postcondition is not assumed to establish the actual-body context result.

The handler preserves the parser's full unsigned length subtraction domain. A difference of one returns INVALID_LENGTH and permits NULL/one-past/unwritten client storage. Every other difference sets the state to DISCONNECTING; the old state and unrelated fields need not be initialized. A pair is physically readable and initialized only when its branch reads it. No context/message separation is required. The caller covers all byte values, full size_t lengths, all uint32 old states, unwritten fields, one-past payload formation, and a message embedded in the same context. The handler ignores the optional duration value.

An isolated matched experiment compared the original state frame and a semantically redundant frame guarded by the accepted behavior's own condition. With the same two-second ordinary portfolio, the original gave 13/15 goals, 183 Valid/two Unknown/three partial properties; the guarded version gave 14/15, 187 Valid/one Unknown and closed every caller assertion. This guard was adopted in both declaration and definition, followed by full independent, dependency, body, caller and native replay. No requirement or executable instruction changed.

All three handler From clauses pass. Native ASan/UBSan checks pass **1,966,085 calls**: all 65,536 byte pairs at three positions, five logical lengths including wrap/SIZE_MAX, separate and embedded message layouts, complete context/message frames, and five NULL/one-past/fresh-state/read-only controls. Old states span all 32 bit positions but are not exhaustively enumerated natively. A genuine truncated-path frame assertion passes and a deliberately false initialization assertion is rejected.

Typed still warns about the packed pointer cast and lacks WP translation of alignment; in the accepted caller view the alignment properties are Valid from Eva. This contextual evidence does not establish a universal mixed-memory model or arbitrary alias-layout theorem. The helper uses actual Common code; no libc/model repair or executable C change was made. Native caller checks, preprocessing/token equality, frozen input checks, 31 policy tests and 14 feature tests pass. Registry `reviewed` remains false.

The helper replay driver was first run from an ignored diagnostic path, then copied verbatim to its maintained path and replayed there. Other results remain source-bound; adding this replay script does not recertify older runs.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/mqtt-sn-disconnect-handler-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_mqtt_sn_disconnect_handler_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_mqtt_sn_disconnect_handler_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_mqtt_sn_disconnect_handler_body.py --run FRESH --out FRESH_BODY
python3 proof/frama-c/codebase/verify_mqtt_sn_disconnect_handler_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_mqtt_sn_disconnect_handler_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
python3 proof/frama-c/codebase/verify_mqtt_sn_disconnect_handler_helpers.py --run FRESH --out FRESH_HELPERS
python3 proof/frama-c/codebase/verify_mqtt_sn_disconnect_handler_body.py --run FRESH --out FRESH_BODY_CONTEXT --context
~~~
