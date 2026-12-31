# Coordination adapter

The reusable queue is provided by LEANin's `scripts/coordination.py`; its API and
scope are documented in `LEANin/references/coordination-tools.md`. CycloneTCP's
`tools/coordination_adapter.py` supplies the existing reservation/lane-state and
registration formats. No Frama-C proof interpretation lives in the generic queue.

Run from CycloneTCP:

```sh
python3 -B proof/frama-c/specs/tools/coordination_adapter.py \
  --db /home/moy/framac-proof-evidence/coordination-20261231/queue.sqlite3 sync
python3 -B proof/frama-c/specs/tools/coordination_adapter.py \
  --db /home/moy/framac-proof-evidence/coordination-20261231/queue.sqlite3 status
python3 -B proof/frama-c/specs/tools/coordination_adapter.py \
  --db /home/moy/framac-proof-evidence/coordination-20261231/queue.sqlite3 verify
```

`--skill-root` selects another installed LEANin directory; the default is the sibling
checkout. `--root` selects CycloneTCP; `--reservation` selects a campaign reservation
filename under `proof/frama-c/codebase/`. A different campaign needs a separate
database. The database and its `.snapshots` directory are local archived state,
not Git source assets. Keep them together when backing up; use SQLite's backup API
for a live database. These commands do not start a background worker.

The adapter runs in external-dispatch mode. Existing reservations and each worker's
lane JSON remain the scheduling authority. It reads them without editing them,
stores hash-bound observations, imports completed handoffs with immutable bindings,
and displays an explicit pending-integration backlog. Missing historical artifact
paths are resolved only by a unique match to the declared SHA-256 in the declared
evidence directory. Missing/mismatched/ambiguous inputs stop sync with an error.
Already committed entries survive a partial sync; rerunning is idempotent.

Registration still uses `tools/integrate_submissions.py` and the existing central
investigation queue. After verified project integration, rerun adapter `sync`.
Only an exact registered result/handoff/scope match acknowledges the delivery.
It checks the index/record hash and primary or historical-supplement queue binding.
It never copies review/acceptance flags from worker claims or promotes them itself.
Historical baseline registry entries outside this dispatch campaign remain in the
existing registry; the new queue counts only imported campaign submissions.

Keep semantic integration, source applicability, repairs, dependency invalidation
and raw-manifest validation in the project workflow. Queue `verify` rehashes direct
bindings, not every file transitively listed in a manifest. Proofs remain qualified
and unreviewed until the corresponding review occurs. Superseding a frozen delivery
requires a successor result rather than changing its old hashes.

On each active coordinator turn: inspect actual agents, run sync, process pending
submissions, and resync after registration. Investigators continue their existing
reserved work without waiting for this queue's acknowledgments. No worker must
migrate its active proof capture to the new tool.

Validation:

```sh
python3 -B -m unittest discover -s proof/frama-c/specs/tools -p test_coordination_adapter.py -v
```
