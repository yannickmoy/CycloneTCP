# Two-chunk checksum follow-up

Follow-up: [RESUME_PROOFS.md](RESUME_PROOFS.md) closes the scheduled base-checksum WP goals; alignment remains open. This page retains its original source-bound results.

This continues [CHECKSUM_RANGE.md](CHECKSUM_RANGE.md). The [evidence index](checksum-two-results.json) binds results to source hashes, tools, reports and replay commands. It is not a full-stack certificate.

## Changes and results

A nonrecursive two-descriptor initialization predicate describes the same clipped slice as the existing recursive predicate at count two. Both checksum wrapper contracts select it for two chunks. This allows Eva to evaluate the ICMP header-plus-payload buffer after `netBufferConcat`, which references the source storage rather than copying its bytes. Other descriptor counts retain their prior contracts.

The equivalence control proves both scheduled WP goals. All six positive Eva controls are Valid, including unwritten-prefix/suffix rejection, empty slices and skipped chunks. The deliberately incorrect prefix assertion is Invalid or unreachable; subsequent Dead rows are not proofs.

Two local byte facts prove the base checksum's trailing 16-bit initialization check. The leading 16-bit and loop 32-bit checks remain unresolved. More extensive byte/halfword assertions did not close them and were removed from the production annotations. No executable C or library model was changed.

| Function | Independent WP goals | Combined context target properties |
| --- | --- | --- |
| `ipv4ProcessDatagram` | 26/61 | 62 Valid |
| `ipCalcChecksum` | 68/70 | 12 Partially proven, 38 Valid, 3 Unknown |
| `ipCalcChecksumEx` | 72/72 | 10 Partially proven, 37 Valid, 3 Unknown |
| `ipCalcUpperLayerChecksum` | 21/21 | 12 Valid |
| `ipCalcUpperLayerChecksumEx` | 24/24 | 15 Valid |
| `nbnsProcessMessage` | 16/31 | 31 Valid |

In the recorded packet contexts, the ICMP call at `ipv4/icmp.c:481` now has **6/6 Valid checksum preconditions**, compared with one Unknown before. The TCP reset and NBNS UDP send-buffer calls retain **9/9 Valid** each. The separate IPv4-context UDP path is Dead and contributes no successful check.

The three complete wrapper proofs remain conditional on their callee contracts. Base-checksum alignment remains open: WP skips unsupported alignment guards and Eva retains alignment alarms. Packet Typed/union qualifications, deeper callee obligations, and the original finite context limits remain. In particular, zero MTU, empty caches and absent active NIC backends do not cover a normal transmitting stack.

## Integrity and replay

The frozen six-function runner checks input hashes and native token/preprocessor equivalence against the authorized executable baseline. The [incremental annotation patch](checksum-two-annotations.patch) is relative to the prior checksum checkpoint, not upstream. It adds one shared predicate and two local assertions, and changes two unique wrapper preconditions in both their declaration and definition. The separate [control file](checksum_two_chunk_controls.c) contains six Eva assertions and a two-goal independent equivalence proof; it is not linked into production or assumed by its proofs.

Replay from the CycloneTCP root into a fresh output directory:

```sh
python3 proof/frama-c/codebase/verify_codebase.py \
  --all-codebase --individual \
  --selection-file proof/frama-c/codebase/checksum-range-selection.json \
  --target-overrides proof/frama-c/codebase/checksum-range-targets.json \
  --out proof/frama-c/codebase/out-checksum-two-replay \
  --jobs 3 --prover-jobs 2 --timeout 5 --wall-timeout 180 \
  --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces \
  --context-after-proved --continue-on-model-warnings \
  --string-model local-no-non-escaping --eva-before-wp
```

A nonzero runner status is expected for unresolved/unreviewed targets. The exact control commands are indexed in the JSON record. GUI replay uses `python3 proof/frama-c/gui.py` with the corresponding `command.txt` under `out-checksum-two-final`; regenerate Eva after changing any source contract.

## Remaining work

The base checksum's leading and loop word loads and alignment need further model/proof investigation. The packet handlers retain independent and callee-closure obligations. Continue the investigation queue without promoting finite-context results to universal proofs.
