# TCP listening

`tcpListen` closes **58/58 independent goals**, including 10 runtime checks and 26 helper preconditions. It covers successful CLOSED-to-LISTEN transitions with a zero event mask, and already-connected errors for every other uint32 state. Production sources remain unchanged. Nonzero signaling remains open under the [event-model limitation](TCP_EVENTS.md).

Error paths require only readable initialized state. Success requires guarded access to the state, queue size, event flags, event mask, interface and opaque SYN queue. Queue size and event flags need no entry initialization; unused queue contents, event objects and close/reset flags may remain unwritten. Full uint32 backlog values are retained, with exact default/capped size, state, result, initialization and frame guarantees. No blanket separation is imposed.

The actual state/event helper contracts and bodies exactly match their completed **240/240 checkpoint**, after normalizing include paths. That evidence is explicitly reused. The corrected merged 298-goal family attempt hit its 120-second wall limit without a report. Earlier stale-header and incomplete-structure failures remain available. The final view omits the header's placeholder contract because Socket is incomplete there; the function definition carries the checked contract. Disabling initialization-hypothesis filtering closes the queue-size initialization postcondition. Executable C remains identical.

The full caller closes **12/12**, with 12 valid assertions, 48 valid target call preconditions and nine valid dependency clauses. Its raw selected report is 279 Valid, 93 Dead and one deliberately false assertion. Initial Eva's four unresolved state/backlog relations close in the combined run.

**786,435 native calls** pass ASan/UBSan: 283,997 successes and 502,438 errors. Tests cover full-width states/backlogs, opaque queues, NULL interfaces, read-only and partial error inputs, and complete Socket/interface/queue-node frames. All original bodies remain, with no traps or omitted definitions. Two strict callers, a rejected false post, actual-body/preprocessing audits, stable inputs and 31 policy/15 feature tests pass. The 7/12 baseline is Qed-only.

[Evidence](tcp-listen-results.json); [candidate and replay patch](tcp-listen-proof.patch).

Replay from `CycloneTCP` into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_tcp_listen.py --run proof/frama-c/codebase/out-net-mac-third --helper-run proof/frama-c/codebase/out-tcp-change-state-next/zero-first --scope zero-mask --out FRESH_PROOF
python3 proof/frama-c/codebase/verify_tcp_listen_native.py --run proof/frama-c/codebase/out-net-mac-third --out FRESH_NATIVE
~~~
