# BSD flag setters

[Evidence](bsd-more-flag-setters-results.json), [annotation patch](bsd-more-flag-setters-annotations.patch).

Six setters pass **51/51 independent goals** each, including fifteen runtime/initialization checks. socketSetIpv6DontFragOption passes **35/35**, including nine runtime/initialization checks; its body does not call the lock helpers. The total is341 independent goals. All 28 target From clauses pass. The actual errno helper passes four goals, netLock/netUnlock pass five each, and osAcquireMutex/osReleaseMutex pass one frame goal each. Those two empty backend bodies have no direct RTE-generating operations; their reviewed exception is explicit in the integrity checker. All applicable helper effect clauses pass in each caller profile; DONTFRAG calls only the errno helper.

For sufficient signed lengths, every nonzero signed input sets the specified bit and zero clears it, preserving all other uint32 option bits. Short buffers return SOCKET_ERROR and store EFAULT while preserving options. Guarded errno preservation allows an initially uninitialized errno on success. The original valid objects, initialized input/options and separation requirements remain. Six setters also retain their valid context and initialized context-pointer requirements; DONTFRAG has neither requirement. No NetContext separation requirement or boolean input restriction was added.

Each full-domain caller passes twelve supplemental goals and all fifteen assertions. Six callers have84 selected Valid properties each, and DONTFRAG has70; total84 goals/574 properties. Eva validates twelve assertions and WP discharges the remaining three. The six lock-using callers retain an uninitialized mutex in valid NetContext storage under the actual empty backend. DONTFRAG retains an uninitialized socket.netContext and socket.state. This is a sequential no-RTOS proof, not an arbitrary-RTOS or concurrency guarantee.

ASan/UBSan execute 9031694 calls, 1290242 per function, using the actual setters and helpers: 4096 seeds in three uint32 flag partitions, five signed values including zero/INT_MIN/INT_MAX, three object/input positions, seven signed lengths, all 256 object patterns and two valid NetContexts. Expected flag updates use an arithmetic bit reference. Complete Socket/input frames are checked per call and NetContext frames per seed group; two further calls per function use minimally initialized storage and const input. DONTFRAG leaves its context-pointer bytes untouched in the patterned cases and leaves that pointer uninitialized in its minimal controls. These finite controls do not exhaust the input domains.

The initial shared candidate unnecessarily required initialized/valid netContext for DONTFRAG. Comparing the original contract and actual body exposed the mismatch. The second complete run removes those two conditions, restores the original domain, and adds uninitialized-context caller/native controls. Initial inputs and both manifests are retained; the stronger first candidate is not the accepted theorem. No executable correction was made.

The accepted x86_64 profile enables each listed feature, uses signed int32 input/lengths, the pinned no-RTOS backend and default empty BSD_SOCKET_SET_ERRNO hook. The actual helper and ten custom-hook native controls are rechecked, and the proof header rejects that nonempty hook. Disabled feature paths, other RTOS backends and custom errno hooks are outside the theorem. Frozen proof runs pass strict native caller compilation, token/preprocessing equality, frozen input checks, 31 policy tests and twelve feature tests. No executable C, installed model, new axiom or assumed replacement helper changed.

The original proof logs retain the runner status unreviewed_target. The subsequent review changes only the selected registry reviewed flags from false to true; all proof settings and sources are checked unchanged. The review decision is recorded separately from those immutable logs.

| Function | Option bit | Feature guard |
| --- | --- | --- |
| socketSetIpv6MulticastLoopOption | SOCKET_OPTION_IPV6_MULTICAST_LOOP | IPV6_SUPPORT == ENABLED |
| socketSetIpv6OnlyOption | SOCKET_OPTION_IPV6_ONLY | IPV6_SUPPORT == ENABLED |
| socketSetIpv6DontFragOption | SOCKET_OPTION_IPV6_DONT_FRAG | IPV6_SUPPORT == ENABLED |
| socketSetIpv6PktInfoOption | SOCKET_OPTION_IPV6_PKT_INFO | IPV6_SUPPORT == ENABLED |
| socketSetIpv6RecvTrafficClassOption | SOCKET_OPTION_IPV6_RECV_TRAFFIC_CLASS | IPV6_SUPPORT == ENABLED |
| socketSetIpv6RecvHopLimitOption | SOCKET_OPTION_IPV6_RECV_HOP_LIMIT | IPV6_SUPPORT == ENABLED |
| socketSetTcpNoDelayOption | SOCKET_OPTION_TCP_NO_DELAY | TCP_SUPPORT == ENABLED |

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/bsd-more-flag-setters-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_bsd_more_flag_setters_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_bsd_more_flag_setters_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_bsd_more_flag_setters_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_bsd_more_flag_setters_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
python3 proof/frama-c/codebase/verify_bsd_more_flag_setters_helpers.py --run FRESH --out FRESH_HELPERS
~~~
