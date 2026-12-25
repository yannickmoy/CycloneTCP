# LLDP management getters

Follow-up to [FIELD_UPDATES.md](FIELD_UPDATES.md). [Evidence index](lldp-getters-results.json), [annotation/profile/registry patch](lldp-getters-annotations.patch).

Nine enabled getter bodies are registered as `proved`: `lldpMgmtGetMsgTxHold`, `lldpMgmtGetReinitDelay`, `lldpMgmtGetTxDelay`, `lldpMgmtGetNotificationInterval`, `lldpMgmtGetStatsRemTablesLastChangeTime`, `lldpMgmtGetStatsRemTablesInserts`, `lldpMgmtGetStatsRemTablesDeletes`, `lldpMgmtGetStatsRemTablesDrops`, and `lldpMgmtGetStatsRemTablesAgeouts`.

Each has **15/15 independent goals**, **13 Valid context properties**, **24 Valid caller requirements**, and **3 Valid From clauses**. Totals are **135/135 independent**, **117 context properties**, **216 caller checks**, **27 dependency clauses**, and **18 Valid preservation assertions**.

The contracts retain all source-field values. When both pointers are nonnull, the source context must be readable, the output writable, and only the copied field initialized. Success writes the exact old source value, initializes the output and changes no other storage. Null arguments return ERROR_READ_FAILED without dereferencing their companions. No separation requirement is introduced: separate output storage, self-aliasing with the source field, and output aliasing another context field are checked. The contexts include all null combinations and one-past companions on early-error paths. Payload and socket fields remain unwritten.

TX and RX modes are explicitly enabled in the accepted profile. Separate controls disable both modes and prove **18/18 constant-error goals**, with an explicit no-RTE exception; those are not counted as substantive getter proofs. No callees or external effect assumptions are involved. Context success supplements the independent contracts and does not enumerate every heap. Asynchronous changes, other machine layouts and generic unsupported WP alignment/function-pointer checks are outside this checkpoint.

Native preprocessing equals the saved pre-annotation sources for enabled and disabled profiles; per-run inputs are unchanged. All 29 proof-policy tests and nine feature tests pass. No executable C changed. Definition and declaration contracts agree, including feature guards inside annotation comments.

Replay from the CycloneTCP root:

```sh
python3 proof/frama-c/codebase/verify_codebase.py \
  --all-codebase --individual \
  --selection-file proof/frama-c/codebase/lldp-getters-selection.json \
  --out proof/frama-c/codebase/out-lldp-getters-replay \
  --jobs 2 --prover-jobs 2 --timeout 3 --wall-timeout 120 \
  --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces \
  --context-after-proved --continue-on-model-warnings \
  --string-model local-no-non-escaping --eva-before-wp
```

Earlier diagnostic overrides remain preserved. The registered run is the accepted checkpoint, with source/configuration hashes and exact supplementary commands indexed above.
