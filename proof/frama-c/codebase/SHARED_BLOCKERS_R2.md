# Shared blockers: backends, memory models, parsers and initialization

This follow-up applies the `socketBind` candidate to production and completes a
bounded diagnostic attempt on **all 575 functions** left from the original
595-function blocked set. Separately reviewed replays add **153 context results**:
three ordinary contexts and 150 conditional hardware/callback contexts. Of these,
152 belong to the original blocked set; the supporting STM32F4 PHY reader does not.
**423 of the original 595 remain unresolved**, after the previous 20 reviews and
these 152. No new independent WP proof is accepted in this follow-up.

The [reviewed results](shared-blockers-r2-results.json) retain per-function scope,
properties, call checks, commands and input/evidence hashes. The
[575-function diagnostic index](shared-blockers-r2-diagnostics.json) records every
attempt and its next investigation. Screen outcomes are not automatically accepted.
The [incremental patch](shared-blockers-r2.patch) covers this follow-up's production
annotations, 23 executable repairs, models and contexts. The
[SPI-only patch](spi-byte-shift-fix.patch) is an alternative export of those same
repairs; do not apply both patches. Unrelated earlier working-tree edits are excluded.

## Accepted results

| Functions | Count | Final Eva+WP checks | Scope |
| --- | ---: | --- | --- |
| `socketBind` | 1 | 14 body properties; 5 WP goals | Ordinary constructed context |
| `macStringToAddr`, `eui64StringToAddr` | 2 | 78 body properties and 46 WP goals each | Ordinary bounded string contexts |
| Optional external-interrupt wrappers | 144 | 15 body properties and 5 WP goals each | Explicit assumed interrupt effects |
| KSZ8563 write registers, 8/16/32 bits; read register, 8 bits | 4 | 70/78/94/71 body properties; 21/23/27/24 WP goals | Explicit assumed SPI effects |
| `at32f4xxEthReadPhyReg`, `stm32f4xxEthReadPhyReg` | 2 | 31 body properties and 21 WP goals each | Actual driver bodies with explicit MMIO effects |

Every reported body property and selected harness call precondition is Valid in
these accepted replays. Independent attempts are incomplete. Callee models,
unsupported-check diagnostics and reached branches were reviewed separately from
goal totals. The local string model remains the user-requested
`local-no-non-escaping` model. Qed, Alt-Ergo, Z3 and CVC5 are configured; actual
prover outcomes are recorded per goal. Standard libc contracts remain trusted.

These are source-bound results in the documented feature configuration and
`x86_64` analysis ABI, not a proof of every heap, board, architecture or application.
The queue contains 309 reviewed entries: 116 ordinary independent/context,
13 ordinary context-only, 11 conditional independent/context and 169 conditional
context-only. Historical cumulative totals and their source versions are not
silently recertified by this batch.

## Production socket and parser contracts

`socketBind` now has branch-guarded validity and initialization requirements,
precise write effects, and initialized-output guarantees on success. Its contract
permits exact self-copy as well as a disjoint source. The context exercises null
arguments, socket types 0..6, all 16-bit ports, arbitrary initialized address
representations, and both self-copy and disjoint inputs. Other storage layouts and
type values remain outside that context. Executable socket code is unchanged.

The MAC/EUI-64 parsers now have string/output validity and separation requirements,
bounded write frames, initialized-output postconditions, loop variants, initialized
prefix invariants, and intermediate character/byte assertions. Their contexts use
40 initialized input bytes with arbitrary contents and a final NUL, separate
initially uninitialized outputs, and retain valid, invalid and empty input paths.
Longer strings and aliases are excluded from these particular contexts.

A key invariant is the explicit pointer relation:

```c
loop invariant str == \at(str,Pre) + (str - \at(str,Pre));
```

The exported Bytes obligations showed that an offset-difference bound alone did
not retain the pointer's original base. The additional relation, character-range
assertion and initialized-byte/prefix assertions close the two bounded-context
proofs without executable changes. Independent proofs remain incomplete.

`ipv6StringToAddr` receives the same original-input and pointer-origin reasoning,
plus numeric-index and initialized-word hints. The best replay leaves the assertion
`strlen(str) >= 2` after a successful `strncmp(str, "::", 2)` unresolved. Later
properties that depend on this assertion must not be counted as completely proved.
Trying separate character assertions and a longer Z3/CVC5-only attempt did not
close that dependency. The final primary replay has 104/105 WP goals Valid, with 89 Valid body properties,
one Unknown and 27 partially proved properties. It remains unproved.

## Concrete PHY bodies and explicit external effects

No concrete board `SpiDriver`, `ExtIntDriver` or `SmiDriver` descriptor was found
in the supplied source repositories. The callback index remains a candidate list,
not proof of all runtime assignments. The new interrupt and SPI models therefore
state their assumptions explicitly: named callbacks return normally, preserve
ordinary C storage and object lifetimes, and may write an abstract ghost device
state. SPI reads may return every byte. Software/DMA buffers, asynchronous ISR
writes, other globals and hardware protocol correctness are excluded.

All 144 interrupt wrappers were checked to contain exactly an optional call through
`extIntDriver`, with no other executable operation. Their contexts retain null and
non-null descriptors. Each member was replayed; pilot/family duplicates count once.
The source/header guards select the external model only in the corresponding
proof profile. A real backend with wider effects requires a wider verified contract.

For PHY access, the actual STM32F4 and AT32 read bodies are analyzed using pinned
SDK recipes. Mapping ordinary register storage alone made the busy-read path
non-returning: only the unsupported-opcode path returned. That experiment was
rejected. The final profiles instrument register reads/writes through
[mmio32.h](../models/mmio32.h) and its explicit Eva abstraction. Each read may return
any 32-bit value; writes affect only the addressed word. Both success and fallback
paths are reached, and the returned 16-bit data retains its full range.

The mapped interval is `0x40028000-0x40028017`, including the peripheral base needed
for pointer-provenance checks. This is an environment assumption. Busy-loop
termination is deliberately not claimed (`terminates \false`). No hardware
progress, DMA or interrupt interference is established.

The runner now parses all harness/model units before `-volatile`, then uses
`-then-last -set-project-as-default` so subsequent RTE, Eva, WP and save stages
use the transformed project. The explicit read-accessor separation requirement
and `-wp-alias-vars Frama_C_entropy_source` remove the remaining implicit
memory-model hypothesis. The model's write contract does not promise that a later
volatile read retains the value just written.

## Remaining SPI calls and a Frama-C reproducer

Four KSZ8563 leaves pass. The 16- and 32-bit reads still encounter missing-callee
warnings when their annotated callback results appear in shifts or compound
assignments. Bytes+raw does not repair this issue. The normalized form retains the
`calls` annotation on a sequence block while WP loses the target on its inner call.

The [dedicated reproducer](../bugs/wp-calls-normalization/README.md) contains two
failing cases, direct-call and explicit-temporary controls, and an English issue
draft. No issue was submitted. Introducing a matching-type temporary before the
arithmetic works in the small control, but that source workaround has **not** been
applied to the production functions merely to obtain a proof. These callers remain
unresolved despite their valid raw Eva RTE checks.

The investigation also found a real C defect, distinct from that tool obstruction:
23 expressions shift a returned byte left by 24 after promotion to signed `int`.
The [repair report](SPI_BYTE_SHIFT_FIX.md) documents the applied unsigned casts,
the actual-body UBSan reproducer, all 256 high-byte values, and successful native
compilation/Frama-C parsing of all 20 changed driver units.

## All 575 diagnostic attempts and bitfield comparison

The frozen diagnostic screen uses Qed only, with 5 seconds for Eva and 12 seconds
for each WP phase. It records 484 completed unresolved independent attempts,
82 independent wall timeouts and nine invalid-report outcomes. Eva completes 229
attempts, times out on 340, and has six entry/export failures. These small budgets
are triage limits, not evidence that more SMT time will solve the remaining code.

Combined diagnostic statuses are 224 unresolved, 248 unavailable, 98 tool errors,
four invalid reports and one raw context-success candidate (`tftpClientConnect`).
The latter has not received scope/caller review and is not accepted. The frozen
runner sometimes tried loading a partially serialized Eva state after timeout;
those downstream failures belong to the incomplete Eva attempt, not a newly
established Frama-C defect. The production runner now quarantines incomplete saves
as `eva-incomplete.sav` and refuses to use them for WP.

All 25 prior Bytes bitfield failures were retried with Typed+raw. Twenty-four export
goals, one times out, and **every completed comparison retains union soundness
warnings**. None is accepted as soundly proved. The existing Region/string-header
issue remains relevant; changing the model merely to remove an abort is insufficient.
Keep access-specific hypotheses or isolate a representation whose model is sound.

The remaining callback families overlap: 70 SPI, 55 switch-driver, 52 PHY-driver,
27 application callbacks, 25 NIC-driver and 13 protocol-table cases. Two other
callback expressions were not exported in the original logs. Their next step
is actual backend/callee-effect closure, followed by driver-state invariants. Other
priorities are buffer validity/ownership and `netBufferAt`/`netBufferGetLength`
preconditions, parser cursor/initialized-prefix invariants, and the unresolved
union/bitfield model cases. The diagnostic index keeps each function's warnings,
properties, evidence directory and suggested next action.

## Replay

From the project root, choose fresh output directories:

```sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual \
  --selection-file proof/frama-c/codebase/shared-blockers-r2-irq-selection.json \
  --target-overrides proof/frama-c/codebase/shared-blockers-r2-irq-targets.json \
  --out proof/frama-c/codebase/out-irq-replay \
  --jobs 4 --prover-jobs 1 --timeout 1 --wall-timeout 12 \
  --eva-timeout 30 --context-wp-timeout 25 \
  --contract-interfaces --context-after-proved --continue-on-model-warnings

python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual \
  --selection-file proof/frama-c/codebase/shared-blockers-r2-final-selection.json \
  --target-overrides proof/frama-c/codebase/shared-blockers-r2-pilots-targets.json \
  --out proof/frama-c/codebase/out-shared-pilots-replay \
  --jobs 3 --prover-jobs 1 --timeout 2 --wall-timeout 35 \
  --eva-timeout 60 --context-wp-timeout 45 \
  --contract-interfaces --context-after-proved --continue-on-model-warnings \
  --sdk-root proof/frama-c/codebase/out-eva-first-sdk-cache \
  --sdk-manifest proof/frama-c/codebase/shared-blockers-r2-mmio-sdk.json
```

The accepted parser replays use `shared-blockers-r2-parser-selection.json` and
`--target-overrides proof/frama-c/codebase/shared-blockers-r2-parsers-targets.json`, one
worker, two prover processes, `--timeout 3 --wall-timeout 35 --eva-timeout 60
--context-wp-timeout 60`, and the same three contract/context/warning flags.
The IPv6 diagnostic uses `shared-blockers-r2-ipv6-selection.json` and
`--target-overrides proof/frama-c/codebase/shared-blockers-r2-ipv6-targets.json`
with those options. Overrides reproduce analysis settings without automatically
granting reviewed status; positive outcomes still need the documented review.
New runs use current inputs; historical records keep their original hashes.

Open saved Eva+WP attempts, preserving their settings and output artifacts:

```sh
python3 proof/frama-c/gui.py proof/frama-c/codebase/out-shared-blockers-r2/final-pilots/core__socket.c/socketBind/eva/socketBind/combined/command.txt
python3 proof/frama-c/gui.py proof/frama-c/codebase/out-shared-blockers-r2/parsers-final/core__ethernet.c/macStringToAddr/eva/macStringToAddr/combined/command.txt
python3 proof/frama-c/gui.py proof/frama-c/codebase/out-shared-blockers-r2/irq-final/drivers__phy__adin1100_driver.c/adin1100EnableIrq/eva/adin1100EnableIrq/combined/command.txt
python3 proof/frama-c/gui.py proof/frama-c/codebase/out-shared-blockers-r2/final-pilots/drivers__mac__at32f4xx_eth_driver.c/at32f4xxEthReadPhyReg/eva/at32f4xxEthReadPhyReg/combined/command.txt
python3 proof/frama-c/gui.py proof/frama-c/codebase/out-shared-blockers-r2/final-pilots/drivers__switch__ksz8563_driver.c/ksz8563ReadSwitchReg16/eva/ksz8563ReadSwitchReg16/combined/command.txt
python3 proof/frama-c/gui.py proof/frama-c/codebase/out-shared-blockers-r2/ipv6-final/ipv6__ipv6.c/ipv6StringToAddr/eva/ipv6StringToAddr/combined/command.txt
```

Replace `macStringToAddr` with `eui64StringToAddr` for its accepted context.
For independent WP use the outer function directory's `command.txt`. For Eva
regeneration use `eva/FUNCTION/command.txt`; the combined form loads its saved
state and reruns WP. Raw output directories are ignored by Git.

## Annotation and tooling validation

The [annotation count record](shared-blockers-r2-annotation-counts.json) counts net
changes in 166 production C/header files against this follow-up's before snapshots.
It includes declaration/definition copies and both guarded branches, and excludes
proof models, contexts and explanatory comments: 944 requirements, six guarantees,
308 function frames, 304 termination clauses, 304 exit clauses, 194 `calls`,
209 assertions, 20 loop invariants, four loop frames and two loop variants.
There are 200 additional block-annotation comments and 13 line annotations.
Many assertions are `assert \true` placeholders in inactive model branches; these
counts are not a measure of proved properties or unique semantic assumptions.

The 26 policy, 19 baseline, seven checkpoint and eight codebase tests pass.
The production-token check passes against the pinned approved repairs. The new
MMIO demonstration in LEANin has a reachable arbitrary return, six valid call
preconditions and no Eva alarms. LEANin also documents incomplete-state rejection,
conditional family accounting, integer promotion, MMIO effects/project sequencing,
and the limits of Typed+raw on unions.
