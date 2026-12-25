# DHCPv6 defaults and state getter

[Evidence](dhcpv6-settings-results.json), [annotation patch](dhcpv6-settings-annotations.patch), [caller replay](verify_dhcpv6_settings_context.py), [actual lock-helper checks](verify_dhcpv6_settings_helpers.py).

dhcpv6ClientGetDefaultSettings passes **36/36 independent WP goals** and dhcpv6ClientGetState passes **18/18**, 54 in total. Both are registered in the recorded profile. Full caller replays close **16/16 supplemental goals and all 136 selected properties**. All ten From locations validate. Eva proves 28 of the 33 caller assertions directly and WP closes the remaining five; no Dead property is counted.

The default initializer writes and initializes all nine specified fields: NULL interface, disabled rapid commit and manual DNS, zero timeout, and five NULL callbacks. It requires writable settings storage but no initialized old fields. Repeated initialization preserves neighboring sentinels and does not dereference an old one-past interface pointer. These are configuration defaults, not a proof of DHCPv6 client initialization or network operation.

The state getter returns the exact initialized state field and writes no memory. It requires a readable client context, an initialized network-context pointer, a valid network context and an initialized state. Other fields, including the mutex storage, may be unwritten. The proof retains the entire 32-bit unsigned enum representation, including unnamed values and UINT32_MAX; it adds no enum-value restriction.

**The getter is certified only for the selected no-RTOS implementation.** Its definition contract is guarded by _OS_PORT_NONE_H; the old candidate header contract was removed and generated interfaces carry the selected definition contract. Actual netLock, netUnlock, osAcquireMutex and osReleaseMutex bodies pass another **12/12 independent helper goals**, and their caller preconditions and bodies are included in the combined replay. The two empty no-RTOS mutex helpers have an explicit no-direct-RTE exception. They are dependency checks, not additional production successes. No arbitrary RTOS lock semantics or concurrent-interference guarantee is assumed.

The default contract has a matching header copy. Together the primary contracts contain five requirements, nineteen postconditions, two From statements covering ten locations, two termination clauses and two no-exit clauses. No local assertion, loop annotation, assumed callback effect, executable C or installed-model change was added. Callback pointers are stored as NULL and never invoked by these functions.

Typed-memory proofs have no incompatible-cast, union, flexible-array or implicit separation warning. Native preprocessing equivalence, strict caller type checks, helper closure, input hashes, 30 policy tests and nine feature tests pass. Supplemental runs retain the same final production hashes; registration changes only reviewed-target metadata. Existing proofs of other functions remain historical source-bound records.

Replay from the CycloneTCP root into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/dhcpv6-settings-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_dhcpv6_settings_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_dhcpv6_settings_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_dhcpv6_settings_helpers.py --run FRESH --out FRESH_HELPERS
python3 proof/frama-c/codebase/verify_dhcpv6_settings_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXT
~~~
