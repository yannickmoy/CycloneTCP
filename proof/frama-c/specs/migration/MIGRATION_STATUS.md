# Lazy migration status

Inventory only: **70 unreviewed bundles deferred; 5 identity/review bindings unresolved**. No acceptance, migration, archive, deletion, or untracking occurred.

[MIGRATION_STATUS.json](MIGRATION_STATUS.json) lists all75 bundle paths and pins the external inventories, test log and command plan. [README.md](README.md) defines the review-time gate.

The observed75 main parallel bundles contain22,585 files (7,983,812,916bytes), including15,437 evidence files,4,528 contract/view candidates,1,719 runner/fixture candidates and901 historical semantic inputs.21,846 files are currently Git-tracked. These are filename-based review candidates, not an automatic dependency graph or accepted contracts.

Main bundle evidence hashes were not all recomputed in sources mode. External full-hash sample observations and all provenance qualifications remain pinned in the JSON. Future runner proposals use `proof/frama-c/specs/runners/packages`, separately from contract candidates and external evidence.

19 targeted tests passed. No proof or native program was rerun for this inventory.
