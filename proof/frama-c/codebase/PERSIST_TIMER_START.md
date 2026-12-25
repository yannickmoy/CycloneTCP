# Timer start and TCP persist initialization

[Evidence](persist-timer-start-results.json), [annotation patch](persist-timer-start-annotations.patch).

**tcpStartPersistTimer passes 24/24 independent modular goals and is registered**, with callee closure: netStartTimer passes **13/13 actual-body goals under each of the two target profiles**, and the actual clock separately passes **2/2** goals. netStartTimer's ordinary modular attempt remains **15/16**, with `typed_netStartTimer_ensures` (startTime initialization) open. Its actual-body proof removes only the existing clock declaration's contract and inlines the real clock implementation. The TCP caller uses the resulting checked timer contract; it is not counted as a proof based on an unverified helper assumption.

Caller replays close **10/10** supplemental goals and **73/73** selected properties, with no Dead properties. All eight target From locations validate; the clock's From location validates in both profiles, and all three timer-helper From locations validate in the TCP profile. Eva proves seventeen of eighteen caller assertions directly; WP closes the remaining one.

netStartTimer stores the exact full uint32 interval, sets running to TRUE and initializes startTime from the clock. tcpStartPersistTimer resets wndProbeCount to zero, sets wndProbeInterval and persistTimer.interval to TCP_DEFAULT_PROBE_INTERVAL (1000 in this profile), sets persistTimer.running to TRUE and initializes persistTimer.startTime. Destination fields may initially be unwritten. Adjacent guards and unrelated socket fields remain untouched.

Both contracts use the pinned default no-RTOS clock with host OS clock paths disabled and identity tick conversion. No exact volatile-time, clock-accuracy or asynchronous-update claim is made. The old explicit clock-separation requirements are removed; the established per-target alias_vars setting keeps systemTicks addressable. No implicit memory-model separation hypothesis remains.

The body replay strips only the clock declaration contract, checks token equality, inlines without inline-stmt-contracts, and inspects parsed netStartTimer for residual clock calls or statement contracts. The timer contract remains intact and is checked in each target profile. Native preprocessing of the original declaration and stripped view is identical. No new clock model or executable C change was introduced.

Native ASan/UBSan checks execute **983040 actual calls** (786432 timer start, 196608 TCP persist start), using each target's matching feature profile and actual Common/os_port_none.c. Full-width tick/interval partitions and 256 object byte patterns pass exact field values and complete object/global-tick frame checks in the single-threaded native run. Two strict native caller checks, token/native-preprocessing equality, stable hashes, 31 policy tests and twelve feature tests pass. Production C and installed models remain unchanged. No selected cast, union or implicit memory-model hypothesis warning appears.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/persist-timer-start-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_persist_timer_start_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_persist_timer_start_dependencies.py --run FRESH --out FRESH_FROM
python3 proof/frama-c/codebase/verify_persist_timer_start_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_persist_timer_start_native_contexts.py --run FRESH --out FRESH_TYPES
python3 proof/frama-c/codebase/verify_persist_timer_start_helpers.py --run FRESH --out FRESH_CLOCK
python3 proof/frama-c/codebase/verify_persist_timer_start_body.py --run FRESH --out FRESH_BODY
~~~

Generated-input bookkeeping and refreshed body/helper/dependency evidence: [clock replay audit](CLOCK_BODY_FREEZE_AUDIT.md).
