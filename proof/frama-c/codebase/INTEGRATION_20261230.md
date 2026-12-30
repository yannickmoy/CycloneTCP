# Pending-analysis integration

Status: **integration complete**. All submitted pending analyses, final lane
handoffs, source publications, tooling corrections and prepared repairs are
registered. Proof acceptance and remaining investigations are separate.

## Registered analyses

The [submission index](investigations/README.md) currently registers 193 submitted
packages covering 290 distinct primary functions. This includes 157 repaired-
campaign submissions and 36 previously unregistered historical packages. Five
historical primary bindings overlap newer records; those are supplementary and
do not replace the newer result.

Each compact record binds the external result and unchanged handoff by SHA-256.
Previous queue stage/review/evidence fields are retained in integration history.
Partial proofs, timeouts, missing exports, model failures, admitted domain holes,
caller restrictions and provenance qualifications remain in the full handoffs
and raw results. Registration is not proof acceptance: reviewed, accepted and
certified remain false for these submissions. The TFTP source change invalidated one previously reviewed entry,
`BindToInterface`, with its prior decision preserved. There are now 582 reviewed
queue flags; these flags are not a count of complete general API proofs.

The 113-report audit of the earlier campaign resolved both historical primary
schemas and found the two additional IA-address/MLD-group submissions beyond the
34 explicit pending lease entries. All are now registered. The earlier count of
1,545 investigated functions omitted these 62 historical primaries; the current
recorded total is 1,609 of 6,613, including partial and old-source investigations; 5,004 have no recorded
investigation result. The final SLAAC pair contributes two new records.

## Reusable sources and archived evidence

Nine TFTP client packages were copied byte-for-byte into
`specs/{contracts,runners}/packages/`: 656 files, 2,725,495 bytes. Python source
syntax and all nine relocated baseline CLI startup checks passed. This checks
relocation/startup, not a fresh proof replay. Historical source overrides remain
explicit; recipes must run with their declared source/profile dependencies.
The combined TFTP validation adds 53 source files (374,649 bytes); all 208
existing dependencies match main, Python syntax checks pass, and its three
relocated entry-point startup checks pass.

[`specs/contracts/investigations.json`](../specs/contracts/investigations.json)
indexes target and support-function candidate variants. Lookup through
`specs/tools/investigation_contracts.py` does not choose a theorem/profile, merge
different revisions or replace a general API interface. Package materializers
and effective-contract checks remain mandatory. `.acsl.in` files are unresolved
templates; retained loop/logic annotations are classified separately.

Older unreviewed packages retain the user-authorized lazy migration at semantic
review. Their exact recipes remain linked from the historical handoffs. No raw
logs, solver states or full result exports were copied into Git. Compact records
and handoffs occupy about 3 MB; 1.1 GB of bound full result exports stay outside
Git, in addition to the existing external raw evidence.

## Repairs and tooling

The ten previously applied DHCPv6/DNS-SD repairs retain their existing scoped
native checks and formal revalidation queues. Their historical proof results
are not recertified by registration.

Two additional TFTP repairs are registered in the dedicated fixes directory:
[OpenFile request rejection](../../../fixes/tftp-open-file-send-error/README.md)
and [ReadFile destination/count alias overflow](../../../fixes/tftp-read-file-counter-alias/README.md).
Both code repairs are applied, with the original source and exact combined
patch retained. Native permanent-rejection, transient-failure/retry and alias
regressions pass. [Sealed validation](../../../fixes/tftp-combined-20261230/validation.json)
records 14 completed Eva contexts, 10 complete WP exports and eight timeouts.
Both independent targets timed out. The corrected alias assertion is Valid in
Eva; combined WP remains 111/134, including caller 0/2. These are partial results. The initially proposed
all-send-error cleanup is historical; the applied narrower variant retains
transient-send retry behavior.

Shared importer runtime-input discovery and checked struct-tag macro projection
are integrated from the investigators' tooling proposals. Historical
captures retain their narrower provenance; new tooling cannot repair an old
capture retroactively.

## Checks and reproducibility

All 110 shared tooling tests passed on standard PATH, including real Frama-C
Importer roundtrips, registration/tamper checks, source-scope checks and runtime
discovery regressions. All 49 source-policy/verification policy tests passed.
The initial optional-solver failure and the prior 91/95-test revisions remain
archived separately. The contract check covers 975 sources / 12,771 sites;
all 239 candidate variants verify. The production token gate passes against
the upstream baseline plus the pinned implementation patches.

```sh
python3 -B proof/frama-c/specs/tools/integrate_submissions.py verify
python3 -B proof/frama-c/specs/tools/investigation_contracts.py verify
```

The first command validates queue/record/handoff bindings and freshly rehashes
the external result files. `--local-only` explicitly omits external checks.
It does not rerun or certify solver/native results. Registration regression
tests cover changed evidence, concurrent queue edits, ambiguous primaries,
duplicate packages, historical supplements and preservation of old decisions.

Full integration receipts, before-queue snapshots and source-copy manifests:
`/home/moy/framac-proof-evidence/integration-pending-20261230/`.
The [three lane inventories](investigations/audits.json) bind their exact external
index, supplement and source-lineage records. They cover historical work beyond
this registration batch, so their counts must not be added to 193. Missing old
seals and deferred source extraction remain explicit. SNTP lightweight body
digests are heuristic only; exact file hashes govern applicability.

The runtime census measured 37,581 unchanged files, including 751 share files,
230 ELF objects and 712 bytecode files. Absent optional default provers are
recorded; explicitly configured executables remain required. Default/extra Why3
configurations and comma-list driver paths are captured; relative explicit paths
are bound before changing directory, and runtime metadata names are reserved. The prospective
runner change retains old captures' narrower provenance. All 2,539 migrated
source assets were checked: two intentional post-migration revisions are bound
in `specs/runners/integration-revisions-20261230.json`, preserving the historical
migration manifest.

The current LEANin skill already requires ACSL Importer sidecars/templates and
source/evidence separation (SKILL SHA-256
`deb7e8291d2d69140d8728c56575e8fb6ac6d754f6af48f35d656a2243d50115`).

## Completion boundary

The coordinator rehashed all 3,867 files in the TFTP delivery manifest, checked
24 selected source comparisons and retained every failed preparation, validation
attempt, stale fixture and missing export. Reusable sources are in Git's source
layer; raw evidence stays external. The legacy TFTP capture wrapper's local
Python-cache omission remains explicit.

All pending integration entries are closed. TFTP server Init/Start remains an
unfinished investigation checkpoint, and its Stop observation remains an
unconfirmed [source-only candidate](../../../fixes/tftp-server-stop-candidate/README.md).
General proofs, helper/caller closure, semantic review and authorized lazy
historical migrations remain queued; they are not silently counted as completed
by integration. Investigators stopped at closed capture boundaries for this task.

Changes are left unstaged and uncommitted. No Git history rewrite was performed.
Final check receipts are in the integration evidence directory above.

[Machine-readable completion record](investigations/completion.json).
