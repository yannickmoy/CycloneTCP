# TCP send-window update

`tcpUpdateSendWindow` passes **105/105 independent goals**, including **76 runtime-safety checks**, with the actual persist-timer, timer-start and no-RTOS clock bodies inlined. The clock separately passes **2/2**. A target-only combined replay passes **19/19** goals and validates every target property. General registration remains open because full caller WP translation fails and one caller assertion remains Unknown. Production C/H files and installed models are unchanged.

The candidate contract requires only the fields read along each path. Stale sequence numbers can return before acknowledgment/window fields are initialized; unchanged-window cases retain read-only Socket storage. It admits all uint16 advertised windows, uint32 state values and every defined shift count from 0 through 31. Scaling can wrap to zero and legitimately enter the persist-timer path. Writability is conditional on actual updates. No source/header separation, whole-Socket validity, or exact entry-value sequence/ACK copy guarantee is imposed. The proved posts cover the scaled window, maximum window and initialized output/timer fields.

This is the TCP/window-scaling-enabled, low-trace, no-RTOS profile with identity tick conversion. No other backend, disabled-scaling configuration or asynchronous clock behavior is claimed. Helper annotations are omitted only in temporary views; all actual helper statements and their RTE obligations remain. The final parsed target has no residual helper call or statement contract. Native preprocessing matches both original translation units, and normalized token checks confirm annotation-only views. The final independent run has no union warning, implicit memory-model hypothesis or skipped statement contract. Tool-wide unsupported alignment and indirect-call guard warnings remain; this call chain has no indirect calls, and native checks exercise packed offsets 0, 1 and 3.

The original-contract baseline closes **51/76** goals. Earlier annotated attempts closed105/105 but retained inlined helper annotations that WP skipped; they are preserved as diagnostics. Redirecting the initial `net.h` include as well as direct helper includes prevents original declarations from reappearing through preprocessing.

All **nine From clauses** and **148 caller preconditions** validate. General Eva has266Valid,4Unknown and one deliberately false assertion. Target-only combined checking has271Valid,oneUnknown and the rejected false assertion; the sole Unknown is the caller's maximum-window monotonicity assertion. Full caller checking with a local `TcpHeader` aborts with `Undefined array-size (uint8[])`, including isolated stale and persist cases. Moving the header to global storage instead triggers `Duplicate definition (Definitions.Symbol:IsInit_S109)` and model warnings. Those attempts have no successful report and do not close the caller gap.

**2,266,498 ASan/UBSan calls** pass through original production bodies. They cover every advertised uint16 window at every defined shift count, modular sequence boundaries, wrap-to-zero persist paths, packed offsets, read-only inactive inputs and complete Socket/packet byte frames. Finite tests do not establish all aliasing or concurrent-clock behaviors. Nine native caller compilations pass, a deliberately false postcondition is rejected, and all31 policy and15 feature tests pass.

[Evidence](tcp-send-window-results.json) preserves input/command/tool hashes and failures. The [candidate annotation and driver patch](tcp-send-window-proof.patch) is reviewable but is not applied to production contracts. Replay from `CycloneTCP` into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_tcp_send_window.py --run proof/frama-c/codebase/out-net-mac-third --baseline --out FRESH_BASELINE
python3 proof/frama-c/codebase/verify_tcp_send_window.py --run proof/frama-c/codebase/out-net-mac-third --out FRESH_BODY
python3 proof/frama-c/codebase/verify_tcp_send_window_context.py --run proof/frama-c/codebase/out-net-mac-third --proof-run FRESH_BODY --out FRESH_CONTEXT --modes general_target_only
python3 proof/frama-c/codebase/verify_tcp_send_window_native.py --run proof/frama-c/codebase/out-net-mac-third --out FRESH_NATIVE
~~~

The full caller failure can be replayed with context mode `general`; add `--global-header` for the separate global-storage diagnostic. The maintained context driver was exercised in `context-final`; earlier diagnostic drivers and the native driver's original `/tmp` invocation are archived with matching hashes.
