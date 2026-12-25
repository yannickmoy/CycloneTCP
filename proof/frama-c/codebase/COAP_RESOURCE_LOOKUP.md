# CoAP observable-resource lookup

[Evidence](coap-resource-lookup-results.json), [annotation patch](coap-resource-lookup-annotations.patch).

**coapServerFindResource passes all 49 independent goals, including 23 runtime/initialization checks.** Its reviewed flag remains false: the target From clause and two exact-pointer caller assertions remain open. The proof uses the existing strcmp library specification, not a verified concrete libc implementation.

The result is NULL exactly when no active URI matches; otherwise it points to the first matching active resource. Empty URI entries are skipped. The function changes no context/table/query storage and terminates for the full uint32 count domain. At zero count, the resources pointer need not be initialized. With only inactive entries, only their first URI bytes need initialization and the query is never read, so NULL and one-past queries remain allowed. Active entries and a used query require initialized valid strings. No query/table separation is imposed.

The substantive CoAP server and observe features are enabled. Matching C/header contracts, three loop invariants, a loop frame and a count-minus-index variant were added. The first attempt failed parsing because ACSL needs explicit addresses for array fields passed to string logic; it produced no proofs. The corrected second attempt is the independent result above. No executable statements changed.

The caller covers zero count with an unwritten pointer, five inactive entries with unwritten suffixes and NULL query, arbitrary one-byte keys/counts 0 through 5, and a query alias into the table. Supplemental WP passes 13/15 goals. The complete selected report contains 90 Valid, three Unknown and three Partially proven properties. The open goals are exact_first and alias_first. The Unknown From clause and all partial statuses are retained; no combined certificate is claimed.

Computed From dependencies include context/count/table bytes and query bytes. Four isolated diagnostics remain Unknown: a nonempty external query; an isolated strcmp dependency correction using strlen(s2) for the second string; a known-active first entry with fixed count five; and separate inactive/active contract behaviors. The behavior candidate has two Unknown clauses. Candidate header/source selection was checked. None was adopted, and the maintained string model is unchanged. The experiments do not establish that any single issue explains the original failure.

ASan/UBSan pass 44,292 actual calls against an independent byte-comparison and reverse-walk first-match oracle. Tests include all 256 four-entry layouts over four strings on three old-state patterns; every old byte value in another layout; counts 0 through 4; empty, prefix, missing, non-ASCII and maximum-field-length queries; duplicate matches; query/table aliases; complete context/table frames; and four minimally initialized zero/inactive controls.

A negative control adds the false postcondition that every result is NULL. It is rejected while both real postconditions still prove (2/3 selected goals). Strict native caller builds, token/preprocessing equality, stable hashes, 31 policy tests and 14 feature tests pass. Generic alignment/function-pointer limitations remain visible. Exact caller/model diagnostics are preserved rather than recast as accepted evidence.

Replay from CycloneTCP into a fresh output directory:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/coap-resource-lookup-selection.json --out FRESH --jobs 2 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
~~~

Companion drivers: verify_coap_resource_lookup_{context,dependencies,native,native_contexts}.py with --run FRESH --out FRESH_MODE. Candidate sources and exact commands are under out-coap-resource-lookup-next.
