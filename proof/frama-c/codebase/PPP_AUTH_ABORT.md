# PAP and CHAP abort state resets

[Evidence](ppp-auth-abort-results.json), [annotation patch](ppp-auth-abort-annotations.patch).

**papAbortAuth and chapAbortAuth each pass all ten independent goals, including two runtime obligations.** Both are registered for their feature-enabled profiles with PPP tracing below INFO. Six supplemental caller goals and all 72 selected properties pass; all six From locations validate. No selected cast, union, implicit-separation or flexible-array warning occurs.

Each function resets its local and peer authentication-state fields to the initial value and returns NO_ERROR. Only those two fields need writable storage; prior field initialization is unnecessary. The exact values and initialization of both outputs are proved, with no other memory effects. Full uint32 input states are allowed. The functions do not inspect credentials, challenges or protocol messages in this profile.

Twenty-four caller assertions check initially unwritten states, exact status/reset values, output initialization, arbitrary local/peer states, preservation of arbitrary counters/timestamps/timeout, and unrelated unwritten fields. Eva proves 22 directly and WP closes two. The compiled functions have no callees below INFO tracing.

ASan/UBSan tests pass **2359298 actual calls**, 1179649 per function. Each exercises three uint32 state partitions, complementary peer states, three object-array positions, 256 full byte patterns and two consecutive resets (1179648), then an initially unwritten destination. Complete array byte frames verify the other objects and unrelated fields. Finite native controls complement the universal proof.

The first run failed during parsing because pap.h/chap.h occur before PppContext is complete in the include cycle. Four waiting companion launchers were stopped before analysis; parse diagnostics and rejected headers are preserved. Field contracts now remain on definitions after complete types, and headers explain that the runner emits matching callee contracts after types. No executable include or statement changed. The repeated batch and fresh registered run pass. Unselected neighbor-contract merge warnings remain visible outside these call-free functions.

INFO-level controls parse and natively preprocess both original bodies, retaining fprintf/osSuspendAllTasks/osResumeAllTasks and the explicitly unresolved logging contract. These controls do not certify logging effects. Token/preprocessing equality, frozen hashes, two strict native caller checks, 31 policy tests and twelve feature tests pass. No installed model, helper assumption or proof axiom changed.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/ppp-auth-abort-selection.json --out FRESH --jobs 2 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_ppp_auth_abort_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_ppp_auth_abort_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_ppp_auth_abort_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_ppp_auth_abort_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
~~~
