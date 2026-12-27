# IPv4 Router Alert insertion

`ipv4AddRouterAlertOption` remains open: **73/81 independent goals**, including 39/44 runtime checks, under a first-chunk contiguous-headroom contract. The exact-value candidate passes 73/84. Production C and headers are unchanged.

The contract permits uninitialized output bytes and unused metadata. It requires a readable initialized offset, writable offset when inserting, a positive initialized chunk count, initialized first address/length, offset between 4 and the first chunk length, and four writable output bytes. The offset is separate from the metadata read and bytes written. The output itself may overlap descriptor metadata. Only the first chunk is selected in this scope.

The actual `netBufferAt` body is inlined without its function contract; call-specific loop invariants are checked. Three packed-field writes, two pointer checks and three frame checks remain open. The stronger candidate adds three unresolved exact field postconditions. Four dependency clauses and 105 caller preconditions validate; all nine concrete caller assertions validate. Target-only combined checking passes 6/7. A separate full caller attempt aborts on the flexible-array size and is not counted as a proof.

For **offsets below 4**, the independent proof passes **68/68**, including all 44 runtime checks. This scope permits a read-only offset and NULL or unused buffer. Its full caller passes 4/4, with 15 caller preconditions, five assertions and one dependency clause validated.

**852,019 actual calls pass ASan/UBSan**, including first/later chunks, read-only offsets, uninitialized payload fixtures, large chunk boundaries and metadata aliases. The byte oracle expects 148, 4, 0, 0. Native alias tests use the documented GCC layout and do not establish portable aliasing semantics. Multipart tests are outside the first-chunk formal scope.

Two intentionally invalid probes demonstrate why contiguous writable headroom is required: zero chunks produce a NULL destination, and a one-byte chunk cannot hold the four-byte option. Sanitizers reject both; no executable fix or caller-reachability claim is made.

Four strict callers, four false postconditions, a removed-scope control, a false-invariant control, source/body audits, 31 policy tests and 15 feature tests complete the recorded checks. All frozen input hashes are unchanged.

[Evidence](ipv4-router-alert-results.json). Candidate patches describe isolated proof views and were not applied to production.

~~~sh
python3 proof/frama-c/codebase/verify_ipv4_router_alert.py --run proof/frama-c/codebase/out-ipv4-router-alert-baseline --mode first-chunk --out FRESH_FIRST
python3 proof/frama-c/codebase/verify_ipv4_router_alert.py --run proof/frama-c/codebase/out-ipv4-router-alert-baseline --mode first-chunk-values --out FRESH_VALUES
python3 proof/frama-c/codebase/verify_ipv4_router_alert.py --run proof/frama-c/codebase/out-ipv4-router-alert-baseline --mode short --context full --out FRESH_SHORT
python3 proof/frama-c/codebase/verify_ipv4_router_alert_native.py --run proof/frama-c/codebase/out-ipv4-router-alert-baseline --out FRESH_NATIVE
~~~
