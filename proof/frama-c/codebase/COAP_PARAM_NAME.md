> Superseding configuration review: [conditional termination now proved](NAME_TERMINATION.md). The large-count defect and historical unconditional-variant failures below remain valid; no production code changed.

# CoAP parameter-name lookup: termination defect

[Evidence](coap-param-name-results.json), [annotation patch](coap-param-name-annotations.patch), [boundary replay](verify_coap_param_name_boundary.py), [caller replay](verify_coap_param_name_context.py).

`coapGetParamName` remains **unproved and unregistered**. Independent WP passes **25/26 goals**; `typed_coapGetParamName_loop_variant_decrease` remains open. On the recorded x86_64 profile its loop index is a 32-bit `uint_t`, while its length is a 64-bit `size_t`. With length greater than `UINT_MAX` and input value greater than `UINT8_MAX`, every representable index passes the loop test, no byte-sized table value matches, and the index wraps to zero. A valid initialized table therefore permits a nonterminating scan. This is a source-level defect argument supported by scalar proofs, not a whole-function formal nontermination certificate. No huge-table call was executed.

The contract does not impose an upper bound on the input count. It states termination conditionally for `paramListLen <= UINT_MAX`; the retained loop variant produces an unconditional decrease obligation, whose printed hypotheses do not contain that termination condition. The full-domain variant cannot be established. A possible implementation correction is to make the index `size_t`, matching the count; it has **not** been applied or certified.

For a returning call, the candidate contract specifies the first matching entry or the readable, initialized string `Unknown` when absent, and no memory writes. It requires readable table storage, initialized values, and an initialized name pointer with NULL or live-object/one-past provenance only at the first matching entry. Name pointees need not be readable or initialized. The first attempt lacked pointer provenance and passed 24/26; adding the explicit requirement closes that pointer-value obligation while preserving NULL, unwritten-pointee, and one-past controls. It does not repair the termination defect.

The bounded caller replay passes **13/14 supplemental goals**, with **76 Valid selected properties and one Partially proven termination property**. All fourteen controls and caller requirements validate; this is not a complete combined certificate. The single From property validates. Eva proves twelve controls directly and WP closes the remaining two. Controls cover the full uint32 value domain, first duplicate precedence with the later duplicate name unwritten, NULL/live/one-past returned names, and zero-length NULL/one-past/unwritten tables. Partitioning values around table keys avoids an initial merged-state false alarm about the unused duplicate. Initial 19/22 replay diagnostics are retained.

Native GCC/UBSan checks execute **1,043 actual bounded calls**: all four production tables (lengths 4, 38, 2 and 6) against 259 values each, plus duplicate/NULL/one-past/empty controls. All pass. Separate native checks establish the unsigned wrap, byte-value mismatch and the stopping boundary at exactly UINT_MAX. Three source-linked scalar projection functions pass **6/6 WP goals**, covering the long-count guard, impossible byte match, and increment wrap. These scalar functions are not additional production successes or assumptions of the production proof; their lack of direct RTE operations is a reviewed exception for comparisons and unsigned arithmetic. The first scalar replay failed parsing because a prerequisite header was absent; the repaired replay includes the actual dependency header and preserves that diagnostic.

The four in-repository table callers use small constant lengths and do not reach the large-count defect. This does not establish a network exploit or certify the surrounding debug output functions. Existing variadic-format warnings in those unrelated functions are retained. The final caller alignment properties are Valid despite generic unsupported WP alignment warnings. No Dead or unreachable property is counted as positive evidence. Typed memory and source constant initialization are used; no installed model changed.

Native preprocessing equivalence, unchanged-input checks, 29 policy tests and nine feature tests pass. No executable C changed. The evidence is historical and bound to the recorded sources and configuration.

Replay from the CycloneTCP root into fresh directories (the first two commands intentionally report unresolved proof obligations):

```sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/coap-param-name-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_coap_param_name_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_coap_param_name_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_coap_param_name_native_context.py --run FRESH --out FRESH_NATIVE_CONTEXT
python3 proof/frama-c/codebase/verify_coap_param_name_boundary.py --run FRESH --out FRESH_BOUNDARY
```
