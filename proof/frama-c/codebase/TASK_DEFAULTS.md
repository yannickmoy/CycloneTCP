# Task-based service defaults

[Evidence](task-defaults-results.json), [annotation patch](task-defaults-annotations.patch), [caller replay](verify_task_defaults_context.py).

Three initializers pass **102/102 independent WP goals**: echoServerGetDefaultSettings 22, lldpGetDefaultSettings 42 and tftpServerGetDefaultSettings 38. All are registered for the recorded no-RTOS profile. Caller replays close **12/12 supplemental goals and all 183 selected properties**. All 21 From locations validate. Eva proves 54 of 60 caller assertions directly and WP closes six others. Unreachable properties from other functions are excluded.

Each contract requires writable settings storage, with no initialized old fields or extra separation requirements. It states exact scalar/pointer defaults and initialization, termination, and writes confined to the task subobject plus specified fields. The actual OS_TASK_DEFAULT_PARAMS definition from Common/os_port_none.c is included in both independent and caller analysis. That structure has two fields, stackSize and priority, and both are overwritten with the service constants. The task assignment permits dependency on the copied constant; other fields have only the settings pointer as an indirect dependency.

**The contracts are guarded by _OS_PORT_NONE_H.** Other RTOS task layouts are not certified. WP uses Typed memory, constant initialization and explicit alias treatment for OS_TASK_DEFAULT_PARAMS; it introduces no hidden settings/global separation requirement. There are no callees or invoked callbacks. Padding initialization is not claimed.

Callers start with all 24 assigned scalar/pointer fields unwritten, check their defaults and initialization, and repeat initialization after changing scalar values and using a one-past interface pointer. They preserve arbitrary neighboring sentinels and the unwritten interface pointee. Three primary contracts and matching guarded header copies contain three requirements, 48 postconditions, six From statements, three termination clauses and three no-exit clauses; no body hints were needed.

Production C tokens, native preprocessing equivalence, strict native caller type checks, stable input hashes, 30 policy tests and nine feature tests pass. No installed model changed. Typed-memory logs contain no incompatible-storage-cast, union or implicit-separation warning. Unrelated task-start code retains function-signature conversion warnings, and LLDP retains an unrelated debug-format warning. Those functions are not called here. Generic unsupported alignment/function-call guard warnings are retained. Supplemental artifacts use final production hashes. Existing checkpoints for other functions remain historical and source-bound.

Replay from the CycloneTCP root into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/task-defaults-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_task_defaults_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_task_defaults_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_task_defaults_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXT
~~~
