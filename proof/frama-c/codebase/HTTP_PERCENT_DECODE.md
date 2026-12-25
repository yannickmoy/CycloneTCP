# HTTP percent-decoder investigation

[Evidence](http-percent-decode-results.json), [annotation patch](http-percent-decode-annotations.patch).

**httpDecodePercentEncodedString remains unproved: 122/126 independent WP goals pass.** The four remaining obligations are preservation of initialized current input, initialized unread suffix, unread suffix values, and the loop frame covering strtoul's errno effect. All generated runtime checks and three checked body assertions pass, but depend on the unresolved invariants; this is not a complete safety proof. The same four goals remain in an independent strategy-free SMT replay. The target stays unreviewed.

The contract retains NULL arguments (including unused one-past/unwritten arguments and SIZE_MAX capacity), full size_t capacities, in-place decoding and backward overlap. Positive capacity requires a readable initialized terminated input, writable output capacity, and either disjoint spans or a same-allocation output at or before input. The original loop reads the first input byte even at zero capacity: this branch requires only that one readable initialized byte, permits nonterminated input and one-past output, and returns ERROR_FAILURE even for empty input. NULL guards return ERROR_INVALID_PARAMETER without touching either buffer.

The existing strtoul specification may modify errno; the positive-capacity input span must be separated from errno to preserve unread input. Output/errno aliasing is not silently excluded. Explicit alias_vars for __fc_errno removes the implicit memory-model separation seen in earlier diagnostics. Existing strlen/strtoul models, including generated default strtoul termination/no-exit clauses, remain external assumptions. The installed stdlib.h, errno.h and __fc_strto_axiomatic.h are explicitly pinned in native/diagnostic manifests. No library axiom or helper contract was added.

Failure after filling output promises initialized capacity; success promises an initialized NUL-terminated prefix inside capacity. Empty input with positive capacity yields an empty output. Malformed percent pairs retain the actual strtoul partial-conversion, whitespace and sign behavior; no strict hexadecimal-validation or complete numeric-conversion theorem is claimed.

The retained combined caller run passes **20/23 supplemental goals**, with 164 Valid, six Unknown and five Partially proven selected properties. All seventeen caller assertions pass in Eva. Of five From locations, two pass and three remain Unknown. These records remain separate from independent WP. Earlier context/dependency attempts failed to parse an array used without explicit decay in an initialization assertion; that harness issue was corrected without executable changes. Earlier main attempts reached their wall limit; the current prover-only strategy completes under the same resource limits.

The conditional errno loop range closes the zero-capacity frame but leaves the callee effect obligation reducing to inclusion of errno in the output region. Behavior-specific loop frames were tested in a separate token-identical source view: 128/132 goals pass, but four remain, including zero-capacity/decode frames; the change was not adopted. Six branch-specific suffix assertions also pass in a separate 128/132 replay without closing the original four obligations; those extra hints were not adopted. These are retained diagnostics, not repairs of the installed memory model.

Native ASan/UBSan checks execute **2097159 valid calls** in the C locale: all65536 possible two-octet percent suffixes, eight capacities and four layouts (disjoint, self, backward by one, backward by four), plus seven NULL/zero/read-only controls. A separate ASCII conversion oracle and complete input/output frames are checked. Finite tests do not establish arbitrary-length or other-locale behavior.

A separate **outside-precondition forward-overlap** diagnostic uses `char bad[5]={'%','2','5',0,'A'}` and `(bad,bad+3,2)`. The first decoded percent sign overwrites the original terminator; the next iteration reads beyond the allocation, confirmed by ASan. This explains the retained overlap restriction and is excluded from valid-call counts. No executable fix was made. Existing request-line callers use requestLine and connection->request.uri; the enclosing request-reader passes connection->buffer, a distinct field. The direct-helper diagnostic does not establish network reachability.

One strict native caller check, token/preprocessing equality, frozen input checks, 31 policy tests and twelve feature tests pass. Production executable C and installed models remain unchanged. An unrelated variadic-format warning in httpSendErrorResponse is outside this call chain.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/http-percent-decode-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_http_percent_decode_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_http_percent_decode_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_http_percent_decode_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_http_percent_decode_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
~~~
