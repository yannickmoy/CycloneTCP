# Reusable specifications and runners

This directory is the version-controlled source layer. Large logs, normalized
translation units, prover sessions, raw exports, native binaries and frozen input
copies belong in an external evidence directory, for example
`/home/moy/framac-proof-evidence/`. That example path is not a replay requirement.

## Layout

* `contracts/`: ACSL Importer templates, concrete reusable fragments and a
  source-bound catalog. Production-relative paths and `.c`/`.h` identities are
  retained; declaration and definition sites are not conflated.
* `tools/`: profile resolution, importer execution and migration regression tests.
* `runners/`: reusable existing generators/runners and configuration recipes,
  with compatibility entry points at their previous locations.
* `migration/`: review-time package inventory, archive tools and separation receipts.

The contract catalog records **sites**, not proved functions. Conversion changes
neither review decisions nor accepted proof domains. In particular, generic
body-derived `terminates \false` candidates remain generic candidates.

## Why templates need profile resolution

The installed ACSL Importer does not expand source macros. More dangerously, it
ignores `#if` directive lines, so passing a conditional annotation straight to the
importer can conjoin incompatible branches. Files ending `.acsl.in` therefore
must not be passed directly to `-acsl-import`.

`tools/import_contracts.py` uses Frama-C's ordinary frontend to resolve the actual
configuration, preprocessing, types, declarations/definitions, and parameter
renaming. Integrated runs extract the resolved project interfaces, remove their
inline copies from disposable original C/H views, and invoke
`-acsl-import … -then …` with the original profile in a fresh process. Installed
libc and project library-model paths are retained. The complete normalized dump
is retained as resolution evidence; it is not the integrated analysis body.

Repeated normalized function names, unresolved preprocessor directives, stale
source/template bindings and empty imports are rejected. Kernel/default clauses
visible in normalized C remain identifiable in the run-local specification; they
are not newly proved user contracts. Loop/assertion/ghost annotations and global
logic are retained in the normalized C, rather than being relocated using fragile
statement numbers. This migration converts **function interfaces**; it does not
claim every body annotation is an external Importer selector.

## Use

From the CycloneTCP root:

```sh
python3 proof/frama-c/specs/tools/import_contracts.py check

python3 proof/frama-c/specs/tools/import_contracts.py run \
  --source path/to/module.c \
  --out /path/outside/specs/fresh-run \
  --frontend-arg=-machdep --frontend-arg=x86_64 \
  '--frontend-arg=-cpp-extra-args=YOUR_EXISTING_PROFILE_FLAGS' \
  -- -wp -wp-fct functionName -wp-rte -wp-report-json report.json
```

Supply the real include/configuration flags from the function's validated recipe;
the placeholder above is intentionally not an invented universal profile.
Use the same frontend/source snapshot for independent WP and a separate fresh
Eva→WP run. Use `-- -eva -then -wp ...` for the latter and include the actual entry
source with another `--source`. Caller contexts remain scoped evidence.

Relative analysis-output paths are resolved inside the requested evidence folder.
Do not pass old absolute report/session paths. Saved-state substitution is not
supported by this fresh-run interface. Raw analysis output and unresolved goals
remain evidence; process exit zero is not proof acceptance.

Existing custom generators may still produce annotated temporary C/H. After the
generator finishes, use `run --generated --source GENERATED_C ...` to resolve its
actual merged interface into Importer syntax. This compatibility mode analyzes a
normalized C copy and is explicitly diagnostic: printed libc may lose original
builtin-library origin information. It does not claim equivalence to the original
frontend or publication in the integrated catalog. At review, migrate the
candidate to an original-body imported recipe and check that boundary. New
generators should author Importer sidecars directly
where preprocessing/binding is not needed, or produce checked templates consumed
by this resolver. Do not copy raw reports into `specs/`.

## Compatibility and publication

The original source annotations are retained as checked compatibility mirrors for
old generators that inspect or patch C/H comments. An imported integrated run
first checks the catalog and every template against its source binding, then
reconstructs disposable C/H views from the sidecars. It does not import an external
contract on top of the same inline contract. This preserves current native and
legacy proof workflows without pretending archived commands use the new importer.

`export` creates a deterministic migration catalog from those existing sites.
Do not use it to silently overwrite a separately edited specification. A later
contract change needs explicit publication, matching compatibility mirrors and
consumer invalidation under LEANin. The catalog is not a universal proof cache.

## Unreviewed investigations and archives

Unreviewed `parallel-*` and private worker packages are intentionally left intact.
At review, use the migration inventory to select reusable specification/runner
inputs, resolve their contracts, preserve configuration and source identities,
and validate consumption/replay. Store only that small source bundle and its
status/provenance in Git. Archive the original raw package separately with a
verified manifest and a durable retrieval reference. Historical paths and hashes
must not be rewritten into new proof claims.

Selected historical evidence is relocated intact to an external local archive,
with hash verification and local symlinks preserving its old paths. See
[the archive procedure and qualifications](migration/ARCHIVE_README.md) and
[the verified archive receipt](migration/ARCHIVE_STATUS.md) for the exact selection.
Git's index and history are left
unchanged; relocation alone does not remove historical Git objects. No evidence
is marked reviewed by this migration. The inventory includes explicit deferred
candidates rather than claiming all historical proof views have already been
converted. Local path compatibility does not itself establish replay equivalence.

Reference: [Frama-C ACSL Importer](https://www.frama-c.com/fc-plugins/acsl-importer.html).
