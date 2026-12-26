# TCP receive-window update

The general `tcpUpdateReceiveWindow` candidate closes **39/41 independent goals**, including all39 direct runtime checks. Termination and exit behavior through `tcpSendSegment` remain open. A separately stated scope in which no acknowledgment is sent closes **59/59 independent goals** and **22/22 supplemental caller goals**. Production contracts and executable C remain unchanged; the function is not registered as generally proved.

The scope is `next_window < threshold || old_window >= threshold`, where the expressions match the original C computation and `threshold=min(rmss,rxBufferSize/2)`. The real send branch remains in the proof view with an independently proved `assert scope_no_send: \false`. It is not replaced by a success stub or assumed unreachable. The four input fields must be readable and initialized; receive-window writability is required only when updated. Read-only inactive storage, size_t's full64-bit domain, uint32 window arithmetic, unsigned underflow and truncation are retained.

The first scoped attempt closed58/59 goals. Its arithmetic annotation omitted an intermediate size_t conversion that C performs after the first subtraction. Explicitly matching that conversion closes the postcondition without changing the theorem's integer domain. The final scoped proof checks all39 direct RTE obligations, conditional frame, exact updated value, initialization, termination, exit behavior and unreachable-send assertion. A final audit found an implicit separation hypothesis on the excluded send callee in earlier attempts. The third replay keeps both referenced globals addressable with `-wp-alias-vars systemTicks,NET_DEFAULT_TX_ANCILLARY`; all59 goals still pass and no memory-model hypothesis remains.

The raw combined report contains **96Valid,57Dead,4PartiallyProven and2InvalidOrUnreachable** properties. Its22 generated WP goals pass, the target From clause validates, and all54 caller preconditions and five genuine caller assertions validate. One rejected assertion is the deliberately false caller control; the other is the unreachable `scope_no_send` assertion. Four target statuses remain partially proven through that raw dependency. The independent scope proof supplies the explicit composition argument; the stored statuses are not rewritten. Dead send/helper properties are not counted as proof of the acknowledgment path. General Eva reaches the unresolved `ipAllocBuffer` interface/pointer behavior inside `tcpSendSegment`.

**2,102,108 ASan/UBSan calls** pass in the no-send domain, with853 send-triggering combinations excluded by the separate oracle. The tests cover fullwidth capacity/window patterns, uint64-to-uint32 wrap, threshold boundaries, read-only inactive storage and complete Socket byte frames. The native test view preserves the selected receive-window body exactly after preprocessing, omits only the send implementation, and links its declaration to an aborting trap. A separate send-triggering control reaches that trap and exits withSIGABRT. No native claim is made about the actual send chain. The first attempt using linker wrapping alone failed to link because the same-unit send reference remained internally resolved; its log is retained.

Seven strict native caller checks, a false-postcondition rejection, all31 policy and15 feature tests, input freeze checks and pinned tool-version checks pass. [Evidence](tcp-receive-window-results.json) preserves all attempts; the [scoped candidate and replay patch](tcp-receive-window-proof.patch) is not applied to production files.

Replay from `CycloneTCP` into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_tcp_receive_window.py --run proof/frama-c/codebase/out-net-mac-third --scope baseline --out FRESH_BASELINE
python3 proof/frama-c/codebase/verify_tcp_receive_window.py --run proof/frama-c/codebase/out-net-mac-third --scope general --out FRESH_GENERAL
python3 proof/frama-c/codebase/verify_tcp_receive_window.py --run proof/frama-c/codebase/out-net-mac-third --scope no-send --out FRESH_NO_SEND
python3 proof/frama-c/codebase/verify_tcp_receive_window_native.py --run proof/frama-c/codebase/out-net-mac-third --out FRESH_NATIVE
~~~
