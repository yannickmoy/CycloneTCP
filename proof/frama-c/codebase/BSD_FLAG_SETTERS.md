# BSD flag setters

[Evidence](bsd-flag-setters-results.json), [annotation patch](bsd-flag-setters-annotations.patch).

Each of the 7 setters passes **51/51 independent goals**, including fifteen runtime/initialization checks. All 28 target From clauses pass. The actual errno helper passes four goals, netLock/netUnlock pass five each, and osAcquireMutex/osReleaseMutex pass one frame goal each. Those two empty backend bodies have no direct RTE-generating operations; their reviewed exception is explicit in the integrity checker. All helper effect clauses pass in every caller profile.

For sufficient signed lengths, every nonzero signed input sets the specified bit and zero clears it, preserving all other uint32 option bits. Short buffers return SOCKET_ERROR and store EFAULT while preserving options. Guarded errno preservation allows an initially uninitialized errno on success. The original valid objects/context, initialized input/options/context pointer and separation requirements remain. No NetContext separation requirement or boolean input restriction was added.

Each full-domain caller passes twelve supplemental goals and 84 selected properties, including all fifteen assertions. Eva validates twelve assertions and WP discharges the remaining three. Valid minimally initialized NetContext storage retains an uninitialized mutex under the actual empty backend. This is a sequential no-RTOS proof, not an arbitrary-RTOS or concurrency guarantee.

ASan/UBSan execute 9031694 calls, 1290242 per function, using the actual setters and helpers: 4096 seeds in three uint32 flag partitions, five signed values including zero/INT_MIN/INT_MAX, three object/input positions, seven signed lengths, all 256 object patterns and two valid NetContexts. Expected flag updates use an arithmetic bit reference. Complete Socket/input frames are checked per call and NetContext frames per seed group; two further calls per function use minimally initialized storage and const input. These finite controls do not exhaust the input domains.

The accepted x86_64 profile enables each listed feature, uses signed int32 input/lengths, the pinned no-RTOS backend and default empty BSD_SOCKET_SET_ERRNO hook. The actual helper and ten custom-hook native controls are rechecked, and the proof header rejects that nonempty hook. Disabled feature paths, other RTOS backends and custom errno hooks are outside the theorem. Fresh registered replays pass strict native caller compilation, token/preprocessing equality, frozen input checks, 31 policy tests and twelve feature tests. No executable C, installed model, new axiom or assumed replacement helper changed.

| Function | Option bit | Feature guard |
| --- | --- | --- |
| socketSetSoReuseAddrOption | SOCKET_OPTION_REUSE_ADDR | 1 |
| socketSetSoNoCheckOption | SOCKET_OPTION_UDP_NO_CHECKSUM | UDP_SUPPORT == ENABLED |
| socketSetIpMulticastLoopOption | SOCKET_OPTION_IPV4_MULTICAST_LOOP | IPV4_SUPPORT == ENABLED |
| socketSetIpDontFragOption | SOCKET_OPTION_IPV4_DONT_FRAG | IPV4_SUPPORT == ENABLED |
| socketSetIpPktInfoOption | SOCKET_OPTION_IPV4_PKT_INFO | IPV4_SUPPORT == ENABLED |
| socketSetIpRecvTosOption | SOCKET_OPTION_IPV4_RECV_TOS | IPV4_SUPPORT == ENABLED |
| socketSetIpRecvTtlOption | SOCKET_OPTION_IPV4_RECV_TTL | IPV4_SUPPORT == ENABLED |

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/bsd-flag-setters-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_bsd_flag_setters_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_bsd_flag_setters_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_bsd_flag_setters_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_bsd_flag_setters_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
python3 proof/frama-c/codebase/verify_bsd_flag_setters_helpers.py --run FRESH --out FRESH_HELPERS
~~~
