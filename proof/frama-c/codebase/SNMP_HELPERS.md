# SNMP message metadata helpers

Follow-up to [FEATURE_BODY_COVERAGE.md](FEATURE_BODY_COVERAGE.md). [Evidence index](snmp-helpers-results.json), [annotation/profile patch](snmp-helpers-annotations.patch).

The final frozen replay `out-snmp-helpers-final-r2` closes all **156/156 scheduled independent WP goals for `snmpInitMessage`** and **49/49 for `snmpComputeMessageOverhead`**, with SNMP v1, v2c and v3 bodies enabled. The separate combined contexts have 120 and 41 Valid target properties. The From replay validates all 39 initializer dependency clauses and all three overhead dependency clauses. These are counts of recorded obligations, not a certificate for unsupported WP alignment/function-pointer guards. Neither helper makes indirect calls. Other preprocessing configurations remain outside this checkpoint.

The initializer requires a writable message object and initializes exactly its metadata fields. Its frame deliberately leaves payload bytes and `bufferLen` untouched; the context starts with an uninitialized automatic object and confirms those locations remain unwritten. It does not impose whole-object initialization on the caller.

The overhead helper requires the version and only the lengths read in the selected version to be initialized. The context retains every int32 version (including invalid values) and the full size_t range for those lengths. The contract preserves unsigned arithmetic wrap, records error cases, and guarantees a writable output region within the message buffer on success. It does **not** prove that wrapped arithmetic computes a mathematically accurate reservation for every size_t length. The dependency frame includes both data and branch-control dependencies, and preservation of old outputs on failure. No private late-defined padding macro is required by the public declaration.

The first public-header attempt failed parsing because a constant was defined only later through circular includes; that run is retained as a failure. The first dependency refinement omitted indirect control dependencies and left three From properties Unknown. Both failed attempts are archived in `out-snmp-helpers-next`; only the final r2 commands are accepted here. No executable C was changed. Native token/preprocessor checks, 29 policy tests, nine feature-profile tests and both schedule-integrity checks pass. The runner still labels these targets unreviewed; its raw status has not been rewritten into a certificate.

The actual-body `snmpFormatReportPdu` diagnostic now completes instead of stopping at the initializer's unbounded frame. Its [context](contexts/snmp_pdu_snmpFormatReportPdu.c) initializes only read inputs, leaves the response unwritten, retains all int32 versions/identifiers, all eight named error cases plus the default, context-name lengths 0..32, engine lengths 0..32, username lengths 0..32, authentication lengths 0..64 and privacy lengths 0..8. These are explicit bounded storage assumptions. The USM MIB counters are disabled in this profile, so the encoded counter is one. The reached formatter runtime checks are Valid, but ASN.1 byte-initialization checks and one overhead existential postcondition remain Unknown in raw Eva. Dead paths and unrelated assumed specifications are excluded. This diagnostic is not an independent formatter or ASN.1 proof.

Replay the helper batch from the CycloneTCP root into a fresh output directory:

```sh
python3 proof/frama-c/codebase/verify_codebase.py \
  --all-codebase --individual \
  --selection-file proof/frama-c/codebase/snmp-helpers-selection.json \
  --target-overrides proof/frama-c/codebase/snmp-helpers-targets.json \
  --out proof/frama-c/codebase/out-snmp-helpers-replay \
  --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 \
  --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces \
  --context-after-proved --continue-on-model-warnings \
  --string-model local-no-non-escaping --eva-before-wp
```

Exact argv, source/configuration hashes, tool versions, From reports and formatter diagnostic are indexed in the evidence record. Earlier checkpoints retain their own manifests. Further work continues on formatter dependencies and the unresolved queue.
