# ipv6CompPrefix: shift assertions complete the local-model proof

**77/77 WP goals are proved**, including all six previously unresolved shift and
signed-overflow goals, all 34 RTE subgoals and all 20 subgoals generated for the
new intermediate assertions. The replay runner returns zero with `status: proved`
for `ipv6CompPrefix`. This result uses the explicitly selected
[local string model](../models/string-no-non-escaping/README.md).

Ten assertions were added before the mask calculation in `ipv6/ipv6_misc.c`:

- `prefix_shift_count` establishes `1 <= m <= 7`.
- Seven `prefix_shift_case_*` assertions give the exact values of `1 << m` and
  `((1 << m) - 1) << (8 - m)` for each possible shift count.
- `prefix_power_bounds` and `prefix_mask_bounds` expose the resulting bounds
  `2..128` and `0..254` to the remaining arithmetic obligations.

The assertions are proved obligations, not assumptions or axioms. The function's
entry preconditions, executable C and library model are unchanged from the
preceding local-model run. Native preprocessing matches the approved executable
baseline byte for byte. The preceding [51/57 result](LOCAL_STRING_PREFIX.md) and
its evidence remain available; the additional 20 goals account for the increase
from 57 to 77.

## Replay and GUI

From CycloneTCP with the existing pinned Common/prover setup:

```sh
python3 proof/frama-c/codebase/verify_codebase.py \
  --dirs ipv6 --functions ipv6CompPrefix \
  --string-model local-no-non-escaping \
  --out proof/frama-c/codebase/out-local-string-prefix-assertions \
  --jobs 1 --timeout 5 --wall-timeout 300
```

Use a fresh output directory for another run. Open the saved proof settings:

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-local-string-prefix-assertions/ipv6__ipv6_misc.c/ipv6CompPrefix/command.txt
```

The new assertions begin at line 1293; the mask calculation is now line 1319.
The launcher preserves the local library model, feature configuration and prover
portfolio, and redirects GUI outputs to a separate directory. Add `--print` to
prepare the launch without opening a window.

## Evidence and scope

[local-string-prefix-assertions-results.json](local-string-prefix-assertions-results.json)
records the result, solver counts, assertion goals, the six formerly failing
goals, source/model hashes and native equivalence. Detailed commands, logs and
reports are regenerated under the ignored output directory.

This is a direct WP proof under the existing function preconditions, the documented
IPv4/IPv6 feature configuration, x86_64/Bytes memory model and modified library
specification. It does not import Eva results or rely on a generated entry context.
The standard library's removed `non_escaping` requirements are not part of this
proof. Standard-model codebase counts remain unchanged.

There are no blocking model warnings. The pre-existing Frama-C messages about
unsupported alignment/function-pointer RTE guards and default termination/exit
clauses for bodyless `memcmp` remain; this result retains the runner's documented
RTE and external-library assumptions.
