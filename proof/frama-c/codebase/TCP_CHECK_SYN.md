# TCP SYN check

`tcpCheckSyn` passes **44/44 independent obligations**, including29 runtime checks, in an explicit no-send scope. The general candidate closes29/33: transmission termination, exits and one returned-error initialization obligation remain open. No production source changes or general registration were made.

The scope includes SYN clear, plus SYN+ACK when the socket state suppresses reset transmission. It retains all flag bits, full-width state/ACK/length values, NULL unused sockets, read-only inputs and partially initialized inactive fields. The actual reset helper is inlined with its annotations omitted; both real send branches remain and carry independently proved false assertions. The scoped contract establishes the exact status and absence of writes. It does not assume the send implementation is safe.

A partitioned caller covers every inactive state through intervals0..1,6 and9..UINT32_MAX. All51 call preconditions, five genuine assertions and the dependency clause validate. Its target-only replay passes3/3 remaining goals, with95Valid,56Dead and one deliberately false assertion. The original mixed caller lost the gaps between excluded state values and retained unknown preconditions; its raw report is preserved.

Full caller WP aborts on `Undefined array-size(uint8[])`, both before and after the interval split. A global-header control crashes with a duplicate initialization symbol. These are not complete caller proofs. The general Eva caller reaches an uninitialized `socket.rmss` in the actual send chain; the active-send test environment and helper closure remain unresolved, and its final deliberate-false assertion is not reached. No production defect is inferred from that incomplete caller.

**131,838 ASan/UBSan calls** pass in the no-send domain, including all no-SYN flag combinations, integer boundaries and full-width patterns, read-only/partial inputs, NULL unused sockets and complete frames. The native test view preserves both selected bodies after preprocessing and omits only the transmission implementation, replacing its external call with an aborting trap. Both direct-send and reset-send negative controls reach the trap and terminate withSIGABRT. No actual transmission behavior is certified.

Six distinct strict callers, a false-postcondition control,31 policy and15 feature tests pass. The independent proof has no union warning, implicit memory-model hypothesis or skipped inline contract; Frama-C's unsupported alignment/indirect-call checks remain noted. [Evidence](tcp-check-syn-results.json) preserves all attempts and hashes. The [candidate/replay patch](tcp-check-syn-proof.patch) is a scoped proof view, not a general production contract.

Replay from `CycloneTCP` into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_tcp_check_syn.py --run proof/frama-c/codebase/out-net-mac-third --scope general --out FRESH_GENERAL
python3 proof/frama-c/codebase/verify_tcp_check_syn.py --run proof/frama-c/codebase/out-net-mac-third --scope no-send --out FRESH_NO_SEND
python3 proof/frama-c/codebase/verify_tcp_check_syn_context.py --run proof/frama-c/codebase/out-net-mac-third --proof-run FRESH_NO_SEND --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_tcp_check_syn_native.py --run proof/frama-c/codebase/out-net-mac-third --out FRESH_NATIVE
~~~
