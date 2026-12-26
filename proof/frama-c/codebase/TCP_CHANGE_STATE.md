# TCP state transitions

The zero-event-mask scope closes **49/49 independent goals**, including seven runtime checks and all 24 preconditions of the event helper. A fresh merged proof closes **240/240** for the wrapper and helper together, including 139 runtime checks. Production sources remain unchanged; general signaling remains open.

The contract retains full-width old and new states. It requires the old state to be initialized only when entering CLOSED, and writable closure/reset flags only on branches that write them. Other transitions permit an unwritten old state and flags. State-dependent event prerequisites refer to the new state. No blanket separation is imposed. Exact state, flag, initialization and conditional frame properties are checked.

The full caller closes **20/20** goals, validates eleven genuine assertions and all five dependency clauses. Raw companion statuses are {'Dead': 13, 'Valid': 358, 'Invalid or unreachable': 1}. Initial Eva retains seven Unknown state/flag/frame properties; independent and combined WP close them. The library-entry companion recomputes Eva; both exports remain intact. The baseline4/9 is Qed-only, not a portfolio failure.

**786,436 ASan/UBSan calls** pass with the original state-change function, event helper and no-RTOS backend, complete Socket/interface frame checks, full-width patterns, partial inputs and readonly interface storage. No callees are omitted or trapped. False normal and always-reset-on-CLOSED posts are rejected. Two strict callers, source/preprocessing audits, stable hashes and 31 policy/15 feature tests pass.

The [event helper's zero-mask contract](TCP_EVENTS.md) is reused unchanged and freshly proved in this view. Its general signaling path has a concrete signed/unsigned Typed-model counterexample and is not certified here. Toolwide unsupported alignment/function-pointer guards also remain documented. This scoped candidate is unregistered.

[Evidence](tcp-change-state-results.json) includes raw reports, hashes and annotation counts; [candidate/replay patch](tcp-change-state-proof.patch).

Replay from `CycloneTCP`, using fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_tcp_change_state.py --run proof/frama-c/codebase/out-net-mac-third --helper-run proof/frama-c/codebase/out-tcp-events-next/zero-first --scope zero-mask --out FRESH_PROOF
python3 proof/frama-c/codebase/verify_tcp_change_state_native.py --run proof/frama-c/codebase/out-net-mac-third --out FRESH_NATIVE
~~~
