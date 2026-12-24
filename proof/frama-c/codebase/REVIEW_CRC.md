# Nine CRC helper proofs

All nine selected helpers passed independent WP for runtime safety and termination,
and a separate Eva+WP run in a constructed byte-buffer context. Only contracts,
loop annotations and proof configuration changed. No executable C changed.

| Function | Independent WP goals | Combined Valid target properties |
| --- | ---: | ---: |
| adin1110CalcCrc | 39 | 27 |
| adin1111CalcCrc | 39 | 27 |
| dm9000CalcCrc | 37 | 25 |
| enc28j60CalcCrc | 38 | 26 |
| enc424j600CalcCrc | 38 | 26 |
| enc624j600CalcCrc | 38 | 26 |
| ksz8851CalcCrc | 38 | 26 |
| lan9250CalcCrc | 38 | 26 |
| adin2111CalcCrc | 39 | 27 |

The contracts require readable, initialized input bytes. Functions whose outer
counter is `uint_t` additionally require the length to fit that counter, allowing
the loop variant to decrease without counter wrap. Empty inputs, including null
with zero length, remain allowed. Frames describe the returned value only;
loop invariants record bounds and initialized accumulator state. Bytes preserves
the relationship between generic input pointers and byte accesses. CRC8 routines
use the existing CoreShift tactic. These bodies have no callees, global reads or
hardware operations. Complete CRC functional correctness is outside this proof.
Callers must establish the new input requirements.

Eva uses arbitrary initialized bytes in one 64-byte array, lengths 0..64 and an
additional null/zero call. Independent WP covers the stated contracts beyond this
bounded context. The machine model remains x86_64; this is not a hardware or
embedded-ABI certificate.

## Dependency investigation

From initially validated `assigns` but left the length-dependent `\from` clauses
Unknown. Separate constant-length call sites for all lengths 0..64 resolved the
precision issue without changing the functions, contracts or finite length set.
All nine assigns/from checks and all generated wrapper call preconditions are
Valid. This is bounded dependency validation, not a universal dependency proof.
The original interval attempts remain in the evidence record.

The reusable generator and its limits are documented in LEANin's dependency
guide. No Frama-C bug is claimed from this precision difference.

## Evidence and replay

The [source-bound results](review-crc-results.json) retain the reports, hashes,
per-function scope, interval diagnostics and constant-length validation.
The [incremental patch](review-crc.patch) includes the annotations and contexts.
Source, input and checkpoint checks passed before updating all nine queue entries.
Large raw files remain ignored under `out-review-crc`.

From the repository root with the recorded toolchain on PATH:

```sh
python3 proof/frama-c/codebase/verify_codebase.py \
  --all-codebase --individual \
  --selection-file proof/frama-c/codebase/review-crc-selection.json \
  --jobs 1 --prover-jobs 1 --timeout 5 --wall-timeout 60 \
  --diagnostic-wall-timeout 20 --eva-timeout 20 --context-wp-timeout 45 \
  --eva-before-wp --eva-gate-wp --contract-interfaces --context-after-proved \
  --string-model local-no-non-escaping \
  --out proof/frama-c/codebase/out-review-crc-replay
```

Use a new output directory. To open a retained combined proof:

```sh
python3 proof/frama-c/gui.py proof/frama-c/codebase/out-review-crc/first/drivers__eth__dm9000_driver.c/dm9000CalcCrc/eva/dm9000CalcCrc/combined/command.txt
```

The outer function `command.txt` opens independent WP. Constant-length dependency
commands and generated harnesses are under `out-review-crc/from-fixed-generated`.
