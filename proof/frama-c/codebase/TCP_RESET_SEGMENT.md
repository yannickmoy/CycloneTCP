# TCP reset sender

`tcpSendResetSegment` passes **21/21 independent goals**, including13 runtime checks, when its state suppresses transmission. Its **full caller replay passes4/4**, with16 caller preconditions, four genuine assertions and the dependency clause Valid. The general candidate remains13/16 because transmission termination, exits and returned-error initialization are open. Production sources remain unchanged.

The scope excludes SYN_SENT, SYN_RECEIVED, ESTABLISHED, CLOSE_WAIT, FIN_WAIT_1 and FIN_WAIT_2. It retains all other32-bit state values, arbitrary sequence values, read-only sockets and sockets with only the state field initialized. The real send branch remains with an independently checked false assertion. The contract proves exact NO_ERROR return and no writes. Dead send properties are not counted as evidence for the transmission implementation.

**131,068 ASan/UBSan calls** pass over state/sequence patterns, read-only and partial inputs, and complete Socket frames. The native view preserves the selected body after preprocessing, omits only the transmission implementation, and links an aborting trap. A send-triggering negative control reaches that trap and terminates withSIGABRT. No actual transmission behavior is certified.

The general test caller reaches uninitialized `socket.rmss` inside the send chain. That caller lacks a complete active-send environment; its deliberate-false suffix is not reached, and no production defect is inferred. The scoped caller report contains43Valid,50Dead and one deliberately false assertion. Unlike the preceding SYN-wrapper caller, it needs no flexible-array header and completes full WP translation. Its first complete-application WP replay nevertheless warned about union initialization in the read-only Socket fixture. The final companion uses library-entry mode; this reruns Eva with a broader global context and removes that initializer warning. The initial Eva report and all earlier diagnostics remain separate. The final21/21 independent proof and4/4 companion replay use the maintained driver.

Three strict native callers, a false-postcondition control,31 policy and15 feature tests pass. No union warning, implicit model hypothesis or skipped statement contract occurs in the scoped proof; unsupported alignment/indirect-call checks remain noted. [Evidence](tcp-reset-segment-results.json) includes raw attempts, hashes and annotation counts. The [scoped candidate/replay patch](tcp-reset-segment-proof.patch) is not applied as a general production contract.

Replay from `CycloneTCP` into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_tcp_reset_segment.py --run proof/frama-c/codebase/out-net-mac-third --scope general --out FRESH_GENERAL
python3 proof/frama-c/codebase/verify_tcp_reset_segment.py --run proof/frama-c/codebase/out-net-mac-third --scope no-send --out FRESH_NO_SEND
python3 proof/frama-c/codebase/verify_tcp_reset_segment_native.py --run proof/frama-c/codebase/out-net-mac-third --out FRESH_NATIVE
~~~
