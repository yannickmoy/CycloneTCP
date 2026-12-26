# Multipart buffer read/write

`netBufferRead` and `netBufferWrite` each close **60/60 independent goals**, including31 runtime checks, for requests that copy no data. They return zero, terminate and leave memory unchanged. Production sources remain unchanged; active copying is still unproved.

Zero-length requests allow any uint32 chunk count without descriptor or payload storage. Positive lengths require readable initialized descriptor lengths and every prefix sum at most the initial offset. This covers offsets at or beyond all available data, including zero chunks. Counts, offsets and lengths retain their full integer domains. Capacity, descriptor address/size fields and raw payload pointers need not be initialized or valid; no blanket separation is imposed.

The existing recursive length sum supplies the loop's progress relation. Two proved arithmetic hints expose the next prefix and its bound. Original memcpy calls and pointer arithmetic remain behind checked exclusions. Copy-cast/void-object warnings remain in those excluded paths, so this is not a byte-model certificate.

Both full caller attempts abort on Frama-C's flexible-array translation and produce no WP report. Target-only mixed replay closes20/20 but retains two Unknown caller prefix preconditions (also Unknown at the two declarations). It has nine valid assertions and two valid From clauses. The separate empty context closes16/16, with five valid assertions,20 valid caller preconditions and two valid From clauses. Neither is presented as a full caller/allocator proof.

**1,179,652 scoped native calls** pass ASan/UBSan with complete metadata frames and exact boundary offsets. Another131,072 active-copy comparisons pass as separate diagnostics. All use original functions and libc memcpy, with no omitted definitions or trapped callees. Four strict callers,two rejected false posts,actual-body/preprocessing audits,stable inputs and31policy/15feature tests pass. Initial proof, context-correlation, stale-header and parser failures are preserved. The42/72 baseline is Qed-only.

[Evidence](buffer-transfer-results.json); [candidate and replay patch](buffer-transfer-proof.patch).

Replay from `CycloneTCP` into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_buffer_transfer.py --run proof/frama-c/codebase/out-net-mac-third --scope no-copy --out FRESH_MIXED
python3 proof/frama-c/codebase/verify_buffer_transfer.py --run proof/frama-c/codebase/out-net-mac-third --scope no-copy --context empty --out FRESH_EMPTY
python3 proof/frama-c/codebase/verify_buffer_transfer_native.py --run proof/frama-c/codebase/out-net-mac-third --out FRESH_NATIVE
~~~
