# OID decoder proof closure

[Evidence](oid-decode-closure-results.json), [annotation patch](oid-decode-closure-annotations.patch).

**oidDecodeSubIdentifier now proves all 136 independent obligations, including all 30 runtime and initialization checks.** This closes its earlier arithmetic, overflow-bound and exact-result gaps. The contract, accepted inputs, executable C and installed models are unchanged.

Eight checked assertions expose shift/multiply equivalence, disjoint bit fields, seven-bit digits and the accumulated prefix. Ten new loop invariants bound the accumulator above and below using the first digit. Two local universally quantified assertions have their own discharged obligations; they are not axioms. The scoped strategy converts bit operations and proves the resulting children with the existing Why3 portfolio. These are replayable tool results, not an independently checked proof certificate.

A wrong shift-by-six disjointness assertion remains unproved, with a=1,b=64 as a counterexample. Fixed two-byte callers validate decoding129 and reject a deliberately false zero result. Intermediate failures, including a budget increase that did not close the overflow obligations, remain in the evidence.

The three wrappers remain unreviewed overall. Index and Port retain the scalar-return initialization gap. Unsigned32 passes its independent forwarding proof with actual helper closure, but variable read-prefix dependency checks remain open. No-filter-init and actual-body inlining did not resolve the wrapper gaps; the latter also reports skipped statement specifications and is not adopted.

| Wrapper | Independent WP | Actual-helper caller WP | Target/helper From |
|---|---:|---:|---|
| mibDecodeIndex | 44/45 | 120s timeout; no final report | {'Valid': 6, 'Unknown': 6} |
| mibDecodeUnsigned32 | 40/40 | 120s timeout; no final report | {'Valid': 6, 'Unknown': 8} |
| mibDecodePort | 64/65 | 120s timeout; no final report | {'Valid': 7, 'Unknown': 7} |

Intact-loop caller results:

- mibDecodeIndex: 98/98 WP; {'Valid': 335, 'Unknown': 6}.
- mibDecodeUnsigned32: 93/95 WP; {'Valid': 320, 'Partially proven': 29, 'Unknown': 10}.
- mibDecodePort: 120s timeout; no final report; {}.

All 73 explicit caller assertions validate in Eva. The unfolded combined runs time out at120seconds without final proof reports and are not accepted as complete. An intact-loop Index replay closes98/98WP goals and leaves only six dependency clauses Unknown. The corresponding Unsigned32 control reaches93/95, with initialization-invariant preservation and the stop-position assertion still open; Port again times out. These diagnostics do not replace the original attempts or establish the dependency claims. Native ASan/UBSan checks pass **6,488,910 calls**, using a multiplication/remainder oracle, exhaustive first-byte pairs, valid and truncated values, full frames, permitted aliases, read-only error cursors and exact1/4/5byte input allocations with advertisedSIZE_MAX length. Three strict native caller checks, frozen input checks, executable-token identity,31 policy tests and15 feature tests pass.

Other families retain their historical source bindings; this helper result does not automatically recertify them. All three registry review flags stay false. The earlier helper101/108 checkpoint remains in [MIB_OID_DECODE.md](MIB_OID_DECODE.md).

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/mib-oid-decode-selection.json --out FRESH --jobs 2 --prover-jobs 2 --timeout 1 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_mib_oid_decode_helpers.py --run FRESH --out FRESH_HELPER
python3 proof/frama-c/codebase/verify_mib_oid_decode_context.py --run FRESH --out FRESH_CONTEXT --actual-helper
python3 proof/frama-c/codebase/verify_mib_oid_decode_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_mib_oid_decode_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_mib_oid_decode_native_contexts.py --run FRESH --out FRESH_TYPES
~~~

The main runner and actual-body context command still report unresolved wrapper/context results.
