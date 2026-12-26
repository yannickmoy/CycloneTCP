# SYN queue release

The empty-queue scope closes **27/27 independent goals**, including11 runtime checks, and8/8 full caller goals. Single-node release remains **24/25 modular** and **27/28 with actual freeing bodies** because WP cannot establish the allocator ownership check. Production sources remain unchanged.

The single-node candidate requires a writable initialized queue field, a NULL or one-item chain, readable initialized next pointer, and a freeable node separated from the Socket queue field that is written afterward. Unused fields may be unwritten. It checks termination, clearing/initializing the head and the bounded heap-status effect; no general allocation/free-frame guarantee is added.

Actual `memPoolFree` and no-RTOS `osFreeMem` are inlined from source. Their caller closes all14 runtime checks, but libc `free` ownership remains unresolved. The helper itself reaches6/7. This is the [known freeable model limitation](MEM_POOL_FREE.md), freshly checked under Typed; the untrusted Bytes model is not adopted. The empty path performs no deallocation, though its retained unreachable body still emits allocator/cast warnings.

The modular single caller reports11/11 but retains an Unknown helper frame. With actual bodies inlined, the full caller closes11/11 and reports57Valid4Dead1deliberateFalse. It validates16 target preconditions,five genuine assertions including released-storage state,two dependency clauses and the reached libcfree precondition. Allocation failure remains possible. This is a bounded allocated-node context, not a universal ownership certificate.

Stack and interior-pointer controls are rejected at the flush ownership precondition; downstream Dead properties are not counted. Two false normal posts are also rejected.

**131,074 scoped native calls** and196,608 multi-node diagnostics pass under ASan/UBSan. Instrumentation observes655,361 frees in the expected order, then delegates each to real libcfree. The original flush and both backend functions remain present. Partial inputs and completeSocket frames pass; multi-node tests do not extend the proof scope.

Five strict callers, parsed-body/source audits, stable hashes and31policy/15feature tests pass. The5/14 baseline is Qed-only; unsupported alignment/function-pointer checks remain documented. The candidate is unregistered. [Evidence](tcp-flush-syn-results.json); [candidate/replay patch](tcp-flush-syn-proof.patch).

Replay from `CycloneTCP`, using fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_tcp_flush_syn.py --run proof/frama-c/codebase/out-net-mac-third --scope single --out FRESH_SINGLE
python3 proof/frama-c/codebase/verify_tcp_flush_syn.py --run proof/frama-c/codebase/out-net-mac-third --scope empty --out FRESH_EMPTY
python3 proof/frama-c/codebase/verify_tcp_flush_syn_body.py --proof-run FRESH_SINGLE --out FRESH_ACTUAL
python3 proof/frama-c/codebase/verify_tcp_flush_syn_native.py --run proof/frama-c/codebase/out-net-mac-third --out FRESH_NATIVE
~~~
