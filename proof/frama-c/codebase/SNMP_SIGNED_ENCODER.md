# Signed SNMP integer encoder

Follow-up to [SNMP_STATUS.md](SNMP_STATUS.md). [Evidence index](snmp-signed-results.json), [annotation patch](snmp-signed-annotations.patch).

`snmpEncodeInt32` passes **98/99 independent modular WP goals** and **103/104** in an actual-endian-body proof. Both leave `bytes_snmpEncodeInt32_encode_ensures_4` unresolved: initialization of the produced byte prefix after storing the output length. The combined context contains **60 Valid properties and one Unknown**, with all seven call preconditions Valid. This function is not certified complete.

The contract retains all signed int32 values, null-argument errors and overlapping output storage. Non-null outputs require a writable four-byte destination and a writable length object; this is a sufficient worst-case capacity, not a minimal-capacity theorem. Outputs may begin uninitialized. Successful calls guarantee a length from one through four and have a bounded write frame. Both loops have bounds, initialization invariants and decreasing variants. No separation requirement, initial output-initialization requirement or implementation change was used to remove the remaining obligation.

The existing word-to-byte ghost bridge is called through the signed value's corresponding unsigned pointer type. Its six obligations and the endian helper's two obligations pass independently in the current Bytes-model project. The full-body check omits only the already-verified endian callee's ACSL contract from a temporary view, then inlines its unchanged implementation. There are no callee entry requirements to lose at that boundary, and the caller contract remains unchanged. Executable tokens and native preprocessing are identical; no generated statement contract is skipped. The bridge's call requirements, loop obligations and scheduled RTE checks pass. Generic unsupported WP alignment/function-pointer guard classes remain excluded.

The printed residue is a byte-initialization fact after `write_init64(..., length, true)`, allowing the length object to overlap the byte buffer. Prior minimal length-store and byte-initialization controls reproduce this unresolved case. The built-in `Memory`/filter strategy still leaves one of the five selected postconditions unproved; it supplies no new assumptions. No model defect or C defect is established by these solver timeouts. The installed model definitions were inspected read-only; no library axiom was modified.

The context covers ordinary separate unwritten outputs, all null combinations, one-past companions on early-error paths, and an overlapping three-word union with destination offsets 0..sizeof(size_t). Other layouts are outside this bounded context. No byte-value serialization guarantee is claimed for overlapping outputs. Native checks, unchanged-input checks and 29 policy tests pass. No From relation was added. Exact source/configuration hashes, commands, full schedules, diagnostics and tool versions are indexed.

Replay the modular profile from the CycloneTCP root into a fresh output directory:

```sh
python3 proof/frama-c/codebase/verify_codebase.py \
  --all-codebase --individual \
  --selection-file proof/frama-c/codebase/snmp-signed-selection.json \
  --target-overrides proof/frama-c/codebase/snmp-signed-targets.json \
  --out proof/frama-c/codebase/out-snmp-signed-replay \
  --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 \
  --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces \
  --context-after-proved --continue-on-model-warnings \
  --string-model local-no-non-escaping --eva-before-wp
```

This records a specific remaining obligation rather than treating a partial proof as a certificate. Investigation continues on the remaining queue.
