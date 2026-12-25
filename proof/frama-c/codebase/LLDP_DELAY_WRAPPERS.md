# LLDP public delay setters

[Evidence](lldp-delay-wrappers-results.json), [annotation patch](lldp-delay-wrappers-annotations.patch), [actual-body replay](verify_lldp_delay_wrappers_body.py).

lldpSetReinitDelay and lldpSetTxDelay each pass **58 independent wrapper goals** with the actual management setter inlined, plus one goal for each actual no-RTOS mutex helper: **116 target goals and four repeated helper goals**. Separate management/mutex closure passes **52/52**. The caller replay passes **16/16 supplemental goals and 172 live properties**, including all 32 caller assertions. All eight wrapper From locations and ten management-callee From locations validate.

The ordinary modular proof remains **32/34 for each wrapper**. The open goals are `typed_FUNCTION_assert_rte_initialization` and `typed_FUNCTION_wrong_value_assigns_normal_part2`: the returned local error has an unconstrained initialization map after the modular call, and the callee's joined behavior frame permits a hypothetical write on its wrong-value path. Printed Qed obligations and both ordinary attempts are retained. The registry remains unreviewed; the investigation queue records the separate actual-body success.

Actual-body views remove only the selected management contract and inline its actual C without inline statement contracts. Wrapper contracts remain unchanged. No branch-exclusion assertions, model repairs, C edits or helper stubs are used. The pinned no-RTOS mutex functions are empty and separately checked; this does not prove RTOS locking or concurrent behavior.

The contracts accept all uint32 delay values. NULL returns ERROR_INVALID_PARAMETER. A non-NULL readable context suffices on an invalid delay, which returns ERROR_WRONG_VALUE without writes. A valid delay additionally requires writable context storage, stores and initializes only the selected field, and returns NO_ERROR. The accepted ranges are 1..10 for reinitialization and 1..900 for transmit delay. Unrelated fields, including the mutex storage and pointer metadata, may remain unwritten. TX support is enabled by the recorded profile/header defaults; disabled branches are specified but not separately certified.

The final caller uses distinct below-range, above-range and valid-range call sites while retaining the complete symbolic uint32 domain. This resolves the original joined-context SELF dependency without weakening From or requiring an old field value. Eva directly validates 30 of 32 caller assertions; WP closes the two symbolic store assertions. The 28 Dead properties are initialization/access checks inside direct helper controls after NULL/invalid-value early returns or commit FALSE. Every caller assertion and call precondition is live and valid; Dead properties are excluded from positive totals. General helper domains also have the independent 52-goal closure.

Native ASan/UBSan checks execute **786438 actual calls**: two wrappers, three uint32 partitions of 65536 values, NULL companion calls, and six direct helper early-return/validation controls. Full context objects are compared against expected frames. Actual lldp.c, lldp_mgmt.c and Common/os_port_none.c are linked.

Stable input hashes, executable-token and native-preprocessing equality, strict native caller checks, 30 policy tests and eleven feature tests pass. Logs retain unrelated swap-contract merge notices, a task-callback conversion in lldpStart and a variadic trace conversion in lldpInit. These functions are outside the selected call chain. Generic alignment/function-pointer RTE support notices do not hide a selected callback or packed access: the selected bodies contain neither. No implicit memory-model separation hypothesis is reported for the selected proofs.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/lldp-delay-wrappers-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_lldp_delay_wrappers_body.py --run FRESH --out FRESH_BODY
python3 proof/frama-c/codebase/verify_lldp_delay_wrappers_body.py --run FRESH --out FRESH_CONTEXT --context
python3 proof/frama-c/codebase/verify_lldp_delay_wrappers_helpers.py --run FRESH --out FRESH_HELPERS
python3 proof/frama-c/codebase/verify_lldp_delay_wrappers_dependencies.py --run FRESH --out FRESH_FROM
python3 proof/frama-c/codebase/verify_lldp_delay_wrappers_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_lldp_delay_wrappers_native_contexts.py --run FRESH --out FRESH_TYPES
~~~
