# External local evidence archive

`archive_evidence.py` implements the user's authorized source/evidence separation.
It is separate from the inventory-only `inventory.py`. It never runs Git removal,
history rewriting, a commit, or a push. Tests use disposable repositories only.

The selected historical parallel bundles move **intact**, including reusable
candidate code, untracked companions, and the explicitly enumerated nested
`out-baseline*` directories. They remain unreviewed lazy-migration packages; moving
them does not publish their contracts. At review, reusable contracts and runners
belong in `specs/contracts/packages` and `specs/runners/packages` respectively.

The additional selection consists of explicitly listed bulky tracked result or
diagnostic reports and pure, hash-checked sealed output directories. Top-level
`proof/frama-c/out*`, `proof/frama-c/codebase/out*`, all `specs/` content, current
queue/catalog/registry metadata, and mixed source/tool directories outside the
bundles are excluded. No remote URL or Git configuration is collected.

## Procedure

1. Produce an explicit selection JSON, then run `plan --repo REPO --archive
   EXTERNAL_NEW_DIRECTORY --selection SELECTION --out NEW_PLAN`. Planning hashes
   every selected regular file, records modes and timestamps, empty directories,
   exact tracked membership and the Git index. A selection of pure sealed outputs
   must name a supported `{"files": {"relative/path": "sha256"}}` manifest.
2. Review the exact plan before `apply --plan PLAN`. The destination must be absent
   and on the same filesystem. Apply rechecks source bytes and pins, saves the
   local exclusion file, renames units, and installs absolute symlinks at the old
   paths. The index is checked repeatedly and never written. Do not stage changes
   or run concurrent writers during apply.
3. `verify --plan PLAN` checks physical snapshots, old logical file contents,
   exact links, local ignore behavior, and index identity. The archive index
   records equal before/after snapshot hashes. Files, journals, and relevant
   directories are explicitly flushed to disk.
4. `rollback --plan PLAN` verifies all data before restoring it, including an
   interrupted rename before link creation. It removes only owned replacement
   symlinks and never overwrites an unexpected original path. It restores
   `.git/info/exclude` only if no intervening edits occurred. Receipts and journals
   remain. No automatic retry/resume is provided.

Commands take an explicit plan; all output files use exclusive creation. Use the
archived tool copy when checking an old plan after the live tool evolves. Pins and
the original index must still match for automated verification/rollback; after a
user history/index rewrite, restoration needs a separately reviewed plan.

## Archive layout and later Git action

`data/<old-repository-relative-path>` holds the actual files. `metadata/plan.json`
contains every original file hash; `archive-index.json` maps old paths to the
physical archive and records before/after snapshot hashes. `journal.jsonl` and
`applied.json` record the move. No proof result is promoted by these receipts.

`git-rm-cached.paths0` contains only the exact selected tracked files, excluding
untracked companions. `git-actions-not-executed.json` supplies a literal-pathspec
`git rm --cached` command for the user to review later. The separate
`history-exclusion.paths` lists whole directory prefixes plus individual reports,
so historical files formerly inside those directories can also be excluded by a
later user-managed rewrite. None of those Git actions is executed by this tool.
Local ignore patterns are added only to `.git/info/exclude`; they do not alter
tracked files or make the eventual rewrite portable.

Relocation preserves file bytes and readability through the old paths. It does
**not** establish replay equivalence: Python programs using `Path(__file__).resolve()`
or relative repository discovery may see the external location and need an adapter
when reviewed. Symlinks and the archive are local to this machine. Keep the external
archive backed up before rewriting history. Merely moving working-tree files does
not reduce the historical Git pack; the user retains control of that later step.

Run the targeted tests with `python3 test_archive_evidence.py`.
