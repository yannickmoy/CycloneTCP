# Multipart-buffer append

[Evidence](buffer-append-results.json), [annotation patch](buffer-append-annotations.patch), [caller replay](verify_buffer_append_context.py), [native checks](verify_buffer_append_native.py).

`netBufferAppend` passes **40/40 independent WP goals**, including 15 RTE goals, and all **six From clauses** validate. It is registered as independently proved under its contract. No helper contract, loop hint, new axiom or executable C change is involved.

The contract requires readable, initialized count/capacity fields. Only when count is below capacity must the count and selected descriptor fields be writable. It does not demand storage for every advertised slot, previous descriptor initialization, payload validity, separation or a length cap. Full, zero and inverted capacities return ERROR_FAILURE without changing memory and need no descriptor allocation. Success stores the exact opaque pointer, converts the full size_t length to uint16_t, clears size, initializes all three descriptor fields and increments the count without unsigned wrap. The source pointer may be NULL or one-past; no payload is accessed.

**A successful append of length 65536 stores zero.** This is the existing conversion behavior, confirmed by actual-body tests; the proof does not silently impose length <= 65535. This observation alone does not establish a caller or network defect.

**The full caller proof remains open.** Eva validates all 30 precondition instances, six dependency clauses and 14 of 16 assertions. Exact symbolic truncation and its later preservation remain Unknown in Eva. Combined WP aborts with `Undefined array-size` while translating flexible-array validity, also reporting incompatible allocator casts and unsupported allocation predicates. There is no completed combined proof schedule to count. The caller uses real malloc-backed storage for two descriptors, initially unwritten fields, a full size_t value, a 65536 append, NULL/one-past/self source pointers, capacity errors, and preserved earlier metadata and unwritten payload. These are bounded caller controls, not all allowed heaps.

Native ASan/UBSan checks execute **271365 actual calls**. They cover every low 16-bit value at four size_t high-bit patterns, eight descriptor slots, NULL/one-past/self/descriptor sources, boundary lengths, full/inverted/zero capacity and prefix-only objects. Each call compares the complete metadata object against the expected representation. Finite native success does not resolve Frama-C's allocator/flexible-array limitation.

The first candidate omitted capacity from write dependencies; explicit control dependencies for capacity and count close the From checks without strengthening input requirements. Field-level writable requirements replace whole-descriptor validity; the independent result remains 40/40, while the caller translation limitation persists. The contract is duplicated in the public header: six requirements, nine postconditions, six From statements and two complete/disjoint behaviors, with termination and no exit. There are no body hints. The reviewed profile has 64-bit size_t, 32-bit uint_t and 16-bit descriptor length.

Stable input hashes, native preprocessing equivalence, strict native caller type checks, 30 policy tests and ten feature tests pass. Supplemental runs match final production C/H hashes; registration changes only reviewed-target metadata. Existing callers and unrelated historical proofs are not automatically recertified.

Replay from the CycloneTCP root into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/buffer-append-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_buffer_append_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_buffer_append_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_buffer_append_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXT
python3 proof/frama-c/codebase/verify_buffer_append_native.py --run FRESH --out FRESH_NATIVE
~~~
