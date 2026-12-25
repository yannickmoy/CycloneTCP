# BSD TCP maximum segment size getter

[Evidence](bsd-tcp-maxseg-results.json), [annotation patch](bsd-tcp-maxseg-annotations.patch).

socketGetTcpMaxSegOption passes **58/58 independent goals**, including nineteen runtime/initialization checks. Its four From clauses pass. The actual errno helper passes four goals, netLock/netUnlock pass five each, and osAcquireMutex/osReleaseMutex pass one frame goal each. The two empty no-RTOS backend functions have no direct RTE-generating operations; that reviewed exception is explicit in the integrity check. All helper effect clauses pass in the caller profile.

For sufficient signed lengths, CLOSED and LISTEN return mss; every other uint32 state returns smss. The uint16 fields need no additional range restriction. The getter preserves optlen on success. Short buffers return SOCKET_ERROR and store EFAULT while preserving output and length. Guarded preservation posts allow initially uninitialized output and errno where the existing contract permits them. The original valid objects/context, initialized fields and separation requirements remain; no new NetContext separation requirement was added.

The full-domain caller passes15 supplemental goals and93 selected properties. All fifteen assertions pass combined; eleven pass directly in Eva and four require WP. The minimally initialized valid NetContext retains an uninitialized mutex because the actual no-RTOS backend does nothing. This is a sequential backend proof, not a concurrency or arbitrary-RTOS guarantee.

ASan/UBSan execute11010050 calls using the actual getter, errno, lock and mutex bodies: all65536 MSS values, equal/complement SMSS values, CLOSED/LISTEN/ESTABLISHED/UINT_MAX states, three positions, seven signed lengths including INT_MIN/INT_MAX, all256 object patterns and two valid NetContexts. Complete Socket/output/length frames are checked per call and NetContext frames per MSS group; two additional calls use minimal initialization. This finite suite does not exhaust all state/MSS/SMSS combinations.

The accepted profile is x86_64, signed int32 socklen_t, unsigned32 TcpState, TCP enabled, the pinned no-RTOS backend and default empty BSD_SOCKET_SET_ERRNO hook. The hook guard and ten native custom-hook controls are rechecked. Disabled TCP, other RTOS backends and custom errno hooks remain outside this theorem. The fresh registered replay passes strict native caller compilation, token/preprocessing equality, frozen input checks,31 policy tests and twelve feature tests. No executable C, installed model, new axiom or assumed replacement helper changed.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/bsd-tcp-maxseg-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_bsd_tcp_maxseg_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_bsd_tcp_maxseg_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_bsd_tcp_maxseg_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_bsd_tcp_maxseg_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
python3 proof/frama-c/codebase/verify_bsd_tcp_maxseg_helpers.py --run FRESH --out FRESH_HELPERS
~~~
