# Socket event registration

socketRegisterEvents closes **94/94 independent goals**, including 22 runtime checks and 50 helper preconditions. Supported TCP, UDP and raw sockets have an effective zero mask. NULL sockets accept all masks; unsupported socket types retain full-width replacement/OR semantics. General active signaling remains open. Production sources are unchanged.

The contract reads only guarded fields, permits uninitialized output flags and OS event/mutex storage, and requires no blanket separation. It proves exact mask and user-event updates, zero supported flags, initialization, bounded writes and termination. Actual lock helpers close **12/12** fresh goals. Exact TCP and UDP/raw helper views reuse separately checked **191/191** and **112/112** certificates.

The full partitioned caller closes **19/19** supplementary goals: 794 Valid, 36 Dead and one deliberate false assertion, including 28 genuine assertions, 351 target preconditions and six From clauses. All preconditions already validate in Eva. Separate unsupported-type calls cover 0 and 5 through UINT32_MAX. The original mixed caller also closes 55/55; its initial Eva report has more interval-related Unknowns. The 12/43 Qed baseline is diagnostic.

**851,970 registrations and 786,432 NULL calls** pass ASan/UBSan with all original bodies and complete frame comparisons. This includes 65,536 embedded socketTable cases with event pointers into the socket and comparison of the containing NetContext. No definitions are omitted and no traps substitute for helpers.

Three strict callers, two rejected negative posts, parsed-body and exact helper-reuse audits, token/preprocessing equality, stable input hashes, pinned tools and 31 policy/15 feature tests pass. Active signaling and the previously documented signed/unsigned event-alias model limitation remain open.

[Evidence](socket-register-events-results.json); [candidate and replay patch](socket-register-events-proof.patch).

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_socket_register_events.py --run proof/frama-c/codebase/out-net-mac-third --tcp-helper-run proof/frama-c/codebase/out-tcp-events-next/zero-first --datagram-helper-run proof/frama-c/codebase/out-datagram-events-next/zero-second --scope silent --context partitioned --out FRESH_PROOF
python3 proof/frama-c/codebase/verify_socket_register_events_native.py --run proof/frama-c/codebase/out-net-mac-third --out FRESH_NATIVE
~~~
