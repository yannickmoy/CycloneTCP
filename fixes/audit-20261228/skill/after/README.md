# LEANin - Low-Effort Auto-active Neuro-symbolic verification

**A skill for proving absence of runtime error in C code.**

<a href="assets/leanin-portrait.png"><img src="assets/leanin-portrait.png" alt="LEANin portrait built from code and logic symbols over colored face contours." width="480"></a>

LEANin is a workflow and agent skill for using language models to help prove
**RTE: absence of runtime errors** in C programs with Frama-C. The model proposes
ACSL contracts and proof hints; Frama-C, Eva, WP and external provers check the
result. A successful answer includes replayable evidence, not just annotated code.

Experiments on an embedded networking stack suggest useful starting points:
address classifiers, bounded table searches, cache lookups and configuration
helpers. Missing readable-memory or initialization requirements often explain
failed callee preconditions. Bounds, loop frames and decreasing variants can close
array-access, arithmetic and termination goals. Intermediate assertions can help
solvers instantiate quantified requirements. More difficult cases involve buffer
ownership, linked structures, callbacks, library models and undocumented aliasing.
Explicit output dependencies and initialized Eva calling contexts can unlock
further caller proofs. Field-specific initialization avoids accidentally requiring
initialized structure padding. Independent WP and context-specific Eva+WP successes
are reported separately; no fixed success rate or whole-program guarantee is claimed.

The default goal is annotation-only work. Keep executable C unchanged. When a real
runtime defect is found, document a reproducer and proposed fix; apply a code change
only within the user's authorization. Do not hide a defect with an artificial
precondition or claim that all callers satisfy a newly added requirement.

## Use the skill

Read [SKILL.md](SKILL.md), or install this directory as a skill:

```sh
mkdir -p ~/.codex/skills
ln -s /absolute/path/to/LEANin ~/.codex/skills/leanin
```

Then ask Codex, for example:

> Use $leanin to prove runtime safety and termination of the table-search utilities
> in this C project. Keep executable code unchanged and give me GUI replay commands.

For another harness, load `SKILL.md` as task instructions and make this directory
available so its relative script/reference links resolve. Installation is optional:
explicitly naming the local `SKILL.md` also works. The skill does not change harness
approval settings or authorize publishing, installing packages, or contacting others.

## Quick demonstration

Prerequisites: Python 3, Frama-C with Eva/WP/RTE, Why3, and available provers.
[Setup and replay](references/setup.md) describes Alt-Ergo, Z3 and CVC5 detection.
From this directory:

```sh
python3 scripts/run_example.py --out out-user-demo
python3 scripts/check_wp.py out-user-demo/wp.json out-user-demo/wp.log --functions find_byte
python3 scripts/gui.py out-user-demo/wp-command.json
python3 -m unittest discover -s tests
```

The example first runs Eva, then starts independent WP from source. It detects external provers in a run-local Why3 configuration and uses Qed,
Alt-Ergo, Z3 and CVC5. Put the installed executables on PATH first.
`--provers qed` runs a partial baseline without external provers; some goals are
expected to remain unproved. Use `--why3-config FILE` to reuse an approved configuration.
Every invocation uses a fresh output directory; raw artifacts are ignored by Git.

## Included materials

- [SKILL.md](SKILL.md): the agent workflow and reporting rules.
- [Per-function investigation](references/function-workflow.md): ordered steps
  from the first Eva obstruction to a reviewed, replayable result.
- [Frama-C GUI replay](references/gui-replay.md): open attempted Eva+WP proofs with
  the recorded settings and investigate individual goals.
- [Setup and replay](references/setup.md): prover setup, independent versus combined
  analyses, configurations, reproducibility and GUI operation.
- [Broad retries and evidence review](references/broad-retries.md): background
  environments, validated checkpoints, interruption recovery and cumulative accounting.
- [Parallel investigations](references/parallel-investigations.md): autonomous local
  work, reserved targets and asynchronous coordinator integration.
- [Code findings](references/code-findings.md): reconcile defects and repair candidates
  with a dedicated index using the [finding template](templates/code-finding.md).
- [Contracts and troubleshooting](references/contracts.md): patterns and failure modes.
- [Recursive predicates](references/recursive-predicates.md): inductive reachability,
  pool membership and bounded cyclic traversals, with a [runnable example](examples/parent_chain.c).
- [Memory models](references/memory-models.md): union/byte accesses, selective
  aliasing, model comparisons and allocation-sensitive predicates.
- [Dependency contracts](references/dependencies.md): body-derived frames, null-safe
  behaviors, explicit `\from`, conditional outputs, pointer-offset controls,
  assumed callbacks and targeted retries.
- [Hardware effects](references/hardware-effects.md): concrete and assumed callbacks,
  SPI integer promotions, MMIO reads/writes and Volatile project sequencing.
- [Initialization](references/initialization.md): pointer versus pointee checks,
  padding, reusable predicates and intermediate assertions, with a
  [byte-to-word bridge example](examples/byte_word_initialization.c).
- [Eva contexts](references/eva-contexts.md): generated versus constructed contexts,
  reachability and coverage, with two small [example probes](examples/).
- [String model](references/string-model.md): explicitly scoped model adaptation.
- [Trust and regression checks](references/trust-and-regressions.md): helper-lemma
  closure, smoke/negative controls and audited interactive proofs.
- [Source notes](references/source-notes.md): versioned Frama-C manual references
  and lessons from the external `kernel-formal` experiment.
- `scripts/check_wp.py`: validate a nonempty, complete WP report and separate entry
  requirements from body/callee obligations in a Frama-C property CSV.
- `scripts/manifest.py`: snapshot and verify explicitly selected input roots.
- [scripts/generate_length_cases.py](scripts/generate_length_cases.py): generate
  bounded constant-length Eva calls to investigate dependency precision.
- `scripts/string_model.py`: a narrow, fingerprinted local-model transformation.
- `scripts/run_example.py`, `scripts/gui.py`: executable proof and GUI demonstrations.
- `templates/`: proof-plan and result-report templates.

These helpers are a starting kit, not an automatic whole-project proof certificate.
They do not invent build profiles, prove contract consistency, establish caller
coverage, or check every C semantic hazard merely because a goal counter is green.

The toolkit and example were written for this project; no networking-stack sources
or Frama-C library files are redistributed. Generated library models retain their
upstream license notices. The toolkit is licensed under [Apache-2.0](LICENSE).
