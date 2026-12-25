# Enabled LLDP transmit initialization

[Evidence](lldp-tx-init-results.json), [annotation patch](lldp-tx-init-annotations.patch), [caller replay](verify_lldp_tx_init_context.py).

`lldpTxInitializeLLDP` passes **4/4 independent WP goals**, including its direct memory-access guard. The caller replay closes **5/5 supplemental goals and all 27 selected properties**. The From clause validates; Eva proves eight of eleven caller assertions directly and WP closes three others. No Dead property is counted.

With LLDP_TX_MODE_SUPPORT enabled, the function sets somethingChangedLocal to FALSE and initializes it. Only that field must be writable. It does not read the previous flag or the port's context, state or enabled flag, and writes nothing else. The caller begins with the flag unwritten, repeats with an arbitrary signed integer flag, then repeats the clear. It preserves arbitrary port index and surrounding uint32 sentinels, while context/state/enabled fields remain unwritten.

The earlier candidate used an unbounded character frame over the port. The new primary contract and matching header copy have one enabled requirement, two postconditions, one From statement, termination and no exit. The disabled annotation branch assigns nothing and requires no object; that empty configuration is not counted as an accepted production proof. No body hints, new axioms or helper assumptions were added.

Accepted logs have no incompatible-cast, union or implicit-separation warning. Stable input hashes, native preprocessing equivalence, strict native caller type checks, 30 policy tests and eleven feature tests pass. No separate native execution campaign is claimed. No executable C or installed model changed. This checkpoint does not certify the larger LLDP state machine or its other callees.

Replay from the CycloneTCP root into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/lldp-tx-init-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_lldp_tx_init_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_lldp_tx_init_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_lldp_tx_init_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXT
~~~
