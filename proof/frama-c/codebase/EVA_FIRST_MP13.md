# STM32MP13 prerequisite repair and leaf proofs

Both Ethernet driver files now compile and parse using the official
[STM32CubeMP13 revision](https://github.com/STMicroelectronics/STM32CubeMP13/tree/0ef689b06775da063006da84d952d8bd48f9e5e1).
The profile selects `STM32MP135Fxx`, `CORE_CA7` and `USE_STM32MP13XX_DK`, and copies
the vendor HAL configuration template unchanged. GPIO configuration branches are
enabled. Downloads stay in ignored caches. The host `x86_64` ABI is retained;
this is not a verified embedded ABI, device-state or interrupt model.

The [pinned supplemental profiles](sdk-eva-first-profiles.json) cover 32 functions.
The [combined profiles](sdk-eva-first-all-profiles.json) provide 57 native/parse
successful C files containing 824 inventory definitions for the next broad run.
Compilation success is distinct from RTE proof.

## Checked outcomes

The complete 32-function screen passed final input/native checks. It recorded
22 Eva deferrals, two WP blockers, six wall timeouts, and two independent-report
coverage rejections. The latter were empty default PHY-reset hooks: their combined
proofs already passed, but the independent acceptance check expected an RTE guard.

Four functions then received individual review and a checked follow-up:

| Function | Independent WP | Eva+WP | Scope |
| --- | --- | --- | --- |
| `stm32mp13xxEth1CalcCrc` | 39/39, Bytes | 26 Valid target properties; 13/13 WP goals | Complete stated buffer contract; no callees or hardware accesses |
| `stm32mp13xxEth2CalcCrc` | 39/39, Bytes | 26 Valid target properties; 13/13 WP goals | Same, separately replayed |
| `stm32mp13xxEth1ResetPhy` | 1/1 | 3 Valid; 1/1 WP | Empty default weak implementation only |
| `stm32mp13xxEth2ResetPhy` | 1/1 | 3 Valid; 1/1 WP | Empty default weak implementation only |

The CRC contracts require initialized readable bytes and a length representable
by the `uint_t` loop counter. Empty input and null with zero length remain allowed.
Frames/dependencies describe the returned value only. Both loops have bounds,
initialization invariants, write frames and decreasing variants. No executable
driver code changed. Incoming callers must establish the new requirements.

The CRC contexts use one 64-byte array with arbitrary initialized bytes and length
0..64, plus a separate null/zero call. All six wrapper precondition checks are Valid.
The independent proofs cover the stated contract beyond these bounded contexts.
The reset proofs do not cover replacement board hooks or establish physical reset.
SDK assembly/builtin warnings concern code not called by these four leaf bodies.

**28 functions remain unresolved in this subset.** The
[per-function queue](eva-first-mp13-investigation-queue.json) records the completed
four reviews and retains the other 28 as pending investigation. Their first
blockers cluster around MMIO validity and reachable device states, IRQ/HAL/callback
effects, buffer/descriptor ownership and global-index invariants, and polling
loops. A polling loop cannot receive a decreasing variant without a justified
liveness argument; an arbitrary counter or assumed hardware response is not a
proof. These diagnostics are not counts of C defects.

The [results](eva-first-mp13-results.json) retain hashes, scopes and all three
completed runs. The [annotation patch](eva-first-mp13-contracts.patch) contains
the production C/header delta. Whole-codebase totals are unchanged here.

## What resolved the blockers

1. The wrapper generator emitted a value-return statement for `__weak_func void`.
   Its correction applies to [298 candidate definitions](eva-first-wrapper-repair-selection.json).
   GCC and Eva accept the repaired minimal wrapper; this was a runner bug.
2. Eva prints an end-state heading even for `NON TERMINATING FUNCTION`. The gate
   and combined acceptance check now examine this status. In the hardware cases,
   an invalid MMIO access can eliminate all returning states.
3. Typed hid the CRC's `void *` to byte-pointer conversions. The printed goals used
   unrelated pointers in preconditions and reads. Plain `Bytes` preserves those
   relationships. `Bytes+raw` added local-initialization difficulties and timed out;
   it is not required for this leaf. Intermediate assertions cannot reconstruct a
   relationship that the memory model omits.
4. The reset hooks have genuinely empty, unconditional bodies. Their per-target
   `allow_no_rte` exceptions are justified by that review; the nonempty contract
   proof remains required. No blanket exception was introduced.

## Replay

From the repository root, acquire the pinned SDK if necessary:

```sh
python3 proof/frama-c/codebase/replay_sdk_profile.py \
  drivers/mac/stm32mp13xx_eth1_driver.c \
  --manifest proof/frama-c/codebase/sdk-eva-first-profiles.json \
  --sdk-root proof/frama-c/codebase/out-eva-first-sdk-cache \
  --fetch --parse --out proof/frama-c/codebase/out-mp13-human-sdk
```

Replay the four reviewed functions (a fresh output directory is required):

```sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual \
  --selection-file proof/frama-c/codebase/eva-first-mp13-leaves-selection.json \
  --out proof/frama-c/codebase/out-mp13-human \
  --sdk-root proof/frama-c/codebase/out-eva-first-sdk-cache \
  --sdk-manifest proof/frama-c/codebase/sdk-eva-first-profiles.json \
  --eva-gate-wp --context-after-proved --contract-interfaces \
  --jobs 1 --prover-jobs 1 --wall-timeout 45 --diagnostic-wall-timeout 15 \
  --timeout 3 --eva-timeout 20 --context-wp-timeout 30
```

Use `eva-first-mp13-selection.json` instead to retry all 32 functions. Open the
retained CRC Eva+WP proof without overwriting its reports:

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-eva-first-sdk-repair/mp13-leaves-bytes/drivers__mac__stm32mp13xx_eth1_driver.c/stm32mp13xxEth1CalcCrc/eva/stm32mp13xxEth1CalcCrc/combined/command.txt
```

This GUI launch was checked with `--print`. The analogous port-2 path selects the
other CRC. The function's outer `command.txt` selects independent WP instead.
