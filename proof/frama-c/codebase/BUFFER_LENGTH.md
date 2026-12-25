# Exact multipart-buffer length

[Evidence](buffer-length-results.json), [annotation patch](buffer-length-annotations.patch), [caller replay](verify_buffer_length_context.py), [native comparison](verify_buffer_length_native.py).

`netBufferGetLength` passes **24/24 independent WP goals** and is registered as proved under its contract. It returns the exact mathematical sum of the active 16-bit chunk lengths, terminates, and writes no memory. The recorded profile has **64-bit `size_t` and 32-bit unsigned `uint_t`**: even UINT32_MAX chunks of length UINT16_MAX sum to less than 2^48. Other integer-width profiles are not certified by this exact-sum proof.

The contract requires only a readable initialized chunk count, readable active descriptor storage and initialized active length fields. Payload addresses, descriptor sizes, the capacity field and payload data need not be initialized. A zero-count buffer requires no initialized descriptors and returns zero. There is no artificial chunk-count cap, separation requirement or callee dependency.

A recursively defined mathematical sum and two added loop invariants retain the exact partial sum and its upper bound. Existing index/initialization invariants, the local frame and decreasing remaining-count variant remain. No assumed lemma or new body assertion is added. Declaration and definition contracts match; a previously unannotated declaration now carries the same contract.

**The full caller replay is not accepted.** Although it reports 13/13 supplemental goals and all 76 selected properties Valid, its malloc/free calls produce incompatible allocator-pointer casts, unsupported allocation predicates and an implicit malloc/result-versus-errno separation hypothesis. Those green statuses do not discharge the model warnings. A static flexible-array alternative was rejected because Frama-C does not support that GNU initializer extension. Both diagnostics are retained. The independent target proof has none of these warnings and does not rely on the caller's allocator model.

The ordinary combined replay separately reports 19 Valid target properties and 24 Valid caller-precondition instances, under its generated allocator-based entry context. The From clause validates in Eva. Of the 21 caller assertions, Eva proves 16 directly and leaves five Unknown; the full replay's apparent closure of those five remains subject to the allocator-model limitation above. Assertions cover counts zero through four, arbitrary full uint16 length values, exact sums, repeated maximum lengths, unchanged metadata and unwritten addresses/sizes/capacity. No Dead property is counted as positive evidence. This is an accepted independent function proof, not a fully certified caller/allocator workflow.

Native GCC/UBSan tests execute **124,585 actual calls** using genuine flexible-array allocations. They exercise all 6,561 eight-descriptor layouts over lengths 0, 1 and 65535 at nine prefix counts, then every single-chunk length from 0 through 65535. Complete metadata object representations remain unchanged. No payload address is dereferenced. These finite controls supplement the independent theorem and do not resolve the formal caller-model limitation.

Native preprocessing equivalence, unchanged-input checks, independent goal-integrity checks, 29 policy tests and nine feature tests pass. Supplemental runs retain the same final production C/H hashes; subsequent registration changes only reviewed-target metadata. No executable C or installed model changed. Existing proofs of callers remain source-bound historical records, not automatically renewed certificates.

Replay from the CycloneTCP root into fresh directories:

```sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/buffer-length-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_buffer_length_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_buffer_length_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_buffer_length_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXT
python3 proof/frama-c/codebase/verify_buffer_length_native.py --run FRESH --out FRESH_NATIVE
```
