# MQTT-SN DISCONNECT optional duration

[Evidence](mqtt-sn-disconnect-results.json), [annotation patch](mqtt-sn-disconnect-annotations.patch).

The original parser remains open at **51/55 independent goals**, including fourteen runtime/initialization checks. Four goals remain: packed-word initialization/access, the exact decoded duration, and output initialization after the modular swap return. Typed warns about the byte-pointer to packed-structure cast. Empty-payload success and one-byte failure obligations pass.

The contract preserves the actual three branches: a zero unsigned length difference writes duration zero; a difference of one returns INVALID_LENGTH without accessing output; larger differences decode two physically available initialized bytes. Full size_t subtraction wrap is retained. The position must allow the pointer formation that occurs before the guard; a one-past payload pointer is allowed on both non-reading branches. Output need not be initialized on entry. NULL and one-past output remain allowed on the failure branch. No source/output separation is imposed; native and caller checks use disjoint output storage and do not establish every contract-allowed alias layout.

Inlining the actual Common swapInt16 body in an annotation-only isolated view gives **42/45 goals**: output initialization closes, while packed read initialization/access and exact byte decoding remain open. The actual swap helper separately passes its two goals, with the reviewed fixed-shift no-direct-RTE exception. No installed model, maintained helper contract, or executable C was changed.

The corrected caller gives **10/12 supplemental WP goals, 134 Valid and two Unknown selected properties**. Eighteen of nineteen assertions pass combined; fourteen pass directly in Eva. All five target From clauses pass. The original caller's ACSL sizeof syntax caused a parse failure; that evidence is retained. The maintained caller fixes only those parentheses and is explicitly substituted and hashed in new companion runs. The independent target input is unchanged.

ASan/UBSan checks pass **2,949,127 calls**: all 65,536 pairs at three positions including odd alignment and the final pair, five logical lengths including wrap/SIZE_MAX, three output positions, complete input/output frames, and seven absent/truncated/unwritten/NULL/one-past/read-only controls. A separate empty-path control verifies the genuine result and rejects a deliberately false output value.

Native caller type checks, executable preprocessing equality, frozen input checks, 31 policy tests and 14 feature tests pass. Neither independent nor combined acceptance is claimed. Historical earlier records remain bound to their own inputs.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/mqtt-sn-disconnect-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_mqtt_sn_disconnect_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_mqtt_sn_disconnect_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_mqtt_sn_disconnect_body.py --run FRESH --out FRESH_BODY
python3 proof/frama-c/codebase/verify_mqtt_sn_disconnect_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_mqtt_sn_disconnect_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
python3 proof/frama-c/codebase/verify_mqtt_sn_disconnect_helpers.py --run FRESH --out FRESH_HELPERS
~~~
