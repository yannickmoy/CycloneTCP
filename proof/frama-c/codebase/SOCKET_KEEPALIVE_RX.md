# Standalone socket keep-alive and receive-buffer helpers

[Evidence](socket-keepalive-rx-results.json), [proof configuration/caller patch](socket-keepalive-rx-annotations.patch).

socketEnableKeepAlive passes **84/84 independent goals** (eleven runtime/initialization checks); socketSetRxBufferSize passes **62/62** (three direct checks). Their actual callees pass thirteen and 57 goals respectively: no-RTOS locks/mutexes plus the actual embedded clock for keep-alive, and TCP state/window-scale functions for RX. Target proofs are not counted again in those callee totals. Empty mutex no-RTE exceptions are explicit.

These functions previously had successful callee proofs in the BSD wrapper investigations but remained unreviewed standalone entries. This batch supplies their own target configurations, callers, dependency checks and native controls. It reuses the already body-verified contracts and positive/negative controls documented in [BSD keep-alive](BSD_KEEPALIVE_TOGGLE.md) and [BSD receive-buffer](BSD_RECEIVE_BUFFER_SETTER.md); no new model, helper contract or axiom is introduced.

The core/socket.c proof profile now explicitly enables TCP window scaling. The existing keep-alive feature is enabled too. A new regression test pins the socket profile; unrelated core/tcp.c and core/net.c profiles retain their behavior. Historical results retain their original profiles and hashes and are not recertified by this change. The reviewed default RX maximum is 22880, guarded at no more than UINT16_MAX for exact zero-shift claims. The actual scale helper is separately proved over its full original input domain using the existing checked range tactic.

Keep-alive accepts NULL, returns ERROR_INVALID_PARAMETER without writes, and otherwise returns NO_ERROR. Zero normalizes the enabled flag to FALSE and preserves probes/time; any nonzero signed value normalizes it to TRUE, resets probes and initializes time. The existing socket/clock separation and conditional clock initialization are explicit. The actual embedded clock body is expanded without a clock declaration contract, and a parsed-body audit checks the systemTicks read and absence of a remaining clock call. Timestamp equality at function exit, asynchronous updates and clock accuracy are not claimed.

RX accepts the full size_t domain. NULL returns ERROR_INVALID_PARAMETER. A non-STREAM socket or non-CLOSED state returns ERROR_INVALID_SOCKET before size validation. Zero or an oversized request returns ERROR_INVALID_PARAMETER. Valid sizes set the buffer and initialize the zero shift in this profile. Error paths can leave previously uninitialized outputs unwritten. No old receive-buffer initialization is required by this core helper, unlike its BSD wrapper's original contract.

The callers place Socket inside its owning NetContext. Keep-alive passes ten supplemental goals and all 116 selected properties; RX passes thirteen and all 83. All thirty assertions pass after WP (twelve per caller in Eva alone). The twelve target From clauses, TCP-state and scale helper clauses, and all relevant lock/mutex frames validate. No selected Dead property is counted.

ASan/UBSan execute **2064393 calls**: 737284 keep-alive and 1327109 RX. Matrices span 4096 seeds; signed enable extremes and six clock values; six size_t partitions including UINT64_MAX and 2^32 neighborhoods; uint32 socket types/states including unknown values; three positions; NULL/live sockets; all 256 old-field patterns; full frames; minimally initialized errors; and containing-context cases. These finite controls do not exhaust the input domains.

Native token/preprocessing equality, two strict caller builds, stable hashes, 31 policy tests and fourteen feature tests pass. Production executable C and existing model contracts are unchanged. Raw logs retain unreviewed_target; subsequent registration changes only the two reviewed flags, checked against the original registry hash and unchanged proof settings.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/socket-keepalive-rx-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_socket_keepalive_rx_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_socket_keepalive_rx_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_socket_keepalive_rx_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_socket_keepalive_rx_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
python3 proof/frama-c/codebase/verify_socket_keepalive_rx_helpers.py --run FRESH --out FRESH_HELPERS
~~~
