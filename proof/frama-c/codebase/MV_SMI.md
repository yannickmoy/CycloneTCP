# MV88E6060 SMI and PHY access proofs

Follow-up: [MEM_POOL_FREE.md](MEM_POOL_FREE.md) records heap ownership requirements and the remaining allocation-model gap.

This follows [BUFFER_CONCAT.md](BUFFER_CONCAT.md). [Evidence index](mv-smi-results.json), [incremental annotation patch](mv-smi-annotations.patch).

## Results

`mv88e6060WritePhyReg` completes **7/7 independent WP goals**, under its SMI helper contract. The actual SMI helper and read path have also been investigated; their independent gaps remain visible. All four actual bodies have every target property Valid in the recorded Eva/WP contexts, conditional on the explicit named external callback model. This is not an unconditional driver or hardware certificate.

| Function | Independent scheduled goals Valid | Combined context properties |
| --- | --- | --- |
| `mv88e6060WriteSmiReg` | 28/30 | {'Valid': 31} |
| `mv88e6060ReadSmiReg` | 30/34 | {'Valid': 32} |
| `mv88e6060WritePhyReg` | 7/7 | {'Valid': 6} |
| `mv88e6060ReadPhyReg` | 10/11 | {'Valid': 8} |

The SMI write helper retains two unsupported function-pointer validity goals. The SMI read helper retains those two plus two modular return-initialization goals. The PHY read wrapper retains one modular return-initialization goal. The exact seven failed goal records, Degenerated/Stronger warnings and context results are in JSON. No RTE check was suppressed. The calls annotations survive normalization here; this does not repair the converted 8-bit KSZ reader cases recorded earlier.

## Contracts and assumptions

The new [model header](../models/mv_smi.h) separates structural pointer/callback facts from initialization. Each path requires only its used SMI or NIC callback; SPI and unused interface fields are not required. The four guarded contracts give termination and a device-token write frame under that model. Invalid PHY ports accept null interfaces; invalid PHY reads return zero. Outside the model guard, the original unresolved board-effects contracts remain.

The reused named callback contracts are **external assumptions**: they preserve ordinary C storage and allocation lifetimes, affect the abstract device token, and permit every 16-bit read value. Concrete board implementations, interrupt/DMA/concurrency effects, physical register behavior and bus progress are not proved. The synthetic Eva write callback is empty; it is an abstraction, not a verified physical implementation.

Contexts exercise every byte-sized port/device/register/base address, both SMI and NIC fallback choices, all 16-bit write values and arbitrary 16-bit reads. PHY wrappers also get null-interface invalid-port calls. Only the interface fields used by these routines are initialized. The contexts do not cover other callback targets, descriptor layouts or concurrency.

## Return-value control

A small 8/16/32-bit scalar forwarding control reproduces the modular gap: **15/18** independent goals pass; each remaining obligation has only a conditional initialization-preservation fact and cannot establish initialization of the returned local. With concrete constant-return callee bodies inlined, the reduced schedule passes **15/15**. The different schedule reflects normalization/inlining. This isolates an analysis/specification limitation; it neither proves the arbitrary external callbacks nor justifies inserting return temporaries into production C. No such executable workaround was adopted.

## Validation and replay

Production C tokens match the approved upstream-plus-fixes baseline; only annotations changed in the driver. Matching declaration and definition contracts were checked in the final profile. The frozen manifest and native syntax/preprocessing checks pass. The 29 proof-policy tests pass. Report-integrity checks confirm all four exact schedules and preserve the unresolved obligations. GUI replay preparation passes.

From the CycloneTCP root, use a fresh output directory:

```sh
python3 proof/frama-c/codebase/verify_codebase.py \
  --all-codebase --individual \
  --selection-file proof/frama-c/codebase/mv-smi-selection.json \
  --target-overrides proof/frama-c/codebase/mv-smi-targets.json \
  --out proof/frama-c/codebase/out-mv-smi-replay \
  --jobs 2 --prover-jobs 2 --timeout 3 --wall-timeout 160 \
  --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces \
  --context-after-proved --continue-on-model-warnings \
  --string-model local-no-non-escaping --eva-before-wp
```

Use `python3 proof/frama-c/gui.py` with the selected target's saved `command.txt` for GUI replay. All four results are source-bound; the earlier checksum, getter and concatenation checkpoints retain their separate manifests. The model introduces no physical-backend certification.

Continue with memory-pool release and the five older HTTP/WebSocket/SNMP entries whose feature-disabled profiles omitted their substantive bodies. The broader queue and the seven independent helper obligations remain open.
