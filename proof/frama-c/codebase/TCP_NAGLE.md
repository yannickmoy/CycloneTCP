# TCP Nagle algorithm

The no-transmission, zero-event-mask scope closes **200/200 independent goals**, including104 runtime checks and24 event-helper preconditions. The full caller closes **29/29**. Production sources remain unchanged; active transmission and signaling remain open.

The scope permits either no queued data or a nonpositive signed usable window. Its expression follows the original C exactly, including unsigned subtraction,32-bit wrap and the64-bit buffer-size minimum. Full-width states, flags and arithmetic fields remain available. Only fields actually read need initialization; only `eventFlags` needs writable storage. MSS, receive-next and unused event fields may be unwritten. No blanket separation is imposed.

A checked exclusion retains the entire transmission suffix. Two invariants and a constant-zero variant close the loop that can only break. The source proof establishes `NO_ERROR`, zero event flags and output initialization. Missing send-callee assigns warnings are confined to the excluded calls; no active-send contract is accepted.

The merged wrapper/helper attempt schedules391 goals but reaches the120-second wall limit without exporting a report. **That attempt is not a success.** The helper contracts and complete body are byte-identical to the [separately proved zero-mask event helper](TCP_EVENTS.md), and all24 modular call preconditions pass. Its general signaling model limitation remains applicable.

The full caller validates58 target preconditions,eight genuine assertions andthree dependency clauses. Its raw selected statuses are316Valid85Dead1deliberateFalse. Initial Eva has one Unknown window invariant, closed independently and in the combined run. The library-entry companion recomputes Eva, and both exports are retained. The60/106 baseline is Qed-only.

**1,359,882 ASan/UBSan calls** pass, including835,585 with queued data and524,297 empty cases, full-width/wraparound patterns, readonly/partial inputs and complete Socket/interface frames. Only the excluded send function is replaced by a typed abort trap; a positive-window control reaches it. The actual Nagle and event bodies remain identical to their native preprocessed originals.

Two strict callers, a rejected false post, body/preprocessing audits, stable hashes and31policy/15feature tests pass. Unsupported alignment/function-pointer checks remain documented. The candidate is unregistered. [Evidence](tcp-nagle-results.json); [candidate/replay patch](tcp-nagle-proof.patch).

Replay from `CycloneTCP`, using fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_tcp_nagle.py --run proof/frama-c/codebase/out-net-mac-third --helper-run proof/frama-c/codebase/out-tcp-events-next/zero-first --scope no-send --out FRESH_PROOF
python3 proof/frama-c/codebase/verify_tcp_nagle_native.py --run proof/frama-c/codebase/out-net-mac-third --out FRESH_NATIVE
~~~
