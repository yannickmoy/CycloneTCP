# TCP event waiting

`tcpWaitForEvents` closes **63/63 independent goals**, including13 runtime checks, for NULL sockets or a zero event mask. Actual no-RTOS reset/wait/lock/mutex helpers close **25/25**, including6 runtime checks. The already checked zero-mask event helper is reused with exact contract/body identity. Nonzero signaling remains open under the [event-model limitation](TCP_EVENTS.md). Production sources and installed models remain unchanged.

NULL sockets permit every uint32 mask and timeout. NonNULL sockets need only the three written event fields writable, without entry initialization, and guarded reads of the fields actually used by the event update. Mutex and unused Socket fields may remain unwritten. No blanket separation is imposed. Return value, event mask, event flags and internal event become zero; frame and initialization posts are checked. The actual no-RTOS wait ignores timeout, and its mutex helpers are empty. This is not a threaded waiting theorem.

The full caller has10 valid assertions,90 caller-precondition instances and8 valid dependency clauses. Its6/6 supplemental goals cover termination/exits; the complete selected property report is363Valid19Dead1deliberateFalse. An initial Unknown helper result dependency was corrected by declaring the event value's indirect branch dependency. The2/17 baseline is Qed-only.

**2,097,153 actual wait calls and2,097,153 direct OS-helper calls** pass ASan/UBSan, including partial inputs, full-width patterns and complete Socket/interface/context frame comparisons. No definitions are omitted and no callees are trapped. Two strict callers,three rejected false posts,actual-body/token audits,stable inputs and31policy/15feature tests pass. Empty mutex bodies have explicit no-direct-RTE exceptions. The unselected netInit callback-type warning and unsupported alignment/function-pointer guards remain recorded.

[Evidence](tcp-wait-events-results.json); [candidate and replay patch](tcp-wait-events-proof.patch).

Replay from `CycloneTCP` into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_tcp_wait_events.py --run proof/frama-c/codebase/out-net-mac-third --helper-run proof/frama-c/codebase/out-tcp-events-next/zero-first --scope zero-mask --out FRESH_PROOF
python3 proof/frama-c/codebase/verify_tcp_wait_events_native.py --run proof/frama-c/codebase/out-net-mac-third --out FRESH_NATIVE
~~~
