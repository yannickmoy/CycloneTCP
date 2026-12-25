# MQTT-SN PUBREL, PUBCOMP and UNSUBACK

[Evidence](mqtt-sn-id-replies-results.json), [annotation patch](mqtt-sn-id-replies-annotations.patch).

Each parser remains unproved at **34/38 independent goals** (102/114 total). Each has twelve runtime/initialization checks. The four open goals concern packed uint16 read initialization/access, the exact big-endian byte value, and output initialization after the modular swapInt16 return. Typed reports an incompatible byte-pointer/packed-structure cast. No complete safety or functional-correctness theorem is claimed.

Every function received its own independent and caller replay, checked against its own packed payload type. A token-normalized body comparison shows these three parsers and PUBREC have the same structure; this is supporting review evidence, not inherited proof. PUBREC's prior actual-helper-body and Region experiments are documented separately and are not counted as new certificates for these functions.

The contracts retain full size_t length-pos wrap, without pos<=length or length<=buffer restrictions. They require two initialized physically present bytes and writable output only when the modular subtraction is at least two. Short paths retain NULL/one-past output and unread payload. No blanket separation was added. Exact numeric big-endian value and output initialization remain stated postconditions.

Each full-domain caller partitions its arbitrary length at separate call sites. All three target From locations pass for every function (nine total); the actual swap helper's From location also passes. Each caller has 10/12 supplemental WP goals and 103 Valid/two Unknown selected properties. Thirteen of fourteen caller assertions pass combined; nine pass directly in Eva. Exact decoded value remains unresolved, and packed/alignment model warnings prevent combined acceptance.

The actual Common swapInt16 helper passes its two goals once in the shared feature profile. Its reviewed no-RTE exception covers only fixed 8-bit shifts and masks on uint16 input, without pointer access or variable shifts.

ASan/UBSan native checks pass **2949124 calls per parser, 8847372 total**: all 65536 byte pairs, three payload positions including odd alignment and the final pair, five logical lengths including SIZE_MAX/wrapped subtraction, three output positions, plus four short/unwritten/NULL/one-past/read-only controls. Complete input/output-array frames are checked. Finite tests do not establish all output-alias layouts or replace the missing proof.

Three strict native caller checks, production token/preprocessing equality, frozen input checks, 31 policy tests and twelve feature tests pass. Executable C and installed models remain unchanged.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/mqtt-sn-id-replies-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_mqtt_sn_id_replies_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_mqtt_sn_id_replies_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_mqtt_sn_id_replies_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_mqtt_sn_id_replies_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
python3 proof/frama-c/codebase/verify_mqtt_sn_id_replies_helpers.py --run FRESH --out FRESH_HELPERS
~~~
