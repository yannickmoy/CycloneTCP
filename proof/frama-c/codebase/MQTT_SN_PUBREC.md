# MQTT-SN PUBREC identifier parser

[Evidence](mqtt-sn-pubrec-results.json), [annotation patch](mqtt-sn-pubrec-annotations.patch).

**mqttSnParsePubRec remains unproved at34/38 independent goals.** The four remaining obligations concern reading/initializing the packed uint16 field, its relationship to the two source bytes, and initialization after the modular swapInt16 return. WP reports an incompatible byte-pointer/packed-structure cast and hides the pointer relationship. No complete runtime-safety or value-correctness theorem is claimed.

The original function computes size_t `length-pos`, including unsigned wrap, then accepts when the result is at least two. The contract does not impose pos<=length or length<=buffer capacity. Instead, it requires pos within or one past the byte array, and two physically present initialized bytes whenever that modular guard succeeds. Short zero/one-byte paths need no initialized payload or writable output; NULL and one-past outputs are retained. The success contract requires writable output and specifies the big-endian identifier and its initialization. No blanket separation requirement was added.

The reviewed caller partitions its arbitrary size_t length into separate call sites for0,1..2 and3..SIZE_MAX with pos1, retaining every length. This closes all three target From locations plus the helper's From location. The original joined caller included SELF in the computed output dependency across success/error paths; its two-Valid/one-Unknown result remains preserved. The refined caller passes10/12 supplemental WP goals, with103 Valid and two Unknown selected properties: exact target decoded value and the final arbitrary-length output assertion. Of fourteen caller assertions, thirteen pass combined (nine directly in Eva); one remains open. Combined output retains packed-cast/alignment model warnings and is not accepted as a proof.

The actual Common/cpu_endian.c swapInt16 implementation passes both its value and frame goals. A reviewed no-RTE exception applies to that helper: only fixed8-bit shifts/masks on uint16 values, no pointers or variable shift counts. In a separate token-identical source/header view, its declaration/definition contracts are removed and its actual body is inlined without statement contracts. Native preprocessing equality and parsed absence of the helper call/contract are checked. That replay passes28/31 goals, closing the modular output-initialization obligation while leaving the two packed-read checks and exact-value postcondition. It remains incomplete; the helper change is not a production edit or substitute stub.

Qed inspection retains31/38 goals and prints the missing packed pointer/value relationships. Region aborts in the existing signed-byte string logic before completing the function. The installed Bytes model is not silently adopted. No representation axiom, cast precondition or artificial input-domain restriction was added to force closure.

Native ASan/UBSan checks execute **2949124 calls** using the original parser and actual byte-swap helper: all65536 byte pairs, three payload positions including an odd position and the final valid pair, five logical lengths including wrapped subtraction/SIZE_MAX, and three output positions (2949120), plus four short/unwritten/NULL/one-past/read-only controls. Complete input and output-array frames are checked. Output aliases are not exhaustively tested; finite coverage does not replace the missing packed-memory proof.

One strict native caller check, production token/preprocessing equality, frozen input checks,31 policy tests and twelve feature tests pass. No executable C, installed model or new helper assumption changed.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/mqtt-sn-pubrec-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_mqtt_sn_pubrec_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_mqtt_sn_pubrec_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_mqtt_sn_pubrec_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_mqtt_sn_pubrec_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
python3 proof/frama-c/codebase/verify_mqtt_sn_pubrec_helpers.py --run FRESH --out FRESH_HELPERS
python3 proof/frama-c/codebase/verify_mqtt_sn_pubrec_body.py --run FRESH --out FRESH_BODY
~~~
