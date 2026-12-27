# MQTT authentication — alias overwrite and conditional proof

**The original setter can overwrite the Will topic after both input length checks succeed.** In the recorded case, an external username has length 16 and the password source initially has length 7 inside the context. Copying the username lengthens that password source to 23. The second copy writes 24 bytes into the 17-byte password array and clears `settings.willMessage.topic[0]`. The setter returns `NO_ERROR`.

The native diagnostic covers 272 cases: 136 oversized password copies, including 55 that alter the named Will-topic field. It uses the original production body and a GCC x86_64 object-representation alias fixture. ASan/UBSan do not detect this intra-object overwrite; explicit byte-frame checks do. Eva independently reproduces the effect with the installed copy model body and no assumed target/copy postconditions. All eight other preconditions, the initial lengths, violated stability separation, success return, grown password and changed topic are Valid (13 assertions). The counterexample's native configuration preprocesses identically to this batch's profile.

The proposed contract requires the password source, including its terminator, to be separate from the bytes written by the first username copy. This is a material caller requirement that excludes the failing case. Other separation is required only for the actual `strcpy` calls. Safe ordered aliases remain allowed: the username source may lie in the password destination, because it is consumed before that destination is changed. Both inputs may share storage, and a password source may occupy an untouched tail of the username buffer. Output guarantees refer to entry-state source bytes.

With that contract, the explicit library-body proof passes **201/201 independent goals**, including all 40 runtime checks. Its full caller passes **61/61**, with 297 caller preconditions and 90 genuine caller assertions Valid. Every added invariant, assertion and variant is discharged. The final ten-second proof budget and checked byte/terminator/prefix assertions close the username-length goal; the earlier five-second run passed 195/197 and the preceding ten-second view passed 196/197.

The function remains **unreviewed** in the project. Its ordinary modular proof passes **82/89**, and three dependency clauses remain Unknown with the explicit copy body: the successful result and both outputs. The explicit body is the installed Frama-C `strcpy` model, with unchanged executable tokens and its declaration contract omitted. Existing `strlen` and string-logic models remain in use. This verifies that model under the stated contract, not the native libc binary. Production C/H, registry and installed models are unchanged; no fix was applied.

The rejection-only scope passes **80/80** and **20/20** in its caller, with 120 caller preconditions, 12 assertions and all three dependency clauses Valid. It preserves null cases and the early overlong-username exit, which does not inspect the password string. Both ordinary full-caller attempts timed out after 180 seconds without complete reports.

**170,545 native cases pass under the proposed stability contract**, covering the length grid, safe ordered/interior/shared aliases, all null combinations, one-byte password objects on early exits, read-only error destinations and unwritten successful outputs. Checks compare entry-state contents, exact return codes, unchanged sources where applicable and complete initialized context frames.

The evidence retains unsuccessful refinements and controls. One exploratory frame invariant omitted the changing local loop counter from its exception; that view is discarded and contributes no accepted proof claims. The final invariant excludes that counter. An earlier model preservation control remained unproved at one second; the modular positive control passed, and removing the stability requirement was rejected in both modular and model views. Final nonempty-success false postconditions and negative loop variants are rejected. Five strict callers, token/body audits, 31 policy tests and 15 feature tests complete the recorded checks. All frozen hashes are stable; unsupported alignment guards are not counted as verified.

[Evidence and annotation counts](mqtt-auth-info-results.json), [final candidate](mqtt-auth-info-model-sixth.patch), [rejection-only candidate](mqtt-auth-info-rejected-first.patch), [isolated library model annotations](mqtt-auth-info-library-model-view.patch).

~~~sh
python3 proof/frama-c/codebase/verify_mqtt_auth_info_refined.py --run proof/frama-c/codebase/out-mqtt-auth-info-baseline --out FRESH_MODULAR
python3 proof/frama-c/codebase/verify_mqtt_auth_info.py --run proof/frama-c/codebase/out-mqtt-auth-info-baseline --scope rejected --out FRESH_REJECTED
python3 proof/frama-c/codebase/verify_mqtt_auth_info_model_final.py --run proof/frama-c/codebase/out-mqtt-auth-info-baseline --out FRESH_MODEL
python3 proof/frama-c/codebase/verify_mqtt_auth_native.py --run proof/frama-c/codebase/out-mqtt-auth-info-baseline --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_mqtt_auth_alias_named.py --run proof/frama-c/codebase/out-mqtt-auth-info-baseline --out FRESH_ALIAS_NATIVE
python3 proof/frama-c/codebase/verify_mqtt_auth_alias_eva.py --candidate FRESH_MODEL --out FRESH_ALIAS_EVA
~~~
