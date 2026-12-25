# LLDP MSAP identifier comparison

[Evidence](lldp-msap-compare-results.json), [annotation patch](lldp-msap-compare-annotations.patch).

**lldpCompareMsapId remains unresolved: 55/82 independent goals and 6/45 supplemental caller goals.** Typed reports incompatible unsigned/signed byte-pointer views, and Alt-Ergo/Z3/CVC5 encounter Why3 `unbound variable in of_term` translation failures. Both disabling initialization filtering and disabling ordinary hypothesis filtering reproduce 55/82 with the same translation error; neither setting is adopted. Region aborts in an existing signed-byte string-logic term without a region. The caller has 238 Valid, 50 Unknown and six Partially proven selected properties. No complete proof is claimed and the registry remains unreviewed.

The contract specifies normalized FALSE/TRUE and the actual comparison order: chassis lengths, chassis bytes, port lengths, port bytes. Both descriptor objects and their chassis-length fields must be readable/initialized. Chassis pointers and bytes are required only when chassis lengths match. Port lengths are required only when chassis identifiers match; port pointers and bytes only when their lengths also match. All size_t lengths remain permitted, subject to valid reached extents. Read-only descriptors, self-comparison, overlapping payloads and payloads inside descriptor metadata are allowed; no separation requirement is added. Reached memcmp calls require non-NULL object/one-past pointers, including zero-length calls. Earlier length mismatches may leave unused pointers and later fields NULL or unwritten.

A fully defined chassis-equality predicate shares the existing memcmp logic; it is not a new axiom. The proof uses the existing libc specification, including generated termination/no-exit clauses, and does not verify libc's implementation. All memory writes are excluded by the frame.

Three of four From clauses validate in the main caller; the chassis-byte-mismatch clause remains Unknown. The broad caller retains arbitrary octets and derived one-bit differences, which the analysis does not fully relate. A separate concrete unequal one-byte chassis pair validates that active branch's From clause and both result/unread-port assertions. The other reported clauses in that diagnostic are inactive; this finite control does not validate the whole contract or replace the unresolved general caller. Eva proves ten of the main caller's sixteen assertions directly.

Native ASan/UBSan tests execute **2883588 calls** against an independent bytewise equality oracle. Every uint16 octet-pattern seed is used across four lengths and eight cases: equality, chassis-length/data mismatch, port-length/data mismatch, self-comparison, overlapping payloads and payloads aliasing descriptor length fields. Three full-width size_t partitions exercise four early length-mismatch shapes with unused fields unwritten. Actual static-const descriptors and concrete unequal chassis inputs with unwritten port fields are included. Whole descriptors and all payload arrays are compared after ordinary calls; no-write behavior is also specified universally by the contract. These finite native checks do not replace the open model and translation obligations.

The first profile failed parsing because the final memcmp logic call omitted its two memory labels. Explicit Here/Here labels corrected only that annotation. Four companion launchers were stopped while waiting for nonexistent target commands, before any analysis or compilation; the failed inputs and statuses are retained. The corrected profile was replayed completely.

One strict native caller check, token/preprocessing equality, stable hashes, 31 policy and twelve feature tests pass. No production executable or installed-model changes.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/lldp-msap-compare-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_lldp_msap_compare_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_lldp_msap_compare_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_lldp_msap_compare_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_lldp_msap_compare_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
~~~
