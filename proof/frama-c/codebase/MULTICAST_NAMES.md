> Superseding configuration review: [conditional termination now proved](NAME_TERMINATION.md). The large-count defect and historical unconditional-variant failures below remain valid; no production code changed.

# IGMP and MLD name lookup: index-width termination defect

[Evidence](multicast-names-results.json), [candidate annotation patch](multicast-names-annotations.patch), [caller replay](verify_multicast_names_context.py), [native and scalar boundary checks](verify_multicast_names_boundary.py).

Both igmpGetParamName and mldGetParamName remain **unproved and unregistered**. Each closes **25/26 independent WP goals**, leaving typed_FUNCTION_loop_variant_decrease open. Each full caller replay closes **13/14 supplemental goals**, with 81 Valid selected properties and one Partially proven termination property. No incomplete termination result is counted as a complete function proof.

On the recorded x86_64 profile the index is a 32-bit unsigned uint_t but the count is a 64-bit size_t. Consider a valid initialized table with UINT_MAX+1 entries, all values zero, searched for one. No entry matches; every representable index passes the loop test, and incrementing UINT_MAX wraps to zero. The scan repeats. This is a source-level defect argument supported by scalar proofs, not a whole-function formal nontermination certificate. **No huge-table call was executed.**

Unlike the previously investigated CoAP lookup, these table keys are themselves full-width uint_t values, so the byte-domain mismatch argument is inapplicable. The controls retain the entire input value domain and include a UINT32_MAX key match. No input-count cap is introduced to hide the wrap. The contract states termination conditionally when the count fits the index; the retained loop variant still has an unconditional decrease obligation. Changing the index to size_t is a possible implementation correction, but has not been applied or certified.

For returning calls the candidate contracts specify the first matching pointer or the readable initialized text Unknown. They require readable table storage and initialized values. Only the first matching entry needs an initialized name pointer with NULL or live-object/one-past provenance. Pointee readability and initialization are not required for matched names, and later duplicate names may be unwritten. The function writes no memory. No callees, assumed lemmas or installed-model changes are involved.

Both From clauses validate. Eva proves 26 of the 30 caller assertions directly and WP closes the remaining four; the caller checks do not repair the universal variant. Controls include duplicate precedence, NULL and one-past names, unwritten pointees, zero-length NULL/one-past/unwritten tables and a full-width key. No selected Dead property is counted as proof.

Native GCC/UBSan controls execute **1,052 actual bounded calls**, 526 per function. They check all four production tables (IGMP lengths 5 and 6; MLD lengths 4 and 6) against 259 input values each, plus duplicate, NULL, one-past, empty and full-width-key cases. All pass. The in-repository table callers use these small fixed counts; this investigation does not establish a network exploit or certify the surrounding debug output functions.

Three source-linked scalar projections per function close **12/12 WP goals** in total. They check the long-count guard, the chosen zero-versus-one mismatch and unsigned increment wrap, with separate native boundary controls including the stopping boundary at exactly UINT_MAX. The scalar functions contain only comparisons and unsigned arithmetic, so their lack of direct RTE goals is an explicitly reviewed exception. They are neither additional production successes nor assumptions imported into the production proof.

Native preprocessing and caller types, unchanged-input checks, 29 policy tests and nine feature tests pass. Debug tracing is enabled so the real lookup bodies are included. Unrelated variadic-format warnings in debug printers and generic unsupported WP alignment/call guards are retained. The selected independent functions have no incompatible-cast, union, flexible-array or implicit memory-hypothesis warning. No executable C changed.

Replay from the CycloneTCP root into fresh directories, waiting for the first command before the others:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/multicast-names-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_multicast_names_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_multicast_names_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_multicast_names_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXT
python3 proof/frama-c/codebase/verify_multicast_names_boundary.py --run FRESH --out FRESH_BOUNDARY
~~~

The first two commands intentionally retain unresolved termination obligations.
