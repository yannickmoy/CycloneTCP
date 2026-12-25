# LLDP management mutex wrappers

[Evidence](lldp-locks-results.json), [annotation patch](lldp-locks-annotations.patch).

**lldpMgmtLock and lldpMgmtUnlock each pass 5/5 independent goals and are registered for the pinned no-RTOS backend.** Each includes one direct runtime pointer check. The actual osAcquireMutex/osReleaseMutex bodies pass one nonempty frame obligation each. They contain no runtime-check-generating operation; their zero-RTE schedules have explicit reviewed exceptions. The caller replays pass twelve supplemental goals and all 36 selected properties. No selected cast, union, implicit-separation or flexible-array warning occurs.

This result establishes the actual no-effects behavior of the empty mutex functions in Common/os_port_none.c, with termination and no exit. It is not a synchronization proof and does not cover other RTOS backends. Those retain an open fallback contract. Each wrapper requires only a readable LLDP context; no field must be initialized and the context may be read-only. The existing no-RTOS helper contract header is included explicitly, and its contracts are checked against the actual helper bodies rather than assumed without closure.

Each target's assigns-nothing clause validates in Eva. There are no From locations because neither wrapper returns a value or writes memory; zero From rows are not presented as a dependency proof. Twelve caller assertions check unwritten mutex/interval storage, full uint32 values and their preservation, unrelated unwritten fields, and actual read-only context. Eva validates eight directly and WP closes four.

ASan/UBSan tests pass **3076 actual calls** linked with the original Common backend. All 256 uniform byte patterns are tested at three context-array positions, for both operations and two repetitions (3072), with complete array-frame comparisons. Four extra calls use unwritten and actual read-only contexts. No substitute mutex implementation is used.

The first attempt was rejected before analysis by the executable-token checker because a new outer no-RTOS #if/#else annotation wrapper was not a recognized form. Five waiting launchers were stopped before analysis; the rejected source and status are preserved. Moving the condition inside the ACSL comment preserved executable tokens. The next run reached 4/5 per wrapper because the target configuration omitted the existing helper contract header, and the helper audit correctly rejected its empty schedule. Adding that header closed both frame goals and produced the two actual helper obligations. Full replays and a fresh registered run followed. No executable C, installed model or new proof axiom changed.

Two strict native caller checks, token/preprocessing equality, stable hashes, 31 policy tests and twelve feature tests pass. Third companion evidence uses the identical production C/H, actual backend, helper model and generated configuration; only registration flags changed afterward. Unselected endian-contract merge warnings remain visible and are outside the wrappers' two-helper closure.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/lldp-locks-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_lldp_locks_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_lldp_locks_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_lldp_locks_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_lldp_locks_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
python3 proof/frama-c/codebase/verify_lldp_locks_helpers.py --run FRESH --out FRESH_HELPERS
~~~
