# LLDP range-checked setters

Follow-up to [LLDP_NEIGHBOR_SELECTOR.md](LLDP_NEIGHBOR_SELECTOR.md). [Evidence index](lldp-setters-results.json), [annotation and registry patch](lldp-setters-annotations.patch).

`lldpMgmtSetReinitDelay`, `lldpMgmtSetTxDelay`, and `lldpMgmtSetNotificationInterval` are registered as `proved` with TX/RX enabled.

Each has **25/25 independent goals**, **13 Valid context properties**, **13 Valid caller requirements**, **5 Valid From clauses**, and **10 Valid control assertions**. Totals: **75/75 independent**, **39 context properties**, **39 caller checks**, **15 dependency clauses**, and **30 controls**.

All unsigned input values and every signed bool_t commit representation are retained. The contracts distinguish null context, invalid value, validation without commit, and committed update. Valid writable context storage is required only when the implementation writes. Null returns ERROR_WRITE_FAILED; out-of-range values return ERROR_WRONG_VALUE; valid inputs return NO_ERROR. A nonzero commit writes exactly the new field value and initializes it; all other paths leave storage unchanged. Unwritten old fields are allowed. The ranges remain the existing source constants: reinitialization delay 1..10, transmit delay 1..900, notification interval 5..3600.

Contexts cover null and one-past error/validation companions, both valid endpoints, invalid boundaries, negative and zero commit flags, and preservation of old values, payload and socket fields. Eva initially joined writing and non-writing paths in an all-values call, leaving one From clause per setter Unknown with a spurious SELF dependency. Splitting that harness call into below-range, above-range and negative/zero/positive-commit cases retains every value and validates all dependency clauses without changing the contracts. Context proofs supplement the independent contracts; they are not whole-program caller verification.

The first run also retained a harness annotation typo diagnostic (missing backslash before initialized); it is excluded from accepted caller evidence. Corrected and partitioned reruns are preserved. No executable production C changed. Native preprocessing is identical to saved pre-annotation sources and per-run hashes stayed stable.

Separate TX/RX-disabled controls prove **6/6 constant-error goals**, with an explicit no-RTE exception; they are not substantive setter proofs. There are no callees or external effect assumptions. Other configurations, asynchronous mutation and generic unsupported WP alignment/function-pointer checks are outside the checkpoint.

Replay from the CycloneTCP root with `python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/lldp-setters-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp`. Exact dependency/disabled-control commands and hashes are indexed above.
