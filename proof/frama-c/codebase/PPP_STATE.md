# PPP FSM state store

[Evidence](ppp-state-results.json), [annotation patch](ppp-state-annotations.patch).

**pppChangeState passes 4/4 independent goals** under the existing below-INFO tracing profile and is registered as reviewed. The caller passes **6/6** supplemental goals and **22/22** selected properties, with no selected Dead properties. The one From clause validates. Eva proves five of eight caller assertions; WP closes three.

The contract requires a writable FSM, stores the exact new state and initializes it, and preserves every other field. Full uint32 enum/state values are retained, including values outside the ten named PPP states. The destination and unrelated identifier, restart/failure counters and timestamp may initially be unwritten. The caller also checks repeated stores with full-width metadata markers.

INFO-level tracing is explicitly outside this accepted result. Its contract retains unspecified writes, no termination guarantee and possible exit, while the actual state-label check and logging calls remain present. A separate INFO parse and native preprocessing check confirms that branch and its open contract; it is not counted as a proof. No feature toggle was changed for the ordinary profile.

The initial launch failed before Eva/WP because entry metadata omitted the runner's required empty units list. That setup error and stopped companion launchers are recorded separately. Adding `units: []` enabled the subsequent complete proof. Registration changed only the review flag; companion evidence remains bound to the second run's matching source/configuration.

Native ASan/UBSan checks execute **196608 actual calls** across three uint32 state partitions and 256 whole-object/guard byte patterns, checking exact state and complete object/guard frames. One strict native caller check, token/preprocessing equality, INFO preprocessing equality, stable hashes, 31 policy and twelve feature tests pass. No executable C or installed-model changes.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/ppp-state-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_ppp_state_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_ppp_state_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_ppp_state_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_ppp_state_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
~~~
