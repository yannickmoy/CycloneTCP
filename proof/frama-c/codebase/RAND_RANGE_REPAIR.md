# Full-width range: runtime repair and proof

`netGenerateRandRange(context, 0, UINT32_MAX)` previously computed a zero divisor:
the inclusive interval width `max - min + 1` wrapped to zero in `uint32_t`.
The production implementation now handles this interval directly by returning
one generated word. Other intervals retain the existing formula; `max <= min`
still returns `min` without accessing the context. No precondition excludes the
full-width interval.

The original UBSan failure was reproduced immediately before applying the fix.
The repaired code passes 57 boundary/default cases under UBSan, including the
full range, singleton and reversed bounds, the top two unsigned values, the
signed boundary, and null-context default cases. A 64-bit reference width checks
the returned interval value without reproducing the overflowing computation.
These are functional/runtime checks, with no claim about output distribution
or generator security.

## Verification

Contracts now describe the three helpers' actual state-array writes, input
dependencies and initialization requirements, initialized state outputs, and
termination. The range helper's context requirements apply only when `max > min`.
The two fixed-count loops have frames, initialization invariants and variants.
Conflicting header defaults were aligned with the definition contracts: Frama-C
had warned that it kept the first `terminates \false`, masking the stronger
termination clause. The runner exports the complete definition contracts after
the cyclic header types are complete.

| Function | Final independent WP | Final Eva+WP |
| --- | --- | --- |
| `netGenerateRand` | 31/31 local modular goals | 18 Valid properties; 15/15 WP goals |
| `netGenerateRandRange` | 122/122 local goals, with generator inlined | 38 Valid properties; 75/75 WP goals |
| `netGenerateRandBit` | 45-second wall timeout | 87 Valid properties; 25/25 WP goals |

The caller results remain conditional independently on the bit generator's
contract; its independent proof is not complete. All three reached bodies pass
in the recorded constructed Eva context: one concrete context object with
arbitrary initialized 36 state bytes and entropy word, arbitrary unsigned bounds,
and null-context calls guarded by `max <= min`. Other fields/globals start in
their C initial state. Wrapper preconditions are recorded separately; the null
call's three conditional entry checks remain Unknown in Eva. They are not target
body failures. No cumulative codebase totals are updated here.

The first range-helper run was 48/49 independently: direct assignment of a callee
result left the return variable's initialization unconstrained. A standalone
[Frama-C reproducer](../bugs/wp-return-initialization/README.md) shows the same
problem for a function returning `7`. Analysis-time inlining of the real
`netGenerateRand` body resolves it. This changes the proof boundary, not the C
implementation. Eva+WP also resolves the standalone example and the original
modular range-helper attempt.

The final run passed input/evidence integrity and native-token/profile checks
against the explicitly extended approved baseline. The executable patch is
[rand-range-fix.patch](rand-range-fix.patch), pinned by digest in
`approved_baseline.py`. The complete annotation/profile/regression delta is
[rand-range-repair.patch](rand-range-repair.patch), relative to the campaign's
initial snapshot. [rand-range-repair-results.json](rand-range-repair-results.json)
records both proof runs, the original and repaired UBSan outcomes and hashes.

The revised Eva-first broad snapshot includes this repair. The initial partial
snapshot, which analyzed the pre-repair implementation, is retained separately.
This focused follow-up remains source-bound evidence; caller closure still needs
review in the broad investigation queue.

## Replay

From the repository root:

```sh
export PATH="$PWD/../.proof-tools/bin:$HOME/.opam/default/bin:$PATH"
python3 proof/frama-c/codebase/verify_codebase.py \
  --all-codebase --individual \
  --selection-file proof/frama-c/codebase/rand-range-repair-selection.json \
  --out proof/frama-c/codebase/out-rand-range-human \
  --eva-gate-wp --context-after-proved --contract-interfaces \
  --jobs 1 --prover-jobs 1 --wall-timeout 45 --diagnostic-wall-timeout 30 \
  --timeout 3 --eva-timeout 45 --context-wp-timeout 60
```

Open the retained combined proof:

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-rand-range-repair/final/core__net_misc.c/netGenerateRandRange/eva/netGenerateRandRange/combined/command.txt
```

The native regression source is [test_rand_range_fix.c](test_rand_range_fix.c).
Compile it with the project's include paths and section garbage collection:

```sh
mkdir -p proof/frama-c/codebase/out-rand-range-native
gcc -std=c11 -g -O1 -fsanitize=undefined -fno-sanitize-recover=all \
  -ffunction-sections -fdata-sections -U__linux__ -U__FreeBSD__ \
  -I../Common -I. -Iproof/frama-c/codebase/config -Iproof/frama-c/config \
  -Iconfig -I../CycloneCRYPTO -I../CycloneCRYPTO/config \
  -I../CycloneSSL -I../CycloneSSL/config \
  proof/frama-c/codebase/test_rand_range_fix.c -Wl,--gc-sections \
  -o proof/frama-c/codebase/out-rand-range-native/regression
proof/frama-c/codebase/out-rand-range-native/regression
```
