# ACSL Importer compatibility audit

The installed tool is Frama-C 33.0 (Arsenic). Migration changes contract storage and consumption; it does not accept existing candidates or create new proof certificates.

The supported path normalizes the enabled profile to obtain merged project interfaces, then imports those concrete interfaces into original run-local C/H with only mapped project function contracts removed. Keep original libc/models, executable bodies, body annotations and global logic. Run from the staged project cwd and verify actual consumed source/header paths: Frama-C's implicit `-I.` previously selected unstaged headers. Guarded `.acsl.in` templates must never be imported directly; the importer ignores C conditional directives rather than evaluating them.

The synthetic audit ran 52 bounded commands. Original-source/project-only import preserved the compared goal identities and finite Eva outcomes without losing libc recognition. Reusing fully printed C can retain textual contracts yet lose libc-origin recognition. Module names are preferred basename lookups, not enforced file selectors: unknown modules and duplicate basenames can bind unexpectedly. Resolve original function/formal/static identities and reject ambiguity. Import is additive; existing function contracts must be removed exactly to prevent duplicate clauses. Global logic must exist before its use, including before original C annotations are parsed.

`tools/original_spelling.py` supports only source-witnessed anonymous-member promotion. Eighteen focused tests pass. On the recorded IPv4 profile, 495 supplied sources validate four generated member mappings and 51 occurrence edits. Identifier collisions, missing/ambiguous declarations, named/tagged members, changed field types/extents, unsupported anonymous type spellings and normalized static renames fail closed. Final importer typechecking and effective-contract comparison remain required; spelling projection is not a type-equivalence theorem.

The coordinator's `ipv4-original-body-03` parsed/imported successfully and exported nine WP goals (eight Valid, one Unknown). Independent offline checks reconstructed all 975 catalog views exactly, found 369 normalized interfaces and 368 unique selected interfaces, with only `realloc` excluded and no unmatched function-contract-like blocks. This is a bounded compatibility result. The reviewed converter still needs actual dependency and effective-contract checks for a closed-consumption claim; global-name selection can also collide with retained model names from unused proof units. See the external review for exact version and scope.

## Durable external evidence

Raw logs, sources, captures and historical failures are outside Git at:

`/home/moy/framac-proof-evidence/importer-migration-20261230/audits/`

| Record | SHA-256 |
| --- | --- |
| `COPY_INDEX.json` | `1fbfd7e75c042907bcf25c8f0c93b9c8e65c6116073fcb13a28af71cb3c92999` |
| `acsl-importer-probes/MANIFEST.json` (254 original entries) | `fbf91f389a056b34e101b912d9007b692413b496bbe017dc307d177715bafbce` |
| `original-spelling/MANIFEST.json` (35 original entries) | `22a99b5363222a3144d947cc5c534a58f694910055fd7960222884b777addc93` |
| `acsl-importer-probes-copy-verification.json` | `917d032820ece64232f1e8bfd75c198e68ce66edd887ec03e7975f4d8020d6bf` |
| `original-spelling-copy-verification.json` | `d4554dea111475906bf1a498fede56ff61e4773fc7aed667518a5106fd4f5c9b` |

Both original `/tmp` records were copied unchanged and every original manifest entry was verified before and after copying. Copy receipts map historical paths to durable paths; externally referenced helper/test sources have preserved snapshots. The original manifests remain historical and are not rewritten to pretend their paths changed.

The point-in-time converter review is `converter-consumption-review01/REVIEW.md` with source snapshot and machine-readable `result.json`. It reviews converter SHA-256 `40bfa048dc5e40cf9f6f323372a339a0b3cbb7a2a8d717a6fdb0a487c413c87a`; later versions need separate checks. The final spelling helper SHA-256 is `272de2d29440748094a210058d3d6da9d9125a2ece742936e49eca71af498a6a`.
