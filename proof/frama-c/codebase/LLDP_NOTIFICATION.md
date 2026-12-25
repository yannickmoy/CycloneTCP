# LLDP notification-enable getter

Follow-up to [LLDP_PORT_GETTERS.md](LLDP_PORT_GETTERS.md). [Evidence index](lldp-notification-results.json), [annotation and registry patch](lldp-notification-annotations.patch).

The actual RX-enabled `lldpMgmtGetNotificationEnable` body is registered as `proved`: **38/38 independent goals**, **23 Valid context properties**, **84 Valid caller requirements**, **5 Valid From clauses**, and **10 Valid controls**.

This getter has different error handling from the preceding nine getters. A null context returns ERROR_WRITE_FAILED, and there is no null-output check. Zero/high indices return ERROR_INVALID_PORT before touching output. Therefore the contract requires writable output exactly for a valid selected port; null output is retained on no-dereference error paths. A valid read requires the relevant context/table storage and only the selected source field initialized. Success copies the exact old bool_t value, including non-Boolean integer representations, initializes output and changes no other storage. No separation requirement is introduced.

The fourteen-call context retains all unsigned indices and bool_t field values, with separate valid-index call sites. It checks source self-aliasing, another-row output and output aliasing the context's running field, as well as null/one-past error cases and an empty table with an unwritten pointer. Unrelated payload and port-context storage remain unwritten.

A separate negative contract control supplies a valid context/port and initialized source flag but null output. Exactly the writable-output caller requirement is rejected; the other five requirements are Valid. Dead properties after rejection are excluded from positive evidence. This verifies the precondition boundary; it does not claim that a null output receives a runtime error return on a successful-read path.

Separate TX/RX-disabled controls prove the constant ERROR_READ_FAILED branch at **2/2 goals**, with an explicit no-RTE exception. The enabled null-context error value is recorded exactly as implemented. There are no callees, assumed external effects or new axioms. Native preprocessing matches saved pre-annotation sources for both profiles; hashes stayed frozen. No executable C changed. Other configurations, asynchronous mutation and generic unsupported WP guards remain outside this checkpoint. The IGMP router-port shift defect remains unresolved.

Replay from the CycloneTCP root with `python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/lldp-notification-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp`. Exact dependency and control commands and hashes are indexed above.
