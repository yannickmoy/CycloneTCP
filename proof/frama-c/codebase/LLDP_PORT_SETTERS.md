# LLDP per-port setters

Follow-up to [LLDP_NOTIFICATION_SET.md](LLDP_NOTIFICATION_SET.md). [Evidence index](lldp-port-setters-results.json), [annotation and registry patch](lldp-port-setters-annotations.patch).

Both actual TX-enabled bodies are registered as `proved` with actual `lldpSomethingChangedLocal` available:

| Function | Independent goals | Context properties | Caller requirements | From clauses | Controls |
|---|---:|---:|---:|---:|---:|
| lldpMgmtSetAdminStatus | 87/87 | 30 Valid | 96 Valid | 8 Valid | 13 Valid |
| lldpMgmtSetBasicTlvFilter | 71/71 | 29 Valid | 84 Valid | 7 Valid | 11 Valid |

The helper is freshly checked at **29/29 independent goals** under these inputs. Its five original requirements at each caller are Valid. Supplementary saved-context WP proves **15/15 goals per context** on the caller/helper chain. Dead residual-loop properties after three-step analysis unfolding are excluded; the reached caller/helper properties are Valid. These two-row context checks remain distinct from the independent arbitrary-count contracts.

Contracts retain every unsigned port index, every enum/byte input value and every signed bool_t commit value. Null context returns ERROR_WRITE_FAILED, zero/high index returns ERROR_INVALID_PORT, invalid administrative status returns ERROR_WRONG_VALUE, and valid calls return NO_ERROR. The four accepted administrative states are 0..3. Committing initializes the selected status or masked low four TLV bits, and marks every port changed. Other storage is preserved. Old settings and flags may be unwritten.

Valid-index validation computes a row pointer even without commit, so readable table storage is required on that path. Committing requires the complete writable table, separated from the context count and table pointer to preserve loop controls. No whole-context separation is imposed. Invalid status returns before reading the table pointer; the context checks retain an unwritten pointer on that path. Other controls cover null/one-past zero-index errors, empty tables, all-value calls partitioned by index and commit sign, endpoints, validation preservation, and untouched payload/port-context storage.

The first diagnostic run caught a generated error-constant annotation typo. The second showed a missing indirect dependency on administrative status, which controls whether the selected field is written. Both diagnostics are retained. The corrected From clause includes this control input alongside its direct value dependency; no executable C or argument domain changed.

Native preprocessing matches saved pre-annotation sources and per-run hashes remained stable. No bodyless callees, external effect assumptions or new axioms are introduced. The disabled combined profile remains excluded because the helper unit has the previously documented TX-only macAddr build failure. Other configurations, asynchronous mutation and generic unsupported WP guards are outside this checkpoint. The IGMP router-port shift defect remains open.

Replay from the CycloneTCP root with `python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/lldp-port-setters-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp`. Exact independent-callee, dependency and supplementary commands, transformed projects and hashes are indexed above.
