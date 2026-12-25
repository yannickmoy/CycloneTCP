# MIB-II scalar group defaults

[Evidence](mib2-group-defaults-results.json), [annotation patch](mib2-group-defaults-annotations.patch).

**All three initializers are reviewed:** mib2InitIpGroup passes12/12 independent goals, mib2InitTcpGroup16/16 and mib2InitSnmpGroup4/4. The32 goals include eight runtime/initialization checks. Their callers pass21 supplemental goals and all140 selected properties, including30 assertions. All eight From clauses validate.

Each contract requires only a valid group object. It guarantees the configured scalar values and their initialization, and permits writes only to those fields. No old value or untouched counter must be initialized. The bodies make no calls. The existing profile selector enables MIB2_SUPPORT; no disabled stub is counted and no feature selector changed.

The checked profile sets IP forwarding disabled(2), default TTL64 and reassembly timeout15 seconds; TCP algorithm VANJ(4), minimum RTO1000, maximum RTO60000 and maximum connections16; and SNMP authentication traps disabled(2). Contracts express the production macros; native compile-time checks pin these literal values. This verifies existing initializer behavior, without changing configuration.

Each caller starts with an unwritten group and arbitrary neighboring guards, then assigns full-int32 old default fields and independently arbitrary uint32 counters, calls again and repeats. Default values, initialization, untouched-field initialization status, all counters and guards are checked. ASan/UBSan pass9,219 calls,3,073 per target, covering all256 constant/patterned byte seeds, three object-array slots, repeated calls and a fresh output. An expected byte snapshot is patched with literal int32 defaults at field offsets; full-array comparisons check every untouched counter, padding byte and neighbor.

Three negative controls falsely claim an untouched counter becomes initialized in a fresh group. Each false assertion is Invalid or unreachable while all ten genuine caller assertions stay Valid. Complete property reports are checked alongside the nonempty WP schedules.

Strict native callers, token/preprocessing equality, frozen hashes,31 policy tests and14 feature tests pass. No target-specific model warnings occur; generic alignment/function-pointer limitations remain visible. No executable statements or installed models changed. Registration changes only these three reviewed flags. Historical results for other functions remain bound to their own source/profile hashes.

Replay from CycloneTCP into a fresh output directory:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/mib2-group-defaults-selection.json --out FRESH --jobs 2 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
~~~

Companion drivers: verify_mib2_group_defaults_{context,dependencies,native,native_contexts}.py with --run FRESH --out FRESH_MODE. Exact negative-control commands remain under out-mib2-group-defaults-next.
