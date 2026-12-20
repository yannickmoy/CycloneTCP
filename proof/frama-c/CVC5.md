# CVC5 in the proof and GUI runs

For the subsequent full-codebase replay and new assertions, see
[REPLAY_ASSERTIONS.md](codebase/REPLAY_ASSERTIONS.md). The integration results
below retain their original source hashes.

The HTTP, TCP, core and codebase WP runners now select:

```text
-wp-prover tip,alt-ergo,z3,cvc5
```

The shared `SMT` and `CoreSMT` strategies also try CVC5 after Alt-Ergo and Z3:

```c
\prover("alt-ergo", "z3", "cvc5", 5)
```

This applies to tactic-generated subgoals as well as direct SMT attempts. The
strategy list provides the ordered fallback. Top-level WP prover calls may run
in parallel, so the complete run is not a strict serial three-prover schedule.
The HTTP parser's existing extended-time retry also includes CVC5 alongside Z3.
No C implementation or contract changes are involved, and acceptance still
requires every goal and the existing diagnostic checks to pass.

## Installed version and replay prerequisites

This workspace uses **CVC5 1.2.1**, explicitly supported by the installed Why3
1.8.2 detection rules. It is installed only under `../.proof-tools`, with its
executable available through `../.proof-tools/bin/cvc5`. It is not part of the
repository patch. The runners and GUI launcher already prepend that directory
to PATH. Every fresh run generates its own Why3 configuration; the user's global
Why3 configuration is unchanged.

For a fresh Linux x86_64 workspace, from CycloneTCP:

```sh
mkdir -p ../.proof-tools/bin
curl -fL https://github.com/cvc5/cvc5/releases/download/cvc5-1.2.1/cvc5-Linux-x86_64-static.zip \
  -o ../.proof-tools/cvc5-1.2.1.zip
echo '6d44abc233980a14d72cc5809287d27c3335b1d6ee863381d0b5ffcbd0d8de56  ../.proof-tools/cvc5-1.2.1.zip' | sha256sum -c -
unzip ../.proof-tools/cvc5-1.2.1.zip -d ../.proof-tools/cvc5-1.2.1
chmod +x ../.proof-tools/cvc5-1.2.1/cvc5-Linux-x86_64-static/bin/cvc5
ln -s ../cvc5-1.2.1/cvc5-Linux-x86_64-static/bin/cvc5 ../.proof-tools/bin/cvc5
../.proof-tools/bin/cvc5 --version
```

The checksum pins the downloaded release archive. The binary and its licenses
come from the [official CVC5 release](https://github.com/cvc5/cvc5/releases/tag/cvc5-1.2.1).
On other platforms, install a compatible CVC5 executable on PATH.

## Regenerate GUI commands with CVC5

The eight-target CVC5 replay has been prepared locally. To reopen the signed-overflow
goal with the new prover selection now:

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-inspect-ip8-cvc5/ipv6__ipv6_misc.c/ipv6GetCommonPrefixLength/command.txt
```

An old `command.txt` retains its old prover list and Why3 configuration. Regenerate
it with the updated runner, rather than editing historical proof evidence.
For the signed-overflow investigation alone:

```sh
python3 proof/frama-c/codebase/verify_codebase.py \
  --dirs ipv6 --functions ipv6GetCommonPrefixLength \
  --out proof/frama-c/codebase/out-inspect-overflow-cvc5 --jobs 1
```

Then, even if the runner returns 1 for an unresolved proof:

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-inspect-overflow-cvc5/ipv6__ipv6_misc.c/ipv6GetCommonPrefixLength/command.txt
```

The eight investigation targets can be prepared together using the preparation
command in [GUI_UNPROVED.md](codebase/GUI_UNPROVED.md), selecting a fresh output
directory such as `out-inspect-ip8-cvc5`. Use that same directory in the GUI paths.
Enable CVC5 under **WP → Provers Configuration → Automatic Provers** if its GUI
entry is inactive. The existing per-prover memory limit and timeout still apply.

Historical proof records retain their original solver selection and input hashes.
Adding a prover does not retroactively change those results or establish a
whole-codebase proof.

## Validation

The eight-target replay finishes with two proved and six unproved functions, using
one concurrent translation-unit job and otherwise unchanged proof budgets.
[cvc5-results.json](cvc5-results.json) records the inputs, results, solver version,
report hashes and installation provenance separately from older evidence.

All 82 infrastructure tests pass. Selected HTTP (`httpCompareParamName`), TCP
(`tcpComputeWindowScaleFactor`) and core (`socketGetSoTypeOption`) proofs pass
with the updated runner configuration. The GUI launch check confirms both the
CVC5 selection and a Why3 configuration containing CVC5.

A separate diagnostic run of `ipv6GetCommonPrefixLength` with only CVC5, and the
strategy engine disabled, confirms the solver is actually invoked: CVC5 proves
11 obligations in addition to the 72 discharged by Qed. The signed-overflow goal
still times out at the unchanged five-second limit; it is not promoted to proved.
That diagnostic keeps the same generated verification conditions and is separate
from the normal combined-prover replay.
