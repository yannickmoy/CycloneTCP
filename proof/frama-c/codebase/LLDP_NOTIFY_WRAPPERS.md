# LLDP public notifying setters

[Evidence](lldp-notify-wrappers-results.json), [annotation patch](lldp-notify-wrappers-annotations.patch), [actual-body replay](verify_lldp_notify_wrappers_body.py).

lldpSetMsgTxInterval and lldpSetMsgTxHold each pass **90 independent target goals** with the actual management setter inlined. Each schedule also proves the actual port-notification loop's 29 goals and both no-RTOS mutex helpers: **180 target goals, 58 repeated notification-helper goals and four repeated mutex goals**. Separate management/notification/mutex closure passes **143/143**. These existing helpers are not counted as new target functions.

Caller replays pass **30/30 supplemental goals and 380 live properties**, including all 44 caller assertions and 132 wrapper preconditions. Fourteen wrapper From locations, sixteen management From locations and the notification helper's From location in both contexts validate. Eva proves 42 caller assertions directly and WP closes the two symbolic value checks.

The ordinary modular proof remains **48/50 per wrapper**, with `typed_FUNCTION_assert_rte_initialization` and `typed_FUNCTION_wrong_value_assigns_normal_part2` open. These are the same scalar-return initialization and joined error-path frame limitations found for the delay setters. The registry remains unreviewed; the queue records the separately checked actual-management-body result. No returned-initialization assumption, narrowed value domain or executable C edit was introduced.

The contracts accept every uint32 value. NULL returns ERROR_INVALID_PARAMETER. Out-of-range values return ERROR_WRONG_VALUE without reading count/table metadata or modifying memory. Valid values (interval 1..3600, hold 1..100) store and initialize the selected field, set every configured port's somethingChangedLocal flag to TRUE, and return NO_ERROR. The table must be writable and separate from the count, pointer and updated context field. Previously unwritten flags are permitted; unrelated port payloads remain unwritten. An empty count permits an unwritten, NULL or one-past table pointer. The independent notification proof covers arbitrary valid uint_t counts, including the unsigned maximum without loop-index wrap.

Actual-body views remove only the management setter's contract and inline its C without statement contracts. The notification call remains modular, with its actual loop proved in the same independent schedule and the separate helper closure. No new external helper assumption is used. Wrapper contracts remain intact, and executable tokens/native preprocessing are equal. No branch-exclusion assertions are injected.

The bounded caller uses three ports and kernel unfolding of three loop iterations for From precision; its full uint32 value domain is partitioned into below-range, above-range and valid calls. There are **62 Dead properties, excluded from positive counts**: 44 belong to inlined direct helper controls after NULL/invalid-value returns or commit FALSE, including ten unreachable notification preconditions; 18 belong to the unreachable residual loop after the three unfolded iterations. Every explicit caller assertion and every wrapper call precondition is live and valid. General notification safety and termination come from the independent loop proof without this bounded unfolding.

Native ASan/UBSan checks execute **3145734 actual calls** over three partitions of 65536 uint32 values, four port counts (0, 1, 3, 7), NULL companion calls and six direct management controls. They compare complete context and port-table objects, including inactive trailing entries. Empty tables alternate NULL and one-past pointers. All actual management, notification and pinned no-RTOS mutex bodies are linked.

Stable input hashes, strict native caller checks, 30 policy tests and eleven feature tests pass. Logs retain unrelated swap-contract merge notices, the task-callback conversion in lldpStart and the trace conversion in lldpInit. These functions are not in the selected call chain. No selected implicit memory-model hypothesis or incompatible memory cast is reported. The accepted profile enables TX support and uses no-RTOS mutex functions; disabled TX and concurrent RTOS operation remain outside this result.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/lldp-notify-wrappers-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_lldp_notify_wrappers_body.py --run FRESH --out FRESH_BODY
python3 proof/frama-c/codebase/verify_lldp_notify_wrappers_body.py --run FRESH --out FRESH_CONTEXT --context
python3 proof/frama-c/codebase/verify_lldp_notify_wrappers_helpers.py --run FRESH --out FRESH_HELPERS
python3 proof/frama-c/codebase/verify_lldp_notify_wrappers_dependencies.py --run FRESH --out FRESH_FROM
python3 proof/frama-c/codebase/verify_lldp_notify_wrappers_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_lldp_notify_wrappers_native_contexts.py --run FRESH --out FRESH_TYPES
~~~
