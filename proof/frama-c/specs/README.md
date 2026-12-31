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
definitions. `.acsl.in` files still require profile resolution. Older unreviewed
packages, including their private loop/logic sources, remain eligible
for the already-authorized lazy migration at semantic review.

## Why templates need profile resolution

The installed ACSL Importer does not expand source macros. More dangerously, it
ignores `#if` directive lines, so passing a conditional annotation straight to the
importer can conjoin incompatible branches. Files ending `.acsl.in` therefore
must not be passed directly to `-acsl-import`.

`tools/import_contracts.py` uses Frama-C's ordinary frontend to resolve the actual
configuration, preprocessing, types, declarations/definitions, and parameter
renaming. Production function contracts, loops, assertions, callback annotations
and logic declarations live in the sidecars. Integrated
runs reconstruct the pinned annotated frontend in a disposable directory, extract
the resolved project interfaces, remove their temporary inline copies, and invoke
`-acsl-import … -then …` with the original profile in a fresh process. Installed
libc and project library-model paths are retained. The complete normalized dump
is retained as resolution evidence; it is not the integrated analysis body.

Repeated normalized function names, unresolved preprocessor directives, stale
source/template bindings and empty imports are rejected. Kernel/default clauses
visible in normalized C remain identifiable in the run-local specification; they
are not newly proved user contracts. `body_annotations.py` resolves loop selectors
from the normalized profile and creates checked assertion/callback labels only in
disposable source views. It imports logic before its uses. Both the label insertion
and the effective imported C/ACSL are compared against normalized references;
changed bodies, formulas or attachments block analysis. The importer frontend's
own loop transformations are applied to both sides of that comparison.

This check is deliberately strict: an equivalent but differently printed AST may
need a dedicated recipe. In particular, unbraced control arms and callback calls
lowered into compound blocks can reject the generic label recipe. Do not disable
the check. Ghost C remains an explicit bootstrap input; it is not claimed to be
imported. Existing generated-candidate and historical package recipes still need
their authorized review-time migration; the checked body path is the integrated
original-body runner.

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
The [next revision](runners/integration-revisions-20261231.json) records recognition
of empty annotation-only guards after function-contract externalization; it keeps
executable content inside those guards subject to the source-token check.

## Sidecar-only production contracts and compatibility

Production C/H files no longer serve as inline function/body/logic mirrors. Catalog
version 3 extends version 2's clean source hashes, `.acsl.in` files, insertion
anchors and the previous annotated-source hashes. The materializer reconstructs
those annotated frontends byte-for-byte only in disposable analysis directories.
The original `contracts[].start/end` spans refer to that reconstructed frontend;
`anchors[].start/end` refer to the interface-stripped view. Where present,
`annotation_layer.sites[]` first restores that view from the current clean C/H;
then the original interface anchors restore the complete annotated frontend.
Never apply historical spans directly to clean source. The added template blocks
use source-bound placeholder selectors, resolved to actual profile selectors
before import. They are not directly importable `.acsl` files.
Reconstruction checks executable token boundaries and exact bytes. Five production
ghost-C blocks remain explicit; reusable proof fixtures and library models retain
their existing compatibility annotations.
Blank lines left by removed contracts preserve physical line numbers and
preprocessor boundaries. Do not collapse them as part of this source-preserving
migration. Contracts embedded in macro directives are rejected for separate review.
See the [interface migration](migration/SIDECAR_ONLY_20261231.md) and
[body/global migration](migration/BODY_SIDECARS_20261231.md) for counts, validation
and preserved recovery data.

An imported run checks the catalog and every template, reconstructs the disposable
frontend to resolve macros/guards and merged formals, then strips its function
interfaces and supported body/global annotations before applying the concrete
Importer file. Do not pass an unresolved
`.acsl.in` directly to Frama-C or restore the mirrors in production. A direct legacy
Frama-C command on clean C/H will not automatically load the external contracts.

Old generators that inspect/patch source annotations can use a disposable view:

```sh
python3 proof/frama-c/specs/tools/import_contracts.py materialize \
  --out /path/outside/specs/fresh-compatibility-view
```

The view contains production C/H, catalogued proof inputs and read-only symlinks for
unchanged inputs. Use it as frontend input or copy needed files into a private
candidate snapshot; it is not a complete runnable repository checkout. Do not
mutate its symlink targets. Existing frozen investigator packages and historical
evidence remain unchanged and keep their original recipes and qualifications.

`export` inventories a new inline source set. It refuses to overwrite a sidecar-only
catalog: doing so would lose external contracts. Publish a checked successor for a
later interface/source change, updating its materialization bindings and affected
consumers under LEANin. The catalog is not a universal proof cache.

The externalization command creates a complete before/after recovery plan before
replacing files, and checks all templates and executable token sequences:

```sh
python3 proof/frama-c/specs/tools/import_contracts.py externalize \
  --out /path/outside/specs/fresh-migration
```

Use the same path with `--resume` after ordinary process interruption. It accepts only the recorded
before/after hashes and refuses concurrent edits; it is not a filesystem-wide
atomic transaction or a power-loss durability guarantee. The conversion changes source locations and does not recertify
historical proofs. Keep its backups and validation evidence outside Git.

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
