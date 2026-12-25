# BSD broadcast and MSS setters

[Evidence](bsd-scalar-helper-setters-results.json), [annotation patch](bsd-scalar-helper-setters-annotations.patch).

socketSetSoBroadcastOption and socketSetTcpMaxSegOption each pass **35/35 independent goals**, including three direct runtime/initialization checks. Their actual socket helpers pass 47 and 60 goals, respectively; errno, netLock/netUnlock and the no-RTOS mutex bodies add sixteen, for 123 helper goals. The empty mutex bodies have no direct RTE operations; their explicit checker exceptions are retained. All eight target From clauses, all six socket-helper From clauses, both errno checks and all lock/mutex frames pass in the relevant caller runs.

The contracts preserve original valid object/context, initialized input/context pointer, separation and broadcast-options initialization requirements. Full signed inputs and lengths are retained. Short lengths store EFAULT and preserve the target field. Success preserves errno. Broadcast sets or clears only its option bit according to whether the signed input is nonzero. MSS first converts the signed input to size_t, then clamps to TCP_MIN_MSS..TCP_MAX_MSS (64..1430 in this profile): negative inputs therefore select 1430. An initially uninitialized MSS is permitted. No production C changed.

The new proof-local helper contracts retain nullable socket handles and verify their actual core/socket.c bodies. NULL returns ERROR_INVALID_PARAMETER without writes; live sockets produce exact initialized results and NO_ERROR. The MSS postcondition uses the pre-state formal argument because the actual helper modifies that local variable while clamping. The model requires the actual no-RTOS backend and checks scalar widths and MSS bounds.

The two callers put each Socket inside its owning NetContext.socketTable, with no added socket/context separation. They pass twelve supplemental goals each and 81/83 selected properties; all 16/17 assertions pass after WP (13/14 in Eva alone). Direct NULL-helper controls span the full signed broadcast and size_t MSS argument domains. Unrelated socket fields and the context mutex remain unwritten.

ASan/UBSan execute 1634308 setter calls (1290242 broadcast, 344066 MSS) and sixty direct helper calls. Matrices span 4096 seeds, signed extremes, flag and clamp boundaries, three object/input positions, seven signed lengths, all 256 object patterns, two contexts and complete frames. Direct helper controls include NULL and containing-context sockets, with full context frames. Finite tests are not exhaustive proofs of these domains.

An isolated false MSS postcondition is rejected: 59/60 actual-helper goals pass, the exact-value postcondition fails, and check_wp refuses certification. The original model and native controls pass. Wrong-backend and nonempty errno-hook guards reject their deliberately mismatched configurations; ten actual custom-hook calls pass. These are expected test rejections, not an automatic safety denial. No claim is made for arbitrary RTOS backends or errno hooks.

Source/input hashes, native token/preprocessing equality, two strict caller builds, 31 policy tests and twelve feature tests pass. Original logs retain unreviewed_target; subsequent registration changes only the selected reviewed flags, with saved before/after registry hashes and unchanged proof settings. Acceptance is separate from immutable raw logs. No new axioms or installed-library changes were used.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/bsd-scalar-helper-setters-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_bsd_scalar_helper_setters_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_bsd_scalar_helper_setters_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_bsd_scalar_helper_setters_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_bsd_scalar_helper_setters_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
python3 proof/frama-c/codebase/verify_bsd_scalar_helper_setters_helpers.py --run FRESH --out FRESH_HELPERS
~~~
