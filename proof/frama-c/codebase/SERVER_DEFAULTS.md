# Modbus/TCP and SNMP default settings

[Evidence](server-defaults-results.json), [annotation patch](server-defaults-annotations.patch), [caller replay](verify_server_defaults_context.py).

`modbusServerGetDefaultSettings` passes **86/86 independent goals** and `snmpAgentGetDefaultSettings` passes **38/38**, 124 total. Caller replays close **8/8 supplemental goals and all 206 selected properties**. All 28 From locations validate. Eva proves 64 of 68 caller assertions directly; WP closes the four surrounding-sentinel checks. No Dead property is counted.

The contracts require only a writable settings object; old fields and padding may be unwritten. They prove exact values and initialization for all 30 scalar fields assigned by the two functions. Modbus includes its TLS callback in the enabled profile, and the callback clauses remain guarded when TLS is disabled. Neither function invokes a callback. The SNMP result concerns default field initialization, not protocol or cryptographic security.

These contracts explicitly cover the no-RTOS layout. The actual `Common/os_port_none.c` definition of OS_TASK_DEFAULT_PARAMS is included. Each function copies the task subobject, then overwrites both stackSize and priority with service defaults. `init_const` and `alias_vars=OS_TASK_DEFAULT_PARAMS` retain the actual constant and avoid an implicit constant/settings separation hypothesis. Other RTOS layouts are not certified by these contracts. No external helper specification substitutes for the task object.

Caller controls start with all assigned fields unwritten, check defaults and initialization, then repeat after changing scalar fields and installing a one-past interface pointer. They check arbitrary uint32 sentinels and an unwritten interface identifier remain unchanged. The four calls and 68 assertions are bounded caller controls; the independent contracts cover every writable settings object.

There are two primary contracts and two matching header copies: two requirements, 60 postconditions, 28 From statements, termination and no exit. No body hints or new axioms were added. The enabled Modbus TLS and SNMPv3 profiles, native preprocessing equivalence, strict native caller type checks, stable input hashes, 30 policy tests and ten feature tests pass. No incompatible-cast, union or implicit-separation warning occurs in the accepted proofs. No executable C or installed model changed, and historical caller proofs are not automatically renewed.

Replay from the CycloneTCP root into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/server-defaults-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_server_defaults_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_server_defaults_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_server_defaults_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXT
~~~
