# NDP option validator

[Evidence](ndp-check-options-results.json), [annotation patch](ndp-check-options-annotations.patch).

**ndpCheckOptions remains unresolved: 41/42 independent Typed goals and 18/19 supplemental caller goals.** The same byte-to-structure address assertion is open in both runs: `&option->length == options+i+1`. Typed reports the uint8-pointer-to-NdpOption cast as incompatible. Other proved goals may use that assertion; their individual success does not close the function. Region aborts in an existing signed-byte string-logic term without a region. The previous Bytes results in [packet follow-up](PACKET_FOLLOWUP.md) remain historical, conditional model results, with the later [Bytes model review](BYTES_CODEC_REVIEW.md) retained. The target registry now records this fresh Typed attempt as unreviewed.

Both From clauses validate in the recorded caller. All twelve caller assertions are Valid directly in Eva. The final caller report has 70 Valid, six Partially proven and one Unknown selected properties; it is not an accepted full caller proof. The function has no callees. No axioms or library models were added or changed.

The contract retains the existing conservative `length <= SIZE_MAX-2048` bound, so it is not a theorem over every size_t length. At length zero or one the function makes no access and returns NO_ERROR; NULL and one-past input pointers are allowed. Longer input requires the declared readable extent, but only bytes at offsets 8*k+1 must be initialized. Type and payload bytes may remain unwritten because the body reads only the length octets at successive eight-byte-aligned offsets. The loop retains an explicit decreasing variant, bounds, alignment and first-step facts. An old hint requiring initialization of the unread type byte was removed; the actual length-byte and address checks remain.

The added posts state the status domain, immediate rejection when the first length octet is zero, and acceptance when a nonzero first length skips past the last complete header. This matches the actual implementation: it accepts a two-byte buffer whose option length says 255 eight-byte units, and it ignores a trailing single byte. This function therefore does not establish that all option extents fit the supplied buffer. Native controls compare the current behavior, without converting that behavior into a stronger protocol-validity claim. Executable C is unchanged.

Native ASan/UBSan tests execute **1572872 calls** against an independent byte parser with uint64 offsets. Every pair of length octets is exercised across eight declared-length patterns and three input offsets; complete guarded input storage is compared afterward. Additional cases cover NULL/one-past lengths zero and one, actual read-only input, and three-option arrays with only length bytes initialized. Truncated nonzero options and zero-length rejection are both retained. These finite native checks do not replace the open representation proof or establish behavior outside the length bound.

The first caller failed parsing because two ACSL initialization predicates passed a bare C array. Those expressions were corrected to explicit first-element addresses and the complete formal/caller/dependency checks repeated. Production contracts and C tokens did not change during that correction. The failed dependency runner exited before writing after-hashes; they were collected while all project inputs remained frozen and match. The replay driver now writes hashes/status in a finally block on failures. One strict native caller check, token/preprocessing equality, stable hashes, 31 policy and twelve feature tests pass.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/ndp-check-options-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_ndp_check_options_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_ndp_check_options_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_ndp_check_options_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_ndp_check_options_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
~~~
