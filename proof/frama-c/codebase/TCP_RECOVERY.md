# TCP fast retransmission and recovery

Three scoped contracts close **117 independent goals**, including 50 runtime checks. A fresh merged replay also checks the actual retransmission helper, closing **368/368** goals in total. Production sources remain unchanged; active retransmission is not certified.

| Function | Independent goals | Caller WP |
| --- | ---: | --- |
| `tcpFastRetransmit` | 53/53 | Full caller 7/7 |
| `tcpFastRecovery` | 42/42 | Target only 11/11; full caller translation fails |
| `tcpFastLossRecovery` | 22/22 | Target only 3/3; full caller translation fails |

Fast retransmit requires an empty queue. The two recovery functions require that only for partial acknowledgments: full acknowledgments retain the legitimate case where the queue pointer and other unused fields are unwritten. Contracts use field-level validity and initialization, conditional congestion-window writability, and no blanket separation. They retain full 32-bit sequence/window/acknowledged-byte values and full 16-bit MSS values. Exact threshold, recovery point, window and state postconditions follow the original C arithmetic, including wraparound; this is not an RFC conformance theorem.

All 24 calls' modular helper preconditions pass. The [pre-allocation retransmission helper](TCP_RETRANSMIT.md) is unchanged and freshly rechecked in the merged view. Its excluded suffix still produces union, cast and flexible-array warnings; the earlier arithmetic exclusion audit applies. The three wrapper-only source proofs have no union warning, implicit model hypothesis or skipped statement contract. The profile enables congestion control, uses threshold 3 and disables TCP tracing; other configurations remain unproved.

Full callers for recovery and loss recovery abort on `Undefined array-size(uint8[])`. Target-only replays preserve the exact caller bytes and validate 59 wrapper call preconditions, 12 generator preconditions, eight genuine assertions, seven wrapper dependency locations and the helper dependency. The three selected reports contain 94, 112 and 68 Valid rows, each with 142 Dead rows and one deliberately false assertion. These are not full caller WP proofs for the two header-based functions.

Fresh family Eva retains seven Unknown post/frame properties, with all eight dependency locations Valid; independent WP and the separate caller replays provide their closure. Raw reports remain intact. Library-entry companion commands recompute Eva, so their reports remain distinct from the original application-entry exports. Baselines are Qed-only diagnostics, not full portfolio failures.

**2,753,541 ASan/UBSan calls** pass, covering every 16-bit MSS, full-width arithmetic patterns, signed-comparison boundaries, packed header offsets 0/1/3, readonly/partial inputs, complete frames and 1,024 GCC union-overlay aliases between input ACKs and output fields. Both false “input ACK unchanged” claims are rejected by WP, as are three false normal postconditions. A queued active-transmission control reaches the allocator trap. Native selected bodies remain identical to the originals; only excluded callees are trapped.

Seven strict native callers and the parsed-body/merged-contract audits pass. The batch also passed 31 policy and 15 feature tests. [Evidence](tcp-recovery-results.json) includes raw attempts, hashes, tools, qualifications and annotation counts. The [merged candidate/replay patch](tcp-recovery-proof.patch) is scoped and unregistered.

Run from `CycloneTCP`, using fresh directories. Repeat the individual command for each function, then merge the three resulting directories named `retransmit-first`, `recovery-first`, and `loss-first`:

~~~sh
python3 proof/frama-c/codebase/verify_tcp_recovery.py --run proof/frama-c/codebase/out-net-mac-third --helper-run proof/frama-c/codebase/out-tcp-retransmit-next/blocked-second --function tcpFastRecovery --scope empty-queue --out FRESH_ROOT/recovery-first
python3 proof/frama-c/codebase/verify_tcp_recovery_context.py --proof-run FRESH_ROOT/recovery-first --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_tcp_recovery_family.py --run proof/frama-c/codebase/out-net-mac-third --proof-root FRESH_ROOT --out FRESH_FAMILY
python3 proof/frama-c/codebase/verify_tcp_recovery_native.py --run proof/frama-c/codebase/out-net-mac-third --out FRESH_NATIVE
~~~
