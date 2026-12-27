# Heap-backed network allocation

All four functions remain open. Production source, headers and installed models are unchanged. The new proofs use **Typed**; the older Bytes result for `memPoolAlloc` is untrusted.

| Scope | Independent goals | Full caller goals |
| --- | --- | --- |
| Pool allocation, general | 9/13 | 4/5 |
| Buffer allocation, general | 328/399 | incomplete |
| Buffer allocation, one block | 400/426 | 139/155 |
| Ethernet allocation, one block | 422/448 | 151/167 |
| IP allocation, one block | 435/461 | 155/171 |

The actual allocation, resize, free and OS helper bodies are retained and inlined. The installed malloc/free contracts remain dependencies. Typed also generates separation hypotheses involving `offset`, the result and `__fc_errno`. Typed reports unsupported allocation/freshness/freeability, initialization, danglingness and alignment predicates; allocated-memory validity, pointer conversions and frame obligations remain unresolved. No allocator assumptions or replacement production helpers were introduced. The contracts have no precise target `from` clauses.

The profile uses no RTOS, heap allocation, tracing disabled, 1536-byte blocks and nine descriptors. The initial payload holds 1,384 bytes and total capacity is 13,672 bytes. Ethernet adds 26 bytes; IP adds 74 bytes with IPv6, Ethernet, VLAN, VMAN and port tagging enabled. IPv4 IPsec is disabled.

The one-block scopes restrict requested lengths to 1,384, 1,358 and 1,310 respectively. Wrapper offsets must be writable and additions non-wrapping. Call-specific loop invariants and checked assertions exclude growth within this scope; these checks pass. These are not general resize proofs. The earlier 120-second general buffer/Ethernet attempts timed out and remain preserved separately. The longer general buffer run completes 328/399 independent goals, including 201/235 runtime checks; its full combined caller times out at 600 seconds without a complete report.

**196,869 actual buffer/wrapper calls and 16 pool calls pass ASan/UBSan.** Tests cover exact descriptors and total length, boundary payload writes, guarded offset frames, capacity cleanup, all lengths 0..65535 and large size_t endpoints. There are 100 wrapped successes near SIZE_MAX: the returned buffer is shorter than its reported payload offset. Those cases are outside a non-wrapping payload contract; no out-of-range payload access or executable fix was made.

**3,390 additional failure-injection cases pass**, including 1,700 injected malloc failures. Original production bodies run with explicitly instrumented libc allocation/free calls. All 10,614 tracked allocations that succeeded were freed; no tracked allocation remained after any case.

Five strict callers, five rejected false postconditions, a rejected false loop invariant, actual-body audits, unchanged preprocessing/tokens and input hashes, 31 policy tests and 15 feature tests complete the recorded checks. Context-only Valid or Dead properties do not close independent obligations.

[Evidence](network-allocation-results.json). The linked candidate patches describe isolated proof views; none was applied to production.

~~~sh
python3 proof/frama-c/codebase/verify_network_allocation.py --run proof/frama-c/codebase/out-network-allocation-baseline --function netBufferAlloc --mode small --out FRESH_BUFFER
python3 proof/frama-c/codebase/verify_network_allocation.py --run proof/frama-c/codebase/out-network-allocation-baseline --function ethAllocBuffer --mode small --out FRESH_ETH
python3 proof/frama-c/codebase/verify_network_allocation.py --run proof/frama-c/codebase/out-network-allocation-baseline --function ipAllocBuffer --mode small --out FRESH_IP
python3 proof/frama-c/codebase/verify_network_allocation_pool.py --run proof/frama-c/codebase/out-network-allocation-baseline --out FRESH_POOL
python3 proof/frama-c/codebase/verify_network_allocation_native.py --run proof/frama-c/codebase/out-network-allocation-baseline --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_network_allocation_failure.py --run proof/frama-c/codebase/out-network-allocation-baseline --out FRESH_FAILURES
~~~
