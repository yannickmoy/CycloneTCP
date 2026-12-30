# Review-time migration and evidence separation

`inventory.py` discovers existing review records and produces **proposals only**.
It has no apply, copy, move, archive, delete, untrack, or queue-update operation.
The only files it creates are explicitly requested, previously nonexistent JSON
outputs outside the input packages. Put those outputs in a durable evidence
location, not beside the version-controlled tool.

The current canonical contract conversion is owned by
[`../tools/import_contracts.py`](../tools/import_contracts.py). This inventory
neither changes that catalog nor treats historical private candidates as canonical
contracts. In particular, `.acsl.in` templates retain C preprocessor conditions;
they must be normalized for the actual profile before use with ACSL Importer.

## Layout proposals

| Inputs | Proposed destination | Qualification |
| --- | --- | --- |
| Contract/predicate sources, contract JSON, patches, materialized candidate views | `proof/frama-c/specs/contracts/packages/<package>/<relative path>` | Candidate for review; a materialized view is not automatically authoritative |
| Runners, fixtures, workflow README | `proof/frama-c/specs/runners/packages/<package>/<relative path>` | Review path handling and dependencies before use from the new location |
| Logs, WP JSON, seven-column CSV, Eva saved states, parsed/preprocessed C, objects, source snapshots, hashes and outcomes | Explicit `--evidence-base`, or no destination until one is chosen | Preserve evidence and lineage; no removal is authorized |
| Archived/history source versions | No automatic destination | Historical semantic inputs remain necessary to interpret old captures; select the current revision explicitly |
| Active, changed, incomplete, conflicting, or symlinked inputs | No destination | Preserve them in place and resolve the blocker |

Relative paths are preserved, not flattened. Duplicate bytes and destination
collisions are reported, never deduplicated automatically. Separating tools from
contracts can change relative imports/includes; the proposals **do not claim that
relocated runners work unchanged**. Generated preprocessing/extracted units can
be required native compilation evidence even though their materializers and
original source belong in the source directories.

## Discover first

From the CycloneTCP root, for example:

```sh
python3 proof/frama-c/specs/migration/inventory.py discover \
  --project . \
  --campaign /path/to/campaign \
  --out /path/to/evidence/migration-discovery.json
```

Discovery follows exact queue `review_record` links and lists parallel bundle and
worker-report candidates, plus top-level `out-*` evidence-directory candidates.
An evidence-directory name does not make its generated fixtures/configs disposable.
It does not guess a result's targets from its filename
or mine helper goals to identify primaries. Reports with missing, ambiguous or
large identity metadata require explicit binding at review.

Queue `reviewed`, captured worker `reviewed`, `accepted`, `certified`, successful
coordinator checks, and integration are separate facts. An unreviewed package may
stay at its historical location until its review. A queue-reviewed target is not
proof that a historical package matches its current source/profile. Historical
report flags remain unchanged even after a later coordinator decision.

## Inventory a package without changing it

```sh
python3 proof/frama-c/specs/migration/inventory.py inventory \
  --project . \
  --package proof/frama-c/codebase/parallel-example \
  --report proof/frama-c/codebase/parallel-example/worker-result.json \
  --hash-mode sources \
  --active-root /path/to/another/active/capture \
  --out /path/to/evidence/example-migration-plan.json
```

Use `--identity source/file.c:function:1` only for an explicitly reviewed primary
binding when a report lacks one. Explicit report/identity options accept one
package at a time; otherwise repeat `--package` for a batch. Automatic report
selection uses only `worker-result.json` and `result.json` in each package.
Other schemas remain visible as unresolved rather than being interpreted loosely.
Metadata larger than64MiB is not parsed. Its file hash is retained when readable;
use explicit primary bindings at review instead of extracting identities from a
truncated JSON prefix.

`--hash-mode sources` freshly hashes reusable and historical semantic source
candidates. Large evidence files are listed with size and any declared manifest
hashes, **without pretending those hashes were freshly verified**. Use
`--hash-mode all` for a selected package's complete observation before migration.
Manifests containing historical absolute paths are preserved as references:
external entries are counted and never rebound by basename to current files.
Conflicting revisions and observed hash mismatches block a proposal for that file.
Missing locally declared manifest paths are listed separately. They are never
silently omitted or rebound to a file with the same basename.
Use `--runners-base` to override the runner layer (`--tools-base` remains an alias).

The tool observes the Git index with `git ls-files --cached`; it does not refresh
or modify the index. `git_tracked: null` means outside the selected repository or
an unavailable index observation. A proposal is not evidence that a new file has
already been staged or committed.

## Active evidence and observation limits

The planner conservatively discovers running Frama-C and known capture wrappers,
including their working directories, explicit input roots and available captured
input lists. It also honors `--active-root`. Active package file contents are not read or
hashed. A directory with `inputs-before.json` but no `inputs-after.json`, or a
known changed/unreadable freeze, is blocked independently of process liveness.
An incomplete historical capture is not relabeled as an active process.

Process discovery and stat-guarded hashes are **point-in-time observations, not a
filesystem lock or a replacement for a proof freeze**. Unknown process formats,
process visibility failures and concurrent writers remain limitations. The
operator must supply exclusions and verify quiescence at the eventual migration
boundary. A manifest's existence alone does not establish a successful capture.
Symlink targets are not traversed. Outputs are exclusive-create; an interrupted
output remains at its original path and requires a fresh output name.

## Gate at review, before any future move or archive

1. Reconcile exact primary identity, source/body fingerprint, feature profile,
   contract revision and review scope. Retain all conditional/model/From/caller
   gaps and the original review/acceptance flags.
2. Select current contracts, shared logic, materializers, fixtures and runners.
   Inspect historical versions and transitively consumed headers/configuration,
   installed model/tool identities and native preprocessing inputs. A filename
   classification is a review aid, not a complete dependency graph.
3. Rehash the chosen source and complete evidence against their original manifests.
   Preserve old manifests, captures, failures, raw goal identities, seven CSV fields
   and multiplicities, source/header/CPP identities, commands and missing reports.
   Do not rewrite an old seal to make relocated paths appear original.
4. Prepare source-directory copies and an explicit old-path/hash → new-path/hash
   mapping in a separately authorized change. Keep originals until the mapping,
   rollback and replay checks pass. No archive or deletion authority is granted by
   this tool or document.
5. Make runners accept source/evidence roots explicitly. Record any path adapter,
   declaration-generation or config relocation change as a new version. Check
   effective merged declaration/definition/statement contracts, token identity and
   required profile preprocessing; do not infer semantic equivalence from a move.
6. Re-run the necessary actual-body Eva/From, independent WP, and separate
   Eva→WP checks on frozen current inputs. Preserve genuine solver/export variance;
   a relocated old success is historical evidence, not a fresh certificate.
7. Let the canonical catalog owner publish revisions and invalidate/recheck affected
   consumers. Keep unreviewed packages lazy until this gate is reached. Only a
   later explicit archive decision may remove or untrack bulky evidence.

## Tests

```sh
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover \
  -s proof/frama-c/specs/migration -p 'test_inventory.py' -v
```

Tests exercise role separation, strict identity/review handling, active and
incomplete capture exclusion, symlinks, manifest conflicts, preserved paths,
duplicate reporting, process observation, hash-mode qualification, and output
safety. They do not execute any package runner, prover or native fixture.
