# Unresolved-function replay with the local string model and Eva before WP

The HTTP, TCP, core and codebase proof runners now default to
`--string-model local-no-non-escaping --eva-before-wp`. Historical settings remain
available with `--string-model standard --no-eva-before-wp`. Historical command
files and dedicated diagnostic controls are preserved, not silently rewritten.

The rerun selects every inventory ID without a full-contract proof: **6,394 of
6,613 definitions**. The baseline carries forward **219 full-contract proofs**.
The three older TCP Eva harness results are included in the rerun because they
did not establish full function contracts. The completed local-model
`ipv6CompPrefix` proof is included among the 219 carried proofs.

## Two separate proof scopes

Each selected function present in a successfully compiled profile is attempted
individually when its definition is unambiguous:

1. Eva analyzes a generated entry wrapper that includes the real translation unit
   and calls the selected function with the same parameter types. An immediately
   preceding function contract is copied verbatim when available. RTE annotations
   are generated before Eva, and redundant-assertion removal is disabled.
2. A fresh WP process independently checks the function under its contract. It
   does not import Eva statuses, assumptions or a saved entry context. Only this
   result can reduce the full-contract unresolved count.
3. If the full-contract proof is incomplete and Eva produced a saved project,
   another WP process loads that project. Its successes are reported separately
   as `context_proved`, never as full-contract certificates.

The generated contexts use `-lib-entry -eva-precision 4`, pointer context depth 1
and width 1. These bounded, type-generated object graphs restrict pointer
aliasing/provenance and nested structures. They do not enumerate all states allowed
by the contracts. Context acceptance requires reachable target analysis, nonempty
target properties all marked Valid, every scheduled WP goal proved, and no blocking
model warnings. Dead/Unreachable properties are not accepted as proofs. The combined pass uses
Qed, Alt-Ergo, Z3 and CVC5 directly: the saved Eva project does not restore the
named WP strategy registry. The independent pass retains its usual strategies.

This is a bounded assessment of complete proofs, not a comparison of the number
of individual goals discharged. A function can benefit from Eva or the local model
and still remain unresolved because another obligation or prerequisite is missing.

All ordinary acceptance checks remain active: complete schedules, matching function
IDs, RTE coverage, model warnings, native equivalence and source hashes. A successful
unreviewed target remains `unreviewed_target`, even if its reported goals are valid.
Unknown callees, compilation failures, configuration exclusions, timeouts and invalid
reports remain unresolved. Repeated definitions retain separate inventory IDs.

## Replay

From CycloneTCP:

```sh
python3 proof/frama-c/codebase/rerun_unresolved.py \
  --out proof/frama-c/codebase/out-eva-local-replay
```

The output directory must be new. `manifest.json` records the baseline, exact
selection and frozen inputs. The IP and core phases each use one worker; after
those finish, the remaining directories use two workers. Compilation prerequisites
are checked per translation unit before attempting its selected functions.

This assessment uses five seconds per Eva context, thirty seconds per reviewed WP
function, eight seconds per unreviewed codebase WP attempt, and eight seconds per
additional context WP attempt. Combined attempts also stop early on categorical
blocking diagnostics. Core uses its thirty-second function budget. All WP attempts stop early on
categorical model/specification blockers, which the acceptance gate rejects. Top-level SMT
timeout is five seconds and one prover process runs per Frama-C instance. Processes
and their descendants inherit a 1,536 MiB address-space limit. These finite budgets
bound the assessment; a timeout is not evidence that a property is false.

Each phase retains its command, log, summary and per-function reports. The final
`assessment.json` reconciles every selected ID, separates newly proved contracts
from additional generated-context successes, and records the number still not fully
proved. Rebuild that assessment from completed phase outputs with:

```sh
python3 proof/frama-c/codebase/rerun_unresolved.py \
  --out proof/frama-c/codebase/out-eva-local-unresolved-complete --aggregate-only
```

For an individual investigation, the ordinary `command.txt` opens the independent
WP proof. Its `eva/.../command.txt` opens the generated Eva entry; the
`eva/.../combined/command.txt`, when present, loads Eva's saved results into WP.
Pass the chosen file to `python3 proof/frama-c/gui.py`; the launcher isolates GUI
outputs from batch evidence. Core uses `FUNCTION/eva/` rather than the codebase
runner's `UNIT/FUNCTION/eva/FUNCTION/` layout.

Previously recorded proofs retain their documented profiles and library assumptions.
Neither the combined counts nor this rerun establish a composed whole-stack proof,
all feature configurations, hardware/RTOS behavior, or unsupported RTE categories.

Completed attempts from the paused `out-eva-local-unresolved-final` run were retained
with `--resume-from proof/frama-c/codebase/out-eva-local-unresolved-final` when enabling
early termination for categorical blockers on all WP attempts. The analysis commands,
model and solver budgets are unchanged. The final manifest records the reused result
files and their hashes; interrupted attempts without results are rerun. The fresh
command above can reproduce the entire selection without relying on the paused run.

## Completed assessment

The source-bound [result record](eva-local-results.json) accounts for every one of
the 6,613 inventory definitions. The 219 previously established full-contract
proofs were carried forward under their recorded profiles; this run retried the
other 6,394 definitions.

| Scope | Carried full-contract proofs | Retried | New full-contract proofs | Additional generated-context successes |
| --- | ---: | ---: | ---: | ---: |
| IPv4/IPv6 | 79 | 203 | 0 | 0 |
| core | 135 | 260 | 0 | 0 |
| Other directories | 5 | 5,931 | 0 | 0 |

**6,394 functions remain without a full-contract proof.**
There are **0 additional complete generated-context Eva/WP proofs**
in this retry set. These are counts of complete accepted results under the stated
profiles and budgets, not evidence that the remaining properties are false.

| Independent attempt outcome | Functions |
| --- | ---: |
| `blocked` | 2,231 |
| `configuration_excluded` | 8 |
| `invalid_report` | 386 |
| `native_compile_error` | 2,953 |
| `tool_error` | 1 |
| `unproved` | 28 |
| `wall_timeout` | 787 |

`blocked` means the acceptance gate detected a model/dependency warning.
`native_compile_error` means the translation unit failed its compilation
prerequisites, so its functions did not reach Eva/WP. `wall_timeout` means the
independent WP process exhausted its wall-clock budget. `invalid_report` includes
missing schedules, empty reports and missing target/RTE coverage. These categories
remain unresolved rather than being silently counted as proofs.

Three previously established specialized TCP harness results still discharge
all 125 RTE properties under the local model: `tcpGetOption`, `tcpAddOption` and
`tcpUpdateSackBlocks`. They remain **Eva-only runtime results in those harness
contexts**, with frame and termination obligations excluded. Extra Typed-model
WP attempts on those saved harness projects were blocked by unsupported `\aligned`
for the first two functions and timed out for the third. They are neither new
generated-context successes nor full-contract proofs. This distinction explains
why the full-contract baseline is 219 rather than the earlier total of 222
conditional results.

As a positive control, the already-proved `ipv6CompPrefix` still closes all
77 independent WP goals with the local model and also completes a separate
generated-context Eva/WP run. Since it was already proved, it does not reduce
the unresolved count. A supplemental replay of `httpEncodeHexString` in the
original HTTP profile was rejected for `Memory model hypotheses`; its output
separation assumptions still need resolution.

Integrity checks confirmed that all 968 production C/header files, the Git
HEAD and index, the frozen proof inputs and the reused completed results remained
unchanged throughout the assessment. All generated profiles and the exact local string
model were checked. Raw logs, commands, sessions and snapshots stay in ignored
`out*` directories; `eva-local-results.json` is the curated, versionable result.

The batch reached individual analysis for 3,433 functions. Eva completed for
3,227, timed out for 46, failed for 159, and could not construct one entry wrapper.
The 2,953 compilation failures and eight configuration exclusions did not reach
individual analysis. Missing callee specifications, unsupported memory-model
features and unresolved frame specifications remain frequent blockers.

## Final replay checks

After freezing and checking the assessment, the runners were hardened to discard
old Eva snapshots and combined reports before a new attempt, and to honor
`--no-eva-before-wp` even if an old snapshot exists. HTTP/TCP convenience runners
now retain their additional context attempt when independent WP exits early.
Resumption now requires identical proof inputs and settings and preserves earlier
resumed evidence across multiple resumptions. Fresh-run analysis arguments,
contracts, models and solver budgets are unchanged by this cleanup.

The result record preserves the assessment-time hashes separately from the final
runner hashes, with an exact infrastructure-only diff in
`post_assessment_runner_update`. All 95 infrastructure tests passed, including
regressions for stale evidence and mismatched resume settings. A fresh final-runner
control proves `ipv6CompPrefix` independently (77 goals) and in its generated
Eva/WP context; it remains an already-counted function, not an additional success.
The final control is under `out-eva-local-final-control`.

The larger raw-evidence checksum index is retained in the ignored assessment
output directory, and its own hash is recorded in the curated JSON. Adding
`proof/frama-c` stages the curated result and replay infrastructure, not raw logs,
sessions or snapshots. The assessment's historical resumed command predates the
stricter resume-input check; use the fresh replay command above for the final
runner rather than resuming those older outputs.
