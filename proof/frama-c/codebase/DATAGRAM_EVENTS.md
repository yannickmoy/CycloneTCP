# UDP and raw-socket event updates

`udpUpdateEvents` and `rawSocketUpdateEvents` each close **56/56 independent goals**, including 35 runtime checks, with a zero event mask. Both protocols remain enabled. The functions set event flags to zero, initialize that field, terminate and preserve other storage. Production sources remain unchanged; general signaling remains open.

Only event flags need be writable. The contract reads the event mask, interface pointer, receive-queue pointer and conditional link-state field. It permits NULL or opaque queues without reading queue contents. State, type, OS event and user-event fields may remain unwritten. No blanket separation is imposed. The original signal calls remain behind checked exclusions. Header placeholders are omitted in the proof view because NetInterface is incomplete at early declaration; the checked definition contracts are linked across units.

The full caller closes **6/6** supplementary termination/exits goals. Its complete selected report is 164 Valid, 24 Dead and one deliberately false assertion, including 14 genuine assertions, 48 target call preconditions and two dependency clauses. The 36/78 baseline is Qed-only.

**524,290 native calls** pass ASan/UBSan, 262,145 per function, with full Socket/interface/queue-node frame comparisons and partial inputs. All original bodies remain, without omitted definitions or traps. Two false-post controls and two controls removing the zero-mask restriction leave their selected obligations unproved. Two strict callers, body/preprocessing audits, stable inputs and 31 policy/15 feature tests pass. Initial header-typing and strict-profile failures are preserved.

[Evidence](datagram-events-results.json); [candidate and replay patch](datagram-events-proof.patch).

Replay from `CycloneTCP` into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_datagram_events.py --run proof/frama-c/codebase/out-net-mac-third --scope zero-mask --out FRESH_PROOF
python3 proof/frama-c/codebase/verify_datagram_events_native.py --run proof/frama-c/codebase/out-net-mac-third --out FRESH_NATIVE
~~~
