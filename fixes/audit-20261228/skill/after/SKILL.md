---
name: leanin
description: Add and validate ACSL contracts for runtime safety and termination of C code with Frama-C Eva and WP, including reproducible proof runs, prover setup, GUI replay, and honest reporting of unresolved obligations.
---

# LEANin

Help the user produce a reviewable annotation patch and replayable Frama-C evidence.
Use LLM suggestions as candidates; accept only tool-validated claims under explicit
contracts and configurations. Preserve executable C unless the user authorizes fixes.

## Establish scope and evidence

Identify whether the requested property is runtime safety, termination, functional
correctness, or a combination. Keep reviewed requirements distinct from proof
hints. Record changes to accepted requirements and their caller impact; a stronger
precondition or weaker postcondition changes the theorem. Follow existing user
authorization rather than adding a new approval gate. For a research comparison,
retain an automatic baseline and distinguish specification work from proof effort.

1. Inspect project instructions, build configuration, dependencies and existing proof
   artifacts before inventing a harness. Inventory selected functions, including
   conditional definitions, and choose a documented feature-enabled configuration.
   Report branches excluded by preprocessing. Never silently disable a troublesome
   feature to obtain success. Match machine model, packing, compiler defines and RTOS.
2. Separate production files, contracts/model adaptations, replay tools, versioned
   reports and ignored raw outputs. Follow [setup.md](references/setup.md). Freeze
   inputs during a batch: hash sources, headers, dependencies, models, configuration
   and runner before and after; reject the run if they change. Store argv as JSON,
   exact tool versions, include paths, source revision and dirty-state information.
3. Run native syntax/preprocessing checks against the same approved baseline and
   feature profile. A token-level comparison must handle strings/comments correctly;
   don't remove arbitrary preprocessor blocks or rely on a regex-stripped diff.
   Parsing success is a prerequisite, not a proof.

For long sweeps, interrupted runs or cumulative status updates, read
[broad-retries.md](references/broad-retries.md). Establish the startup manifest
before attempts, validate resume against saved inputs and evidence, and check the
actual background worker's tool environment. A completed sweep can still contain
unresolved proofs; partial progress is not accepted evidence.

When parallel investigators are authorized, use
[parallel investigations](references/parallel-investigations.md). Delegate complete
local investigations, including routine corrections and local evidence sealing,
instead of requiring coordinator permission before every phase. Keep main integration
and proof acceptance separate from worker execution.

## Construct and refine proofs

Use the ordered [per-function workflow](references/function-workflow.md) when
investigating an unresolved function. Diagnose the first reached Eva obstruction,
check callee effects and dependencies, then inspect independent WP obligations;
retain a separate combined result and its context assumptions.

Read [dependencies.md](references/dependencies.md) when bootstrapping missing callee
contracts or investigating effects/`\from` errors; read
[initialization.md](references/initialization.md) for pointer, byte-range, predicate
or padded-structure initialization failures. Keep declaration and definition contracts
consistent. Generated default contracts are candidates, not certificates. After a
contract change, retry the affected caller/callee set before a broad sweep.

For a length-dependent `\from` that remains Unknown, inspect computed dependencies
and context joins. A finite harness can retain all its length choices using a
separate constant-length call site for each. The generator and limits are described
in [dependencies.md](references/dependencies.md#length-dependent-regions-and-context-precision).
Keep that bounded validation separate from a universal contract proof.

- Read [contracts.md](references/contracts.md). Specify valid readable/writable
  objects, actual initialized fields/bytes, counts and capacities, and necessary
  separation. Propagate a callee requirement to its caller only when the caller's
  inputs and control flow justify it. Preserve legitimate null/error cases and
  branch guards. Separate structural predicates from allocation-sensitive facts
  when the latter obstruct preservation across local allocations.
- Add frames and invariants, then a decreasing nonnegative loop variant. For an
  increasing index use `limit - i` with bounds. For shrinking collections explain
  why either the index increases or the size decreases. A counter-bounded linked
  traversal may permit cycles; an unbounded walk needs a well-founded termination
  argument beyond membership in a finite pool.
- Read [recursive-predicates.md](references/recursive-predicates.md) for parent/link
  traversals. Define inductive reachability, specify properties of reached nodes,
  and derive loop membership/validity/initialization from explicit entry contracts.
  Keep the original root/pool fixed and preserve zero-step cases. A recursive
  predicate is not an automatically enforced C type invariant.
- A precondition is an obligation on callers, not something proved inside the
  function. Track its propagation through the call graph. New callee contracts and
  strong postconditions must be verified or explicitly listed as assumptions.
- When a goal follows from existing assumptions but the prover stalls, inspect the
  generated obligation and add a local assertion or invariant that exposes the
  relevant fact. Prove that assertion too. Prefer meaningful facts over solver-
  specific clutter. Do not use `admit`, new unproved assumptions, contradictory requirements, or
  unrealistic domain restrictions to turn a defect into a positive result.
  Helper lemmas may be assumptions of other goals: verify their own obligations
  before counting dependent goals as established. An authorized library-model
  repair needs a separate rationale and original-versus-modified controls.
  For byte-to-word initialization, try individual byte facts and address equality
  before a word or range assertion. A focused success does not replace the complete
  function retry; keep its goal selection and remaining loop/copy obligations visible.
  If Why3 translation fails on irrelevant memory terms in an arithmetic goal,
  try WP's built-in hypothesis filter on that goal and prove the helper assertion
  itself. Filtering assumptions strengthens the obligation; it does not repair
  a memory-model soundness warning. Keep tactic choices per target and preserve
  them explicitly in saved-Eva and GUI replay commands.
- After changing guarded contracts, inspect the preprocessed specification at both
  declaration and definition. Undefined macros and include order can select a
  different branch. Apply repeated contract edits by function source spans, not a
  global replacement of identical default comments; preserve neighboring contracts.
- Read [string-model.md](references/string-model.md) for `non_escaping` blockers,
  suspected library-axiom gaps, or missing literal facts. Pin companion headers too,
  inspect constant-initialization options, and distinguish solver incompleteness
  from a false model. A model change does not establish general libc correctness.
- Read [memory-models.md](references/memory-models.md) for union/byte accesses,
  alias hypotheses, or comparing Typed, Region and Bytes. Model changes are
  per-target experiments, not permission to suppress remaining hypotheses.
- For an unavailable callback, follow the explicit external-contract approach in
  [dependencies.md](references/dependencies.md#explicitly-assumed-external-callbacks).
  Explain the assumption beside its precondition and classify the result as
  conditional; a compatible function-pointer type does not establish a frame.
- For interrupt/SPI callbacks or memory-mapped drivers, read
  [hardware-effects.md](references/hardware-effects.md). Separate actual backend
  bodies from assumed device effects, retain all input bytes and callback branches,
  inspect polling-loop reachability, and preserve the transformed project when
  using Volatile instrumentation.

## Run analyses and classify results

Read [eva-contexts.md](references/eva-contexts.md) when constructing or diagnosing
entry states. Whole-object initialization can discard non-null synthesized objects
with uninitialized padding; require the fields actually read unless bytewise access
needs more. Confirm that intended success and error paths survive preconditions.

Run Eva first, using actual callers where available. For isolated library functions,
use a reviewed same-signature wrapper or an explicit harness. Verify that contract
copying survives preprocessing guards and that generated pointer depth/width and
aliases match the claimed scope. Never equate one generated state with all contract-
allowed heaps. Inspect reachability, bottom/dead paths and contradictory assumptions.
Choose `-lib-entry` versus `-no-lib-entry` deliberately: initializing objects in a
harness does not itself settle how mutable globals enter the analysis. Retain the
raw Eva property report as well as the combined one to detect lost paths.
An environmental failure can hide a later real defect. Inspect the remaining body;
keep any explicit peripheral-address diagnostic assumptions separate from proof
of the production environment. Check integer promotions before restricting valid
inputs merely to discharge an overflow goal.
When inlining imports unresolved `\at(parameter,Pre)` facts, inspect the normalized
labels and compare modular analysis with actual callee bodies; see
[initialization](references/initialization.md#check-labels-after-inlining).
Validate new dependency clauses separately with From when real callee bodies are
available. WP frame/postcondition success does not establish a `\from` relation.
For returned pointers, input bytes used to compute an offset can be direct data
dependencies; see [dependencies](references/dependencies.md#validate-data-dependent-pointer-offsets).
When a success return initializes output but the caller loses that relation, inspect
state merging before strengthening contracts again. Try scoped return/path partitions
with the installed version's options, retain every intended return case, and record
the precision settings in both replay commands and context metadata.

Run independent WP from source in a fresh process, with RTE and initialization
checks and a Why3 portfolio of Qed, Alt-Ergo, Z3 and CVC5 where available. If desired,
load the saved Eva state for a separate combined attempt. Keep these records distinct:

- **independent WP proved** under contracts, models and feature configuration;
- **combined Eva/WP proved in stated entry context**;
- **unresolved**, with actual failed properties, timeout/resource/tool reason;
- **not analyzed**, including excluded configurations or compilation failures.

Do not promote context-limited success to an independent proof. Review callee
closure for combined results too: green target properties do not discharge alarms
inside a callee or validate a bodyless callee's specification. When actual callees
retain Eva alarms, generate RTE/initialization checks for the reviewed call chain
before Eva, then try WP on caller and callees in that same saved context. Validate
every body and call precondition; retain the context-limited classification.
Report warnings and
model assumptions. A `not yet implemented` warning alone must neither kill a run nor
reject it: examine the affected property's final status. Conversely, unsupported or
skipped checks can leave no generated WP goal; review requested RTE coverage and
other property statuses, not only the numerator/denominator. Explicit unsoundness,
implicit memory-model hypotheses, unknown callees, missing side-effect specifications,
and degenerated analysis need investigation or an explicit scoped assumption.

Use [check_wp.py](scripts/check_wp.py) for basic report integrity. Require a nonempty
exact schedule, unique `(goal, behavior)` identities, expected function coverage and
Valid passed goals. A name can recur in distinct behaviors, not twice in one behavior.
An explicit reviewed exception is needed for functions with no direct RTE-generating
operations. The helper is not a full certificate validator; inspect its limitations.
In property CSVs, separate exact `precondition` rows belonging to the target from its
body obligations. Retain `precondition of <callee>` rows inside the target, including
recursive calls. Record generated-wrapper call checks separately, even if Unknown.

Treat wall-clock timeout, prover timeout, OOM, parser failure and unproved properties
as different outcomes. Never increase resource limits blindly; first check memory
model, missing contracts, quantifier instantiation and report completeness.
Let nonfatal diagnostic warnings reach report export when possible; keep acceptance
separate from early-abort policy. A completed report does not make a degenerated
goal or Eva's missing-dependency fallback acceptable evidence.

Read [trust and regression checks](references/trust-and-regressions.md) before
accepting a new model, helper-lemma library, interactive proof path, or toolchain
upgrade. Use separate smoke and negative controls; unsuccessful smoke tests do not
prove consistency. If Rocq/Coq is used, audit the final theorem's assumptions,
including imported libraries. A replayable run log is not an independently checked
proof certificate. [Source notes](references/source-notes.md) distinguish local
experiments, official documentation and external reports; do not treat a report
about a beta release as a verified statement about the installed toolchain.

## Deliver

Use [proof-plan.md](templates/proof-plan.md) and [report.md](templates/report.md).
Provide the annotation patch, configuration/model assumptions, per-function outcomes,
failed goal identifiers and explanations, tool/input hashes and CLI/GUI replay commands.
List real code problems and suggested fixes separately; do not silently apply fixes.
Reconcile every known code-fix candidate with the project's dedicated finding directory
using [code findings](references/code-findings.md) and the
[finding template](templates/code-finding.md). Link an existing record or create a
qualified entry; a mention buried in a proof handoff is not a complete finding index.
Separate confirmed defects, source-derived candidates, configuration problems,
outside-contract diagnostics, tool/model issues and already applied repairs.
A return temporary or callee inlining is a real implementation/analysis change even
when assembly is unchanged. Record it under the applicable authorization and baseline.
Give source-bound historical results, not a claim that untouched functions have been
reproved. Count annotation comments and clauses by category, identifying duplicated
header/definition contracts, preprocessor branches and generated/model exclusions.
Count selected, parsed, excluded, independent successes and context-only successes
separately. Review raw successes before acceptance; identify empty callbacks,
constant-return stubs and feature-disabled bodies. Keep latest-attempt diagnostics
separate from historical accepted evidence and preserve each result's provenance.
Do not overwrite old evidence or recertify untouched functions implicitly.
Continue useful authorized proof work; ask only for genuinely missing scope or required
permission. This skill creates no additional permission gate or external-action authority.
