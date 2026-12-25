# TCP option lookup

[Evidence](tcp-get-option-results.json), [annotation patch](tcp-get-option-annotations.patch).

**tcpGetOption remains unresolved: 71/76 independent goals.** A separate SMT-only replay without the Memory tactics leaves the identical five goals open:

- `typed_tcpGetOption_assert_rte_initialization`
- `typed_tcpGetOption_assert_rte_mem_access`
- `typed_tcpGetOption_loop_invariant_size_established`
- `typed_tcpGetOption_assert_option_pointer`
- `typed_tcpGetOption_parse_ensures`

Typed ignores whole flexible-array header validity, hides the header-to-byte and byte-to-option casts, and marks the returned flexible-array typed-validity obligation Degenerated. The generated bound obligation has an unsigned-byte dataOffset without the physical four-bit bound needed for the 40-byte maximum. These are retained model limitations, not a proof of a larger input domain. Region aborts in existing signed-byte string logic. The registry remains unreviewed.

The caller passes all ten supplemental goals and 211 selected properties. Both From locations and all fifteen caller assertions validate directly in Eva. Packed/flexible-array and alignment diagnostics still qualify the combined result. Three checked address assertions isolate the option mapping; the first pointer identity remains open, so dependent independent goals do not complete the function proof.

The existing readable and fully initialized 20-byte fixed-header domain is retained. Explicit byte-range readability was added alongside typed-header readability to express the intended fixed extent; full fixed-header initialization remains sufficient rather than minimal because only the data-offset byte is examined. When the four-bit dataOffset is 0..5, no option bytes are accessed and NULL is returned. Otherwise all indicated option bytes must be readable and initialized. The physical nibble bounds the option area to forty bytes, with no arbitrary caller size limit added. NULL or underallocated headers remain outside this contract.

The parser stops at END, skips NOP, rejects ordinary option lengths below two or beyond the remaining extent, and returns a complete matching ordinary option. Requested END/NOP kinds are never returned. Posts retain the old typed-result readability and add explicit readable/initialized two-byte headers, complete matching bounds, immediate-first-match exactness and malformed-first rejection. They do not assert universal earliest match for every later option; the native oracle checks that property on its finite campaign. Six loop invariants and a decreasing variant specify progress. The previous unscoped split hint was removed; three address assertions are checked goals, not new assumptions or axioms.

ASan/UBSan tests pass **7340035 actual calls**: every option-code/requested-kind pair over all sixteen data-offset values and four first-length patterns (4194304), every length-octet pair over all sixteen data offsets and three selector/alignment choices (3145728), plus three actual read-only controls. A subtraction-bounded byte-parser oracle checks the first returned match, and patterned cases compare all eighty input bytes. Every test retains the full fixed-header initialization requirement. Finite tests do not discharge the model gaps.

One strict native caller check, executable-token/preprocessing equality, stable input hashes, 31 policy tests and twelve feature tests pass. TCP is active, with a 20-byte fixed header, two-byte option header, 60-byte maximum TCP header and 64-bit size_t. Unselected neighboring contract-merge warnings remain visible. Production executable C and installed models are unchanged; no callee contract or new proof axiom was introduced.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/tcp-get-option-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_tcp_get_option_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_tcp_get_option_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_tcp_get_option_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_tcp_get_option_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
~~~
