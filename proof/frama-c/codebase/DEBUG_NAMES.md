# LLDP and NTP parameter-name lookups

[Evidence](debug-names-results.json), [annotation patch](debug-names-annotations.patch).

lldpGetParamName and ntpGetParamName each pass **26/26 independent WP goals**, 52 total, and are registered under their explicit conditional termination contracts. Each caller replay closes 14 supplemental goals and all 82 selected properties, with no Dead properties. Both From clauses validate. Of 30 caller assertions, Eva proves 26 directly and WP closes the remaining four.

For returning calls the contracts specify the earliest matching pointer or the readable initialized text "Unknown". Only the earliest matching entry needs an initialized name pointer with NULL or live-object/one-past provenance. Matched payloads need not be readable strings or initialized; later duplicate names may be unwritten. Empty NULL, one-past and unwritten tables are permitted. No memory is written and no helper is called.

The recorded x86_64 profile has a 32-bit unsigned index and a 64-bit count. Termination is guaranteed when paramListLen <= UINT_MAX, using the reviewed per-target -wp-variant-with-terminates option. Larger counts remain allowed without a termination guarantee. A nonmatching table of UINT_MAX+1 entries permits index wrap and repeated scanning. Twelve source-linked scalar WP goals and native scalar checks validate the guard, mismatch and wrap argument; these are neither whole-function nontermination certificates nor additional production function proofs. No enormous table call was executed.

Native ASan/UBSan controls execute **3,096 actual bounded calls**: 1,691 LLDP and 1,405 NTP. They cover all 11 production tables (77 entries), keys 0 through 257 and UINT32_MAX per table, each real key and its two unsigned neighbors, and eight synthetic duplicate/NULL/one-past/empty/full-width cases per function. Native checks validate selection and fallback; they do not compare whole-table frames. The formal frames establish no writes.

LLDP support and LLDP/NTP debug tracing are enabled. NTP's lower-trace excluded body is not counted. Unrelated debug-format diagnostics are retained; surrounding printers are not certified. The selected independent proofs have no implicit separation, union, incompatible-cast or flexible-array warning. Typed memory, installed models and tool hashes are recorded; no installed model or executable C changed. Native preprocessing equivalence, two strict caller type checks, stable inputs, 30 policy tests and 11 feature tests pass.

Replay from the CycloneTCP root into fresh directories (complete the first command before the others):

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/debug-names-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_debug_names_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_debug_names_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_debug_names_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXT
python3 proof/frama-c/codebase/verify_debug_names_boundary.py --run FRESH --out FRESH_BOUNDARY
~~~
