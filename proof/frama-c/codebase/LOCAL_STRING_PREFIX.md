# ipv6CompPrefix with a local string library model

The [follow-up with intermediate shift assertions](LOCAL_STRING_PREFIX_ASSERTIONS.md)
now proves 77/77 goals under this model. This page preserves the earlier 51/57
result; rerunning the current source includes the new assertions.

This replay selects the [local `string.h`](../models/string-no-non-escaping/README.md)
requested for this experiment: the `non_escaping` predicate and its four uses
are removed. All other library clauses are retained. The model change is explicit
in the proof command, each result, the translation-unit profile and the summary.
It does not edit the installed Frama-C library or change the default proof model.

Unlike the preceding Eva experiment, this run starts WP directly on the function
with its existing preconditions. It does not import Eva statuses or use a generated
entry context. Its conclusions remain conditional on the modified library model;
they do not discharge the requirements removed from the standard model.

## Result

**51 of 57 WP goals proved; the function remains unresolved.** Qed proved 32
goals and Alt-Ergo 2.4.3 proved 19. Z3 4.13.3 and CVC5 1.2.1 were included in
the portfolio. All four remaining `memcmp` preconditions (two validity and two
initialization requirements) were proved by Alt-Ergo. The `non_escaping` goals
and unsupported-predicate warning are absent.

The six unresolved goals are three checks, each split across two paths, at
`ipv6/ipv6_misc.c:1293`:

| Goal suffix (both `part1` and `part2`) | Remaining requirement |
| --- | --- |
| `assert_rte_shift_3` | The left operand of the final shift is nonnegative |
| `assert_rte_signed_overflow` | `1 << m` fits in a signed `int` |
| `assert_rte_signed_overflow_3` | `((1 << m) - 1) << (8 - m)` fits in a signed `int` |

The full goal prefix is `bytes_ipv6CompPrefix_`. The log reports six timeouts;
the corresponding JSON verdicts are `unknown`, not counterexamples. There are
34 RTE subgoals in total, of which 28 are proved. No production annotations or
executable code were changed in this replay. Native preprocessing still matches
the approved baseline byte for byte.

The runner returns 1 for this incomplete result. The ordinary warning gate found
no blocking model warnings. Frama-C still emits its existing skipped-RTE-guard
messages for unsupported alignment/function-pointer checks and generates default
exit/termination clauses for the bodyless `memcmp` model. This run does not claim
coverage beyond the runner's existing RTE and library assumptions.

[local-string-prefix-results.json](local-string-prefix-results.json) preserves
the compact source/model-bound result. Earlier standard-model codebase counts
are unchanged. The preliminary 15-second-per-goal exploratory run reached its
120-second wall limit without a completed report; the recorded result above
comes from the completed replay below.

## Replay

From CycloneTCP, with the pinned Common checkout and existing prover setup:

```sh
python3 proof/frama-c/codebase/verify_codebase.py \
  --dirs ipv6 --functions ipv6CompPrefix \
  --string-model local-no-non-escaping \
  --out proof/frama-c/codebase/out-local-string-prefix \
  --jobs 1 --timeout 5 --wall-timeout 300
```

Choose a fresh `--out` directory for another run to preserve the recorded evidence.
The runner verifies that the local header contains exactly the requested removals
from the pinned Frama-C 33 model. Other included library headers remain the installed
ones. The feature profile, machine model (`x86_64`), WP memory model (`Bytes`),
RTE initialization checks and Alt-Ergo/Z3/CVC5 portfolio match the existing runner.

Open the corresponding proof in the GUI:

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-local-string-prefix/ipv6__ipv6_misc.c/ipv6CompPrefix/command.txt
```

The launcher preserves the local model include and writes new GUI artifacts to a
separate directory. Add `--print` to inspect the command without opening a window.

Logs, commands, solver reports and source hashes are in the chosen output directory,
which is ignored by Git. The local model, its removal-only diff and this documentation
are suitable for staging. Earlier standard-model and Eva results remain separate.
