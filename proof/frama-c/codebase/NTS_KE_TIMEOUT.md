# NTS-KE timeout predicate

[Evidence](nts-ke-timeout-results.json), [annotation patch](nts-ke-timeout-annotations.patch).

**ntsClientCheckNtsKeTimeout passes all 13 independent goals**, including seven runtime/initialization checks. The actual clock helper's one generated initialization goal also passes. The caller closes five supplemental goals and all 38 selected properties, including seven assertions. Its From clause validates. The target is registered for the selected no-RTOS profile.

Only context readability, initialized timestamp/timeout fields and an initialized systemTicks are required. The timestamp and timeout retain their full uint32 domains; the context can be read-only and its other fields can remain unwritten. The function changes no context storage and returns ERROR_TIMEOUT or ERROR_WOULD_BLOCK. A checked body assertion relates that choice to the sampled local clock: after modulo-2^32 deadline subtraction, a difference strictly below 2^31 means timeout. The assertion uses the sampled value, not a volatile global read at function exit.

The actual pinned Common/os_port_none.c body is inlined, with systemTicks explicitly addressable to avoid an implicit global-separation premise. No clock model contract is imported. This is a sequential no-RTOS result, without an interrupt/concurrency guarantee. The RTOS constant-return branch is specified but not certified by this run.

ASan/UBSan pass 196,612 calls: 4,096 seeds in each of three uint32 timestamp partitions, four timeout patterns, four offsets at the wrap/signed boundaries, all 256 old context byte patterns, and four static read-only contexts. An independent uint64 modulo/sign-threshold oracle checks the result; full context and tick frames are compared. These are finite controls, not exhaustive enumeration of all uint32 inputs.

A negative control changes the strict half-range comparison to an inclusive comparison. The boundary assertion is rejected while the remaining twelve goals pass. The original strict assertion is retained. The complete independent schedule is 13; the console's extra terminating/unreachable messages are not additional scheduled proofs.

TLS callback type-conversion and indirect-call warnings occur in other functions in the parsed translation unit, outside the selected timeout/clock path. Generic alignment/function-pointer limitations remain visible. Strict native caller builds, token/preprocessing equality, stable input hashes, 31 policy tests and 14 feature tests pass. No executable statements, feature selectors or installed models changed. Registration changes only this target's reviewed flags; the original raw unreviewed_target result remains intact.

Replay from CycloneTCP into a fresh output directory:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/nts-ke-timeout-selection.json --out FRESH --jobs 2 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
~~~

Companion drivers: verify_nts_ke_timeout_{context,dependencies,helpers,native,native_contexts}.py with --run FRESH --out FRESH_MODE. Exact negative-control commands are preserved under out-nts-ke-timeout-next.
