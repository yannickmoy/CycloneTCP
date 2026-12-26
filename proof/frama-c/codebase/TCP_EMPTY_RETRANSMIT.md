# Empty retransmission queues

Both empty-queue operations and the actual timer helper close **141/141 independent goals**, including71 runtime checks. `tcpFlushRetransmitQueue` closes34, `tcpUpdateRetransmitQueue`103, and `netStopTimer`4. The full caller closes23/23. Production sources remain unchanged.

Flushing requires a writable initialized NULL queue field; updating only requires it to be readable. Both need only the timer's `running` field writable, with no entry initialization. Other timestamps,sequence fields,RTO and counters may be unwritten. Exact queue/timer results, initialization and frames are checked, without blanket separation or whole-object validity requirements.

The local timer contract is refined to its single written field, and the unchanged actual body is independently proved. Both queue loops retain their original active bodies behind checked empty-head exclusions. Cast and unsupported-ownership warnings persist in those excluded bodies; this does not certify active allocation or byte modeling.

The full caller validates18 genuine assertions,16 queue-operation preconditions,two timer preconditions andfour dependency clauses. Its raw selected report is97Valid70Dead1deliberateFalse. Initial Eva retains three old-value relations that combinedWP closes; the library-entry companion recomputesEva and both reports remain intact. The31/85 baseline is Qed-only.

**262,146 ASan/UBSan calls** pass,131,073 per function, with full-width timer/counter patterns,partial inputs and completeSocket frames. Original timer,allocator,OS and endian bodies remain linked. Only the excluded libcfree path is abort-trapped; active queued controls reach it for both functions.

Two strict callers,three rejected false posts,actual-body/preprocessing audits,stable hashes and31policy/15feature tests pass. Unsupported alignment/function-pointer checks remain documented. Both candidates are unregistered. [Evidence](tcp-empty-retransmit-results.json); [candidate/replay patch](tcp-empty-retransmit-proof.patch).

Replay from `CycloneTCP`, using fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_tcp_empty_retransmit.py --run proof/frama-c/codebase/out-net-mac-third --scope empty --out FRESH_PROOF
python3 proof/frama-c/codebase/verify_tcp_empty_retransmit_native.py --run proof/frama-c/codebase/out-net-mac-third --out FRESH_NATIVE
~~~
