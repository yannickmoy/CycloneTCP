# CoAP option-parameter lookup

[Evidence](coap-option-lookup-results.json), [annotation patch](coap-option-lookup-annotations.patch), [caller replay](verify_coap_option_lookup_context.py), [dependency replay](verify_coap_option_lookup_dependencies.py), [exhaustive native comparison](verify_coap_option_lookup_native.py).

`coapGetOptionParameters` passes **25/25 independent WP goals** and is registered as proved. There are no input preconditions or callees. For every uint16 option number, it returns NULL exactly when no table entry matches; otherwise it returns the first matching entry. A non-NULL result points to readable storage with its number field initialized. It performs no memory writes.

Three loop invariants retain the index bounds, NULL candidate at each loop head, and absence of an earlier match. The loop frame contains only the two locals, and the remaining entry count is the decreasing variant. The proof uses Typed memory and `-wp-init-const` for the actual source-defined immutable table; no model patch, axiom or assumed helper fact is added. The contract is definition-side because the table and its complete bound are not declared in the public header; the old unresolved header candidate is removed.

The ordinary combined run has **19 Valid body properties** and no caller-precondition obligations. Full caller replay passes **11/11 supplemental goals and all 48 selected properties**. Its **25 controls** cover the full uint16 domain, exact first-match/absence assertions, every one of the nineteen table entries, zero and UINT16_MAX misses. Eva proves 23 controls directly and WP closes the two quantified assertions. The single From property validates. Native caller types and preprocessing equivalence pass.

Native GCC/UBSan testing exhausts **all 65,536 inputs**, obtaining **19 hits and 65,517 misses**. It compares exact returned addresses with a map built backward from the actual table, so earlier duplicate entries would take precedence. The actual function body is compiled unchanged. This corroborates the independent loop proof for the recorded table and configuration.

All accepted inputs stayed unchanged. The 29 policy tests and nine feature tests pass. No executable C or installed model changed. The result is source-bound to the recorded enabled CoAP profile and x86_64 layout; future table/configuration changes require replay. Console totals include termination/unreachable bookkeeping; the authoritative independent schedule has 25 goals.

Replay from the CycloneTCP root into fresh directories:

```sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/coap-option-lookup-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_coap_option_lookup_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_coap_option_lookup_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_coap_option_lookup_native_context.py --run FRESH --out FRESH_NATIVE_CONTEXT
python3 proof/frama-c/codebase/verify_coap_option_lookup_native.py --run FRESH --out FRESH_NATIVE
```
