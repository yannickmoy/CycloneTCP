# Heap-backed memory-pool release

Follow-up: [FEATURE_BODY_COVERAGE.md](FEATURE_BODY_COVERAGE.md) restores substantive HTTP/WebSocket/SNMP analysis coverage.

Follow-up to [MV_SMI.md](MV_SMI.md). [Evidence index](pool-free-results.json), [annotation patch](pool-free-annotations.patch), [ownership controls](contexts/mem_pool_free_controls.c).

`memPoolFree` remains **6/7 independent WP goals Valid**. The remaining libc `free` precondition is Degenerated/Unknown because this WP model does not implement `\freeable`/`\allocable`. Adding the correct caller requirement does not repair that model limitation. The combined ARP ownership context has **6/6 Valid target properties**, with the actual no-RTOS `osFreeMem` body inlined. This is a bounded context result, not a universal allocation-safety certificate.

The matching declaration/definition contracts now require a null or freeable pointer in the no-RTOS, heap-backed configuration and specify termination, no exit, and the existing heap-status effect. The shipped no-RTOS `osFreeMem` has tracing disabled internally. Other OS overrides and fixed-pool implementations retain unresolved contracts. No allocation/free-frame guarantee or model axiom was introduced. The existing `\from` clause was retained; this checkpoint is not a separate From analysis of that dependency.

Three positive Eva calls check a 32-byte allocation, null, and a zero-size allocation, retaining allocation failure. All three caller preconditions are Valid. Separate stack-pointer and interior-pointer controls are rejected at the ownership precondition; their subsequent Dead body properties are not proofs. The versioned control source is byte-identical to the executed diagnostic source.

The actual ARP context validates the new requirement at `netBufferFree` and `netBufferSetLength`. The IPv4 packet replay validates its reached `netBufferFree` call. Remaining Dead call sites and other ownership graphs are not counted. No precondition was propagated to unrelated callers without evidence.

Native C token/preprocessor checks pass, and integrity checking confirms the seven-goal schedule with one unresolved goal. The patch changes annotations only. Exact commands, tool versions, source hashes, positive/negative controls and caller checks are in the evidence index. Earlier proof checkpoints keep their own source manifests.

Replay from the CycloneTCP root into a fresh output directory:

```sh
python3 proof/frama-c/codebase/verify_codebase.py \
  --all-codebase --individual \
  --selection-file proof/frama-c/codebase/pool-free-selection.json \
  --target-overrides proof/frama-c/codebase/pool-free-targets.json \
  --out proof/frama-c/codebase/out-pool-free-replay \
  --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 \
  --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces \
  --context-after-proved --continue-on-model-warnings \
  --string-model local-no-non-escaping --eva-before-wp
```

GUI replay uses `python3 proof/frama-c/gui.py` with the saved target command; preserve `-inline-calls osFreeMem`. The allocation-model gap and other configurations remain open. Work continues on the feature-enabled HTTP/WebSocket/SNMP entries.
