# MQTT-SN topic removal

[Evidence](mqtt-sn-delete-topic-results.json), [annotation patch](mqtt-sn-delete-topic-annotations.patch).

**mqttSnClientDeleteTopic passes all 34 scheduled independent WP goals.** Full-contract acceptance remains open because both From clauses are Unknown. The original caller timed out after scheduling 32 goals; The refined caller also reaches the 120-second limit without a completed goal/property report. The ordinary registry entry remains unreviewed. Eva proves six of sixteen refined-caller assertions; ten remain Unknown in Eva. No incomplete caller run is counted as a proof.

The contract establishes runtime safety and termination, NO_ERROR exactly when an entry matches, and clearing only the first matching name's first byte. The written byte becomes initialized. Other first-byte values and initialization states are preserved; the global frame preserves all remaining name bytes, IDs and context fields. The match predicate is fully defined from strcmp, with no new axiom. Old-state comparisons preserve self/suffix-alias cases: deleting a name may change the query itself, but the result refers to the original query. The sole write immediately returns from the function; no heap write crosses a loop iteration, and the complete function frame is independently checked.

The positive-table contract requires a readable context and initialized readable input string. Reached table names, only through the first match, must be readable/initialized through NUL and fit the configured name array. Only the matching first byte must be writable. A no-match context may be read-only; suffix entries, trailing name bytes and IDs may remain unwritten when not read. No input/target separation is imposed. The uint32 loop-counter bound is explicit. The selected meaningful profile has ten entries and a 32-byte maximum name. Empty names and duplicate names are retained: an empty input matches the first empty slot and still performs a zero-byte-value store there.

The proofs use the existing strcmp specification and local string axioms, including generated default termination/no-exit clauses. They do not prove libc. From reports comparator dependencies extending across the context's topic/message-ID tables and unrelated tail storage, beyond the actual compared string bytes. Unrolling eleven iterations did not change either Unknown clause. Disabling automatic builtins and explicitly selecting the existing strcmp specification also gave the same result; the baseline already used that specification. These diagnostics are retained without changing the model or widening the target dependency contract.

The first run failed to parse because logic calls do not implicitly decay embedded C arrays to pointers. Only ACSL terms were corrected to explicit first-element addresses; the failed inputs and stopped pre-analysis launchers are recorded. The next independent proof passed. Its caller timed out, so the refined caller independently constructs the same scenario heaps, dispatches all ten selected-index choices to constant-index call sites, and adds two checked prefix hints. Target contracts and executable C did not change during that refinement.

Native ASan/UBSan checks execute **1115140 calls** in the default profile: lengths 0..32, 256 full context patterns, eleven placement choices, four duplicate patterns and external/self/suffix-aliased query pointers. An independent bounded bytewise first-match oracle checks exact status and the complete expected context after clearing one byte. External query storage is preserved. Two actual static-const no-match calls and two prefix-only initialized empty-match calls are included. The native source/configuration is identical across caller refinements.

The zero-entry fallback contract permits NULL/one-past inputs and returns ERROR_NOT_FOUND without access. Two additional native calls pass. Frama-C's ordinary x86_64 machine rejects the configured zero-length array; a separate gcc_x86_64 parse, matching the native compiler's extension, validates the no-precondition fallback contract. This constant no-access path is excluded from meaningful nonempty proof/native totals. One strict native caller check, token/preprocessing equality, stable hashes, 31 policy and twelve feature tests pass. No production executable or installed-model changes.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/mqtt-sn-delete-topic-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_mqtt_sn_delete_topic_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_mqtt_sn_delete_topic_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_mqtt_sn_delete_topic_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_mqtt_sn_delete_topic_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
~~~
