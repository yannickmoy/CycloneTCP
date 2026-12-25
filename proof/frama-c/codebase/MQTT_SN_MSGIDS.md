# MQTT-SN message identifiers

[Evidence](mqtt-sn-msgids-results.json), [annotation patch](mqtt-sn-msgids-annotations.patch).

mqttSnClientGenerateMessageId passes **16/16 independent WP goals** and mqttSnClientIsDuplicateMessageId passes **26/26**, 42 total. Both are registered. Caller replays close **28/28 supplemental goals and all 104 selected properties**, with no Dead properties. All three From locations validate. Caller assertions: {'Unknown': 6, 'Valid': 15} directly from Eva; the complete replays close every remaining Unknown assertion.

Generation reads and writes only the initialized msgId field. It returns and stores old+1 below 65535, otherwise 1, and its result is always in 1..65535. Both 0 and 65535 therefore produce 1. The contract covers every uint16 old value; unrelated context fields may be unwritten.

Duplicate detection returns exactly TRUE or FALSE according to whether any occupied entry has the requested ID. Ownership retains the full signed bool_t domain, including negative values; all nonzero values count as occupied. Only occupied IDs need initialization, so free slots may retain unwritten IDs. ID zero is allowed and can match an occupied zero-ID entry. The function writes no memory. Termination follows the fixed table size in the recorded profile (10); neither function calls a helper.

Native ASan/UBSan controls execute **589,826 actual calls**: all 65,536 old counter values, all 65,536 keys under eight ownership values (0, -1, 1, 2, INT_MIN, INT_MAX, -42, 42), and two zero/missing-ID controls. A modulo-based counter oracle and occurrence-count duplicate oracle check exact outputs. Full context byte comparisons check the tested frames, including byte patterns in unrelated fields.

The first generator dependency check retained two Unknown results because the contract omitted the indirect control dependency on the old msgId. The computed From report identified it. Adding that explicit dependency closes both results; initial evidence is retained. No precondition, functional postcondition or C body changed in this refinement.

Two strict native caller type checks, native preprocessing equivalence, unchanged-input checks, 30 policy tests and 11 feature tests pass. Primary and header contracts match; the previous unselected generator contract-merge warning is resolved. Typed memory and installed models are recorded; no installed model or executable C changed. Generic unsupported alignment/function-pointer checks are retained; the selected independent runs have no incompatible cast, union, flexible-array or implicit separation warning. Previously accepted lookup records remain bound to their recorded source hashes.

Replay from the CycloneTCP root into fresh directories (complete the first command before the others):

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/mqtt-sn-msgids-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_mqtt_sn_msgids_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_mqtt_sn_msgids_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_mqtt_sn_msgids_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXT
python3 proof/frama-c/codebase/verify_mqtt_sn_msgids_native.py --run FRESH --out FRESH_NATIVE
~~~
