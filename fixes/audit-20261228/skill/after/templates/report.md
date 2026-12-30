# Proof results

State selected/parsed/excluded counts, independent successes and additional
context-only successes separately. Give source revision, configuration, input/model
hashes, tool versions, limits and command paths. Identify all changed executable C.

| Function | Independent WP | Eva/context result | Remaining goals/reason | Replay |
|---|---|---|---|---|

For each incomplete function, distinguish parser/dependency failure, missing contract,
unsupported/skipped check, unproved assertion, timeout/OOM and suspected real defect.
Preserve exact goal identifiers and relevant diagnostics. Report entry/caller requires
separately from callee requirements inside the function. List newly assumed contracts,
implicit memory-model hypotheses, rejected interpretations and excluded configurations.

Include nonempty scheduled-goal counts, complete reports, RTE coverage review,
reachability/vacuity review, stable-input verification and native baseline comparison.
A raw WP goal percentage is not a whole-program certificate.

Give one CLI replay and GUI command per investigated target, identifying source versus
saved-Eva-state replay. Document proposed code fixes separately from annotation changes.

Reconcile code findings with the dedicated directory: list stable IDs/links for
confirmed defects and qualified candidates, link existing records for duplicates,
and distinguish applied repairs from unresolved proposals. State the audit cutoff
and any missing worker submissions. See [code findings](../references/code-findings.md).

## Evidence and coverage details

- Source-bound result identifier and predecessor; functions actually retried:
- Investigator self-review versus coordinator review; local handoff versus main integration:
- Callee contracts assumed versus independently verified; dependency closure:
- Explicit `assigns/from` verification and its Eva context (distinct from WP):
- Requested RTE categories, skipped categories and how each is covered:
- Eva context: generated/constructed/actual callers; entry function and globals;
  `-lib-entry`/`-no-lib-entry`; depth/width; capacities, scalar ranges,
  alias/provenance restrictions:
- Reachable success/error branches, dead/bottom properties, and any entry reduction:
- Raw Eva versus combined property tables; reached-callee Unknowns resolved by
  named separate proofs, with call-precondition and input-coverage checks:
- Intermediate assertions still unproved, even when later goals close:
- Model hypotheses not established (e.g. separation), with caller impact:
- Per-target memory model, modifiers, alias variables and unsuccessful model probes:
- Explicit external callback assumptions, rationale, pointer restrictions and
  Eva-only abstractions; conditional results kept outside ordinary successes:
- Independent and combined command paths, saved state and Why3 configuration:
- Annotation census: comments/files/lines and clauses by category; treatment of
  header/definition copies, conditional branches, `\from`, models and generated RTEs:

Do not sum successive snapshots as new proofs. Update latest diagnostics only for
retried functions, and keep historical accepted evidence separately sourced. An
inconclusive bounded replay does not erase an earlier source-bound proof or certify
it for changed sources. Explicitly invalidate earlier evidence if its assumptions or
acceptance were found unsound. A combined target proof can still be conditional on
unproved callees. A complete sweep can exit nonzero because proofs remain unresolved.

## Broad retry accounting, when applicable

- Selected / completed attempts; partial or final integrity-checked sweep:
- New-work denominator versus helper/regression/previously accepted controls:
- Startup-manifest and final-summary hashes; checkpoint/artifact validation:
- Actual worker tools/environment; run limits; runner exit and collector completion:
- Raw independent successes, raw combined successes and their overlap:
- Accepted new proofs, reproduced proofs, conditional candidates, earlier successes
  not reproduced, and invalidated historical evidence, each with its record/scope:
- Successes covering empty callbacks, constant-return or disabled-feature bodies
  versus substantive implementations; reviewed exceptions for zero-RTE functions:
- Updated per-function failure reasons, including formerly compile-only functions:
- Functional clusters and overlapping diagnostic signals, distinguished from
  established failure causes:
- Incremental patch baseline and fresh-checkout artifact regeneration instructions:

See [broad-retries.md](../references/broad-retries.md) for acceptance and merge rules.
