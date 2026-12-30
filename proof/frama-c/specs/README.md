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

## Registered investigations and candidate lookup

Completed worker submissions are registered in
[`../codebase/investigations/`](../codebase/investigations/README.md), with compact
records and unchanged handoff copies. Large result exports and raw evidence stay
in the external library. Registration updates investigation progress, preserves
the previous queue record, and does not change proof acceptance. Verify the
records and external result hashes with:

```sh
python3 proof/frama-c/specs/tools/integrate_submissions.py verify
```

`--local-only` checks the Git-resident bindings without claiming external evidence
availability. The source-only candidate discovery catalog includes target and
support-function variants, including incomplete and historical revisions:

```sh
python3 proof/frama-c/specs/tools/investigation_contracts.py verify
python3 proof/frama-c/specs/tools/investigation_contracts.py lookup tftpClientReadFile
```

Choose the exact profile/revision explicitly and use its package materializer and
effective-interface checks. Lookup does not concatenate variants, certify a
callee, replace the general compatibility contract, or resolve ambiguous static
definitions. `.acsl.in` files still require profile resolution. Retained loop and
logic files are classified separately. Older unreviewed packages remain eligible
for the already-authorized lazy migration at semantic review.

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

## Runtime inputs and later source revisions

Imported runs record `runtime-before.json` and `runtime-after.json` alongside
the input hashes. [Runtime discovery](tools/RUNTIME_INPUTS.md) includes installed
tool libraries, compiler children and native dependencies, configured provers
and driver imports, and existing Python caches. Required configured executables
must resolve; unavailable optional default solvers are recorded. Custom lazy
imports and runtime data need explicit input roots. Existing captures retain
their original scope; this change does not expand old provenance retroactively.

The runner migration manifest records the initial copy. Later approved
source-baseline and source-census changes are bound separately in
[runners/integration-revisions-20261230.json](runners/integration-revisions-20261230.json);
its two listed revisions explain differences from the historical payload hashes.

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
