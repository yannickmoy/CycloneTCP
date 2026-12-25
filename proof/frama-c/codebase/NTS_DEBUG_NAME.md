# NTS parameter-name lookup

[Evidence](nts-debug-name-results.json), [annotation patch](nts-debug-name-annotations.patch).

ntsGetParamName passes **26/26 independent WP goals** and is registered under its explicit conditional termination contract. Caller replays close **14/14 supplemental goals and all 82 selected properties**, with no Dead properties. The From clause validates. Eva proves thirteen of fifteen caller assertions directly and WP closes two more.

For returning calls, the contract specifies the first matching pointer or the readable initialized text "Unknown". Only the earliest matching entry needs an initialized name pointer with NULL or live-object/one-past provenance. Matched payloads need not be readable strings or initialized, and later duplicate names may remain unwritten. Empty NULL, one-past and unwritten tables are permitted. No memory is written and no helper is called.

The reviewed profile uses a 32-bit uint_t index and a 64-bit size_t count. Termination is guaranteed when paramListLen <= UINT_MAX, with the per-target -wp-variant-with-terminates option. Larger counts remain allowed without a termination guarantee. A nonmatching table of UINT_MAX+1 entries permits index wrap and repeated scanning. Six source-linked scalar WP goals and native scalar checks validate the guard, mismatch and wrap argument. They are not whole-function nontermination certificates or additional production function proofs. No enormous table call was executed.

Native ASan/UBSan checks execute **1083 actual bounded calls** across all four production tables (thirteen entries), keys 0 through 257 and UINT32_MAX, each real key and its two unsigned neighbors, and eight synthetic duplicate/NULL/one-past/empty/full-width controls. Native checks validate selection and fallback; they do not compare whole-table frames. The formal frame establishes no writes.

NTS debug tracing is enabled. Excluded lower-trace bodies and surrounding printers are not certified. No selected implicit separation, union, incompatible-cast or flexible-array warning appears. Native preprocessing and executable-token equivalence, one strict caller type check, stable inputs, 31 policy tests and twelve feature tests pass. No installed model or executable C changed. The new header contract was inserted without changing the preceding unrelated declaration; an incomplete preparer attempt produced no proof result.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/nts-debug-name-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_nts_debug_name_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_nts_debug_name_dependencies.py --run FRESH --out FRESH_FROM
python3 proof/frama-c/codebase/verify_nts_debug_name_native_contexts.py --run FRESH --out FRESH_TYPES
python3 proof/frama-c/codebase/verify_nts_debug_name_boundary.py --run FRESH --out FRESH_BOUNDARY
~~~
