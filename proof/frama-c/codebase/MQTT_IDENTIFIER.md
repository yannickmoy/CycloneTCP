# MQTT client identifier — library-body proof, modular gap retained

`mqttClientSetIdentifier` passes **89/89 independent goals**, including 20 runtime checks, when the installed Frama-C library's `strcpy` C body is inlined with checked loop invariants. Its full caller passes **27/27**; all 116 caller preconditions and 77 caller assertions are Valid. This is a proof in an explicit library-body model, not of the native libc binary. All added proof hints are discharged in the final view.

The function remains **unreviewed** in the project. With the unchanged `strcpy` specification, the ordinary modular proof passes **40/42**: output length and output initialization remain open. The specification lacks an output-initialization guarantee. Its full caller passes 8/33 and all four dependency clauses are Valid. With the explicit copy body, three dependency clauses are Valid but the output dependency is Unknown. Extra Eva loop unrolling did not resolve it; an isolated one-character caller also leaves it Unknown. That diagnostic stopped after length one, rather than claiming validation of every length.

The contract preserves null and error cases. Both nonnull arguments require an initialized valid source string. Writable destination and separation are required only when the length is at most 23, and only for the copied ranges. Disjoint source/destination regions within the same context remain allowed. No prior output initialization is required. The rejection-only scope passes 42/42 independently and 15/15 in its caller, with both dependency clauses Valid; removing its scope makes the explicit copy-exclusion check fail.

The library-body views progressed through 73/80, 82/84 and 86/87 before reaching 89/89. Earlier successes depended on their open invariants or assertion. The final body has exactly the installed implementation's executable tokens; its copied `strcpy` declaration contract is removed so that no copy guarantee is assumed. The loop bound is specific to this caller. Existing `strlen` and string-logic models remain assumptions; no new axioms were added. Eva's unsupported `LoopEntry` annotations are discharged independently by WP. The first model experiment omitted the base driver from its explicit hash extras and is retained only as exploratory evidence; subsequent runs hash both drivers.

**90,617 original-setter native cases pass ASan/UBSan**, including all two-byte source patterns, lengths through 4,096 plus 65,536, every byte value, disjoint intracontext copies, null arguments, read-only error destinations and unwritten successful outputs. Checks cover status, copied bytes, complete initialized context frames and source preservation. A second native replay repeats those cases and checks 86,274 calls to the extracted library model body against a byte oracle. These tests do not replace the unresolved dependency proof.

Five strict caller checks, four rejected false postconditions, two rejected negative loop variants, the removed-scope control, token/body audits, 31 policy tests and 15 feature tests pass. Frozen hashes are stable. Production C/H, registry and installed models remain unchanged; all patches describe isolated candidate views. The profile enables MQTT and TLS, disables WebSocket transport, and uses the 23-byte identifier limit; the target body itself has no transport-dependent branch.

[Evidence](mqtt-identifier-results.json), [general contract](mqtt-identifier-general-second.patch), [rejection-only contract](mqtt-identifier-rejected-second.patch), [isolated library model annotations](mqtt-identifier-library-model-view.patch).

~~~sh
python3 proof/frama-c/codebase/verify_mqtt_identifier.py --run proof/frama-c/codebase/out-mqtt-identifier-baseline --out FRESH_MODULAR
python3 proof/frama-c/codebase/verify_mqtt_identifier.py --run proof/frama-c/codebase/out-mqtt-identifier-baseline --scope rejected --out FRESH_REJECTED
python3 proof/frama-c/codebase/verify_mqtt_identifier_model.py --run proof/frama-c/codebase/out-mqtt-identifier-baseline --out FRESH_MODEL_BODY
python3 proof/frama-c/codebase/verify_mqtt_identifier_native.py --run proof/frama-c/codebase/out-mqtt-identifier-baseline --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_mqtt_identifier_model_native.py --run proof/frama-c/codebase/out-mqtt-identifier-baseline --out FRESH_MODEL_NATIVE
python3 proof/frama-c/codebase/verify_mqtt_identifier_context.py --candidate FRESH_MODEL_BODY --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_mqtt_identifier_from.py --candidate FRESH_MODEL_BODY --out FRESH_FROM
~~~
