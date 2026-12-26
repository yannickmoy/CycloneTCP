# TCP sequence acceptability

`tcpCheckSeqNum` closes **48/50 general obligations**, including all47 direct runtime checks and its exact normal-return status. Termination and exit behavior through transmission remain open. The explicit no-send scope closes **71/71 independent goals**; production sources remain unchanged and the function is not registered as generally proved.

The scope permits accepted sequences, or rejected sequences with RST set. It retains full32-bit window/sequence fields and full64-bit lengths, including wraparound and windows beyond the signed half-range. The acceptance formula follows the original C conversions and signed comparisons; it is not an RFC conformance theorem. Guarded field requirements allow accepted packets with unwritten flags and nonempty zero-window resets with unwritten sequence and next-sequence fields. No whole-object validity or separation is imposed.

The real acknowledgment-send branch remains with an independently checked false assertion. The scoped contract proves exact status, no writes, termination and exits. Its initial conditional dependency regions were too precise for the caller analysis; the final clause conservatively includes all potentially read fields without changing initialization or validity requirements.

The target-only caller replay passes3/3 remaining goals, with114Valid,54Dead and one deliberately false assertion. All50 caller preconditions, seven genuine assertions and the dependency clause validate. Full local-header caller WP aborts on `Undefined array-size(uint8[])`. Global-header controls instead crash with a duplicate initialization symbol. The first global variant also invalidated an unused-field assertion through static initialization; the corrected variant removes that inapplicable check and still crashes. Local partial-input checks remain intact. None of these diagnostics is called a full caller WP proof.

**2,101,252 ASan/UBSan calls** pass against an independent unsigned bit-sign oracle, covering full-width arithmetic patterns, boundaries, packed offsets0/1/3, read-only and partial inputs, and complete byte frames. The native view preserves the selected body after preprocessing and omits only the transmission implementation, replacing its external call with an aborting trap. A send-triggering control reaches the trap and terminates withSIGABRT. Actual transmission is not certified. The general Eva caller lacks initialized `socket.rmss` on that send path, so its final false control is not reached; this is not a reported production defect.

Seven strict native callers, a false-postcondition control,31 policy and15 feature tests pass. No union warning, implicit memory-model hypothesis or skipped statement contract occurs in the scoped source proof; unsupported alignment/indirect-call guards remain documented. [Evidence](tcp-check-seq-results.json) includes raw attempts, hashes and annotation counts. The [candidate/replay patch](tcp-check-seq-proof.patch) is scoped and not installed as a general contract.

Replay from `CycloneTCP` into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_tcp_check_seq.py --run proof/frama-c/codebase/out-net-mac-third --scope general --out FRESH_GENERAL
python3 proof/frama-c/codebase/verify_tcp_check_seq.py --run proof/frama-c/codebase/out-net-mac-third --scope no-send --out FRESH_NO_SEND
python3 proof/frama-c/codebase/verify_tcp_check_seq_context.py --run proof/frama-c/codebase/out-net-mac-third --proof-run FRESH_NO_SEND --mode local_target_only --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_tcp_check_seq_native.py --run proof/frama-c/codebase/out-net-mac-third --out FRESH_NATIVE
~~~
