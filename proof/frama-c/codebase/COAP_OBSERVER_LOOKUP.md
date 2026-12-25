# CoAP observer lookup

[Evidence](coap-observer-lookup-results.json), [annotation patch](coap-observer-lookup-annotations.patch).

`coapServerFindObserver` remains **unproved at 50/80 independent goals**, including 21/39 runtime checks. Both postconditions (empty count returns NULL; a non-NULL result lies in the scanned table), six invariant/variant goals and read-only frame goals pass. The conditional memory requirements for active endpoint/token reads remain incomplete; the registry stays false. These partial results do not establish full safety or termination.

The actual-body caller and IP comparator have **13/15 supplemental goals**, 98 Valid properties, six Partially proven, two Unknown and 14 Dead. The unresolved properties are a state read and the exact matched pointer. Eva cannot sufficiently evaluate the external memcmp logic postcondition; in the UINT_MAX-count immediate-match case it retains a possible continuation beyond the allocated prefix. The downstream pointer assertion does not discharge that earlier alarm. Seven other caller assertions pass. The full caller is not accepted.

A separate **all-inactive-table specialization passes 79/79 WP goals, including all 39 runtime checks**. It needs readable initialized count, a readable initialized table pointer only when count is positive, and readable initialized UNREGISTERED state fields for the scanned slots. Other observer fields, context endpoint fields and token arguments are unused and may be unwritten/NULL. Table storage may be read-only. Count zero retains the unwritten-pointer case. The complete original function body and loop annotations are preserved; C/H specialization, normalized source paths and identical native preprocessing are checked.

The first inactive candidate passed 63/79. Its printed ordinary obligations omitted bundled requirements containing initialization predicates, including the accompanying memory/state facts. Splitting those logically equivalent requirements into separate memory, initialization and state clauses closes the WP goals. No stronger input restriction or new axiom was introduced.

The inactive caller has **60 Valid properties, 65 Dead and one Unknown**, with seven Valid assertions. Its constant-result From clause remains Unknown: the dependency analysis reports indirect control dependencies through count, table pointer and state fields even though every result is NULL under this specialization. Dead checks in the active branch are not positive evidence. The WP safety/frame/postcondition subset passes; the complete specialized contract is not accepted while dependency validation remains open.

The actual `ipCompAddr` helper independently passes **31/35 goals and all 19 runtime checks**. Its four remaining obligations concern IPv6 memcmp byte validity/initialization. Typed union warnings remain visible. The inactive specialization never calls this helper; the general active lookup still needs that closure.

ASan/UBSan pass **3,870,981 actual calls** using the actual IP comparator. A separate reverse-walk oracle covers 256 token/state seeds, five counts, 16 active-state masks, nine token lengths, unspecified/IPv4/IPv6 addresses, and seven mismatch/duplicate-match layouts. Complete context/table byte frames are checked. Minimal inactive, empty and interface-mismatch paths leave unused fields unwritten; read-only inactive tables, UINT_MAX immediate matching and 256 self-token aliases are included. No library implementation proof is claimed.

A negative Eva control proves the real NULL result and two preservation assertions for an inactive table, while rejecting a false non-NULL result. Executable-token/preprocessing checks, frozen-input checks, strict native caller typing, 31 policy tests and 15 feature tests pass. No executable source or library model changed.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/coap-observer-lookup-selection.json --out FRESH --jobs 2 --prover-jobs 2 --timeout 1 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_coap_observer_lookup_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_coap_observer_lookup_inactive.py --run FRESH --out FRESH_INACTIVE
python3 proof/frama-c/codebase/verify_coap_observer_lookup_inactive_context.py --run FRESH_INACTIVE --out FRESH_INACTIVE_CONTEXT
python3 proof/frama-c/codebase/verify_coap_observer_lookup_native_contexts.py --run FRESH --out FRESH_TYPES
python3 proof/frama-c/codebase/verify_coap_observer_lookup_native.py --run FRESH --out FRESH_NATIVE
~~~

The main, general-context and inactive-dependency checks are expected to report unresolved properties. The saved helper diagnostic command is under out-coap-observer-lookup-next/ip-helper.
