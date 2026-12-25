# LLDP local-change flags

Follow-up to [LLDP_SETTERS.md](LLDP_SETTERS.md). [Evidence index](lldp-change-flags-results.json), [annotation/profile/registry patch](lldp-change-flags-annotations.patch).

The actual TX-enabled `lldpSomethingChangedLocal` loop is registered as `proved`: **29/29 independent goals**, **24 Valid context properties**, **25 Valid caller requirements**, and **9 Valid controls**. Its single From clause is Valid in the explicitly unfolded bounded context described below.

For arbitrary unsigned port counts, the contract proves that every port's local-change flag becomes TRUE and initialized, with no other writes. The count must be initialized; positive counts additionally require an initialized table pointer, writable table storage, and separation of that storage from the context's count and table-pointer fields. This separation preserves the loop controls while flags change. It permits context and table in one larger allocation when their storage ranges do not overlap. Other fields and old flag contents may remain unwritten. Empty counts permit unwritten, null and one-past table pointers.

Three invariants track bounds and the marked/initialized prefix. The loop frame and decreasing count-minus-index variant establish runtime safety, termination and output initialization. The five-call context covers the three empty-pointer cases, three unwritten flags, and arbitrary previous bool_t flag values. Payload, port context pointers and unrelated agent fields remain unwritten; the count and table pointer are preserved. Other application callers must establish the explicit storage requirements.

The ordinary From analysis joins loop iterations and retains a spurious SELF dependency. A separate context run uses Frama-C kernel `-ulevel 3` unfolding, preserving the residual loop and the transformed project, and validates the precise dependency clause. All nine controls remain Valid. This is a bounded dependency check for the constructed zero/three-port context, separate from the independent arbitrary-count WP proof. No source contract was weakened and no production code was unrolled or changed.

A separate TX/RX-disabled profile does not compile: `lldpGeneratePortAddr` accesses the TX-only `LldpPortEntry.macAddr` member without a matching feature guard. GCC and Frama-C both reject that configuration; logs are retained. It is not counted as a proof or a supported disabled profile, and no executable fix was made.

No callees, assumed external effects or new axioms are involved. Enabled native preprocessing matches the saved pre-annotation source; frozen inputs are unchanged. Generic unsupported WP alignment/function-pointer checks, asynchronous mutation and unselected configurations remain outside this checkpoint.

Replay the registered enabled target from the CycloneTCP root with `python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/lldp-change-flags-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp`. Exact unfolded-From commands, transformed source, failed disabled-profile diagnostics and hashes are indexed above.
