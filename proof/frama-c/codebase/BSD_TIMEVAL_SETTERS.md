# BSD timeval timeout setters

[Evidence](bsd-timeval-setters-results.json), [annotation patch](bsd-timeval-setters-annotations.patch).

socketSetSoSndTimeoOption and socketSetSoRcvTimeoOption each pass **92/92 independent goals**, including 24 runtime/initialization checks. All twelve target From clauses pass. The actual helper closure passes 52 goals: socketSetTimeout 36, errno 4, netLock/netUnlock 5 each and the two no-RTOS mutex frame goals. The empty mutex bodies have no direct RTE-generating operations; their reviewed exception is explicit in the integrity checker. Each caller validates all three timeout-helper From clauses, the errno From clause and all four lock/mutex frames.

The contracts retain the original valid objects/context, initialized timeval and context pointer, and separation requirements. They cover every signed int32 seconds/microseconds/length and allow an initially uninitialized timeout field. Short buffers store EFAULT. Invalid timevals store EINVAL: negative fields, microseconds at least 1000000, or conversion beyond INT32_MAX milliseconds. Errors preserve the previous timeout; success preserves errno. Exactly (0,0) sets INFINITE_DELAY. Nonzero submillisecond values truncate to 0. Other valid values produce sec*1000+usec/1000. These validation branches already existed; executable C is unchanged.

The proof-local bsd_timeout_helper.h contract is checked against the actual core/socket.c body. It retains nullable handles, proves ERROR_INVALID_PARAMETER without writes for NULL, and proves exact timeout assignment/initialization otherwise. Actual no-RTOS lock and mutex bodies are included. A separate native header check caught a circular include ordering problem in the first candidate; including net.h before socket.h fixed the proof header without changing its logical clauses or production code.

Each caller passes thirteen supplemental goals and 180 selected properties, including all 23 assertions. Twenty assertions pass in Eva and three require WP. Controls cover uninitialized timeout on errors, the zero sentinel, nonzero submillisecond truncation, arbitrary signed fields/lengths/errno, arbitrary uint32 old timeout, and untouched context/mutex fields. A direct NULL-helper call spans the entire uint32 timeout domain.

The first run already passed 92 function goals each and 42 supplemental caller goals each, but two From clauses per function stayed Unknown because interval joins mixed writes and preserved fields. The final caller partitions the complete input domain directly on timeval fields: negative seconds, negative/too-large microseconds, seconds above INT32_MAX/1000, and the final-second microsecond boundary (INT32_MAX%1000+1)*1000. No input values or precondition cases are removed. Original first inputs and both manifests are retained.

ASan/UBSan execute 9289740 setter calls plus twelve direct timeout-helper calls. Per setter: 4096 seeds in six signed-second partitions, nine microsecond cases, three positions, seven signed lengths, all 256 object patterns, two valid NetContexts and complete frames. Six additional controls include minimally initialized errors, zero/infinite mapping, submillisecond zero, INT32_MAX milliseconds and first overflow. Direct helper controls include NULL/non-NULL handles and uint32 boundary values. These finite controls do not exhaust the input domains.

A false-postcondition control changes only an isolated model copy to demand socket->timeout!=timeout. The actual helper body is unchanged; 35/36 goals pass and the exact-value postcondition fails. check_wp refuses that report. Positive helper proofs and native witnesses pass. The no-RTOS model guard and nonempty errno-hook guard also reject their deliberately mismatched configurations; these are expected test rejections. Ten actual custom errno-hook calls pass. This does not claim general model consistency or support for arbitrary RTOS/hook implementations.

The accepted x86_64 profile uses an eight-byte timeval, signed int32 input fields/lengths, uint32 timeout and the default empty errno hook with the pinned no-RTOS backend. Final frozen runs pass two strict native caller checks, token/preprocessing equality, input hashes, 31 policy tests and twelve feature tests. No installed model, new axiom or assumed replacement helper changed.

Original logs retain unreviewed_target. Subsequent review changes only the selected registry reviewed flags from false to true; source and proof settings are checked unchanged, including the original registry hash. The acceptance decision remains separate from those immutable proof logs.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/bsd-timeval-setters-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_bsd_timeval_setters_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_bsd_timeval_setters_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_bsd_timeval_setters_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_bsd_timeval_setters_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
python3 proof/frama-c/codebase/verify_bsd_timeval_setters_helpers.py --run FRESH --out FRESH_HELPERS
~~~
