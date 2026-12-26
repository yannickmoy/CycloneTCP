# TCP retransmission before allocation

`tcpRetransmitSegment` closes **251/251 independent goals**, including118 generated runtime checks, in a stated pre-allocation scope: the queue is empty, or its first item is longer than `smss`. It returns `NO_ERROR`, performs no writes and terminates. Active retransmission remains unproved; production sources are unchanged.

The first item length is32-bit `uint_t`, the accumulator is64-bit `size_t`, and `smss` is16-bit. The contract preserves every length greater than `smss`, field-only/read-only inputs, an empty queue with unwritten `smss`, and a nonempty item with only its length initialized. A NULL-or-object-pointer requirement covers reading the stored queue pointer; no whole-item validity or blanket separation is imposed.

A checked false assertion excludes allocation and all subsequent copies, counters and transmission, retaining the complete original body. The printed exclusion obligation is a contradiction between unsigned integer bounds and opposing length comparisons, without union or callee terms. Typed union, flexible-array and cast warnings remain in the excluded suffix, alongside incomplete callee specifications and unsupported toolwide guards. These warnings are retained; this result does not certify active transmission or the general memory model.

The caller closes38/38 WP goals. Its raw selected report is63Valid,135Dead and one deliberately false assertion; all24 call preconditions, six genuine assertions and the guarded dependency clause validate. Companion library-entry mode reruns Eva with broader globals; its report is distinct from the original complete-application Eva run.

The baseline is a **Qed-only39/147 diagnostic**, not a failed full portfolio proof. Its first caller accidentally truncated64-bit generated lengths into the32-bit field, permitting active allocation. Corrected callers retain full32-bit oversized lengths and full16-bit `smss`. The first scoped proof was250/251 before the stored-pointer requirement was made explicit.

**327,684 ASan/UBSan calls** pass: every16-bit `smss`, four oversized length patterns including `smss+1`, empty queues, readonly/partial inputs and complete object frames. The actual retransmission body is preserved; excluded callees use typed abort traps, with only `tcpReadTxBuffer` omitted from the native view. A length-equals-`smss` negative control reaches the allocator trap and aborts. Actual ancillary constants and endian helpers are linked; two earlier incomplete-link attempts are retained.

Three strict native callers, a false-postcondition control and31 policy/15 feature tests pass. [Evidence](tcp-retransmit-results.json) contains raw logs, hashes, tools, warning qualifications and annotation counts. The [candidate/replay patch](tcp-retransmit-proof.patch) is scoped and unregistered.

~~~sh
python3 proof/frama-c/codebase/verify_tcp_retransmit.py --run proof/frama-c/codebase/out-net-mac-third --scope blocked --out FRESH_PROOF
python3 proof/frama-c/codebase/verify_tcp_retransmit_native.py --run proof/frama-c/codebase/out-net-mac-third --out FRESH_NATIVE
~~~
