# Parallel investigators and asynchronous integration

Apply this workflow when the user or project instructions authorize parallel agents.
Use disjoint target ownership and private snapshots of the intended dirty baseline.
Record central reservations and lane-local progress so that two workers do not
silently investigate or edit the same target. Treat shared models, tools and headers
as frozen external inputs, even when the source snapshots are private.

Give an investigator responsibility for the whole local work unit: source review,
candidate contract, concrete schedule, fixtures, baseline checks, bounded execution,
control inspection, report validation, relevant tests and local handoff. The worker
may correct routine command/fixture/reader errors in fresh outputs under existing
authorization. Preserve failed attempts and rerun only affected checks. Identify
self-review honestly; it is not coordinator review.

Do not make every preparation, reader or local evidence seal wait for the coordinator.
The coordinator reviews completed packages asynchronously and alone integrates
shared changes or updates accepted proof status. Worker submissions remain unreviewed
until that review. Freeze completed submissions; append corrections separately.

Let each lane prepare a small queue of next targets and move on after a local handoff.
Choose a bounded refinement budget for the campaign. When it is exhausted, retain a
qualified unresolved result and take another target instead of retrying indefinitely.
Keep analyzer concurrency and prover jobs bounded together. Use nonblocking milestone
messages for ordinary progress; reserve escalation for genuine scope conflicts,
shared changes or actions outside the existing authorization.

Before integrating, check the candidate against the current main tree, resolve
annotation conflicts and rerun affected callers/checks as needed. Do not rerun every
unchanged expensive experiment merely because it was performed by an investigator;
use its source-bound evidence and perform targeted independent validation. Conversely,
byte equality alone does not establish a proof's semantics or assumption closure.

Include code-finding reconciliation in each handoff; see
[code findings](code-findings.md). Independently of integration, alert the coordinator
to concrete defects and their evidence. This workflow does not authorize external
messages, publishing, tool installation or production implementation changes beyond
what the user has already authorized.

## Recover incomplete captures honestly

If logs, generated files or manifests are missing after a session or environment
restart, preserve the incomplete attempt and its exact inventory. Do not reconstruct
missing historical output or replace recorded hashes with those of a new run. Close
only claims supported by surviving evidence. Run any needed recovery separately in
a fresh directory, with its own inputs and qualification. A completed command schedule
is not proof that every required artifact survived capture.

An explicit user authorization to repair production code supersedes a prior
annotation-only work boundary. Record that transition, allocate disjoint source
ownership, preserve originals, and update the approved source baseline with pinned
patches. Keep old proof results historical and queue changed bodies and affected
callers for revalidation. Approval of a source baseline is not proof acceptance.
