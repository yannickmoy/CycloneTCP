# Canonical Frama-C runners

Maintained Python runners and generators live in `payloads/`, preserving their
legacy relative names. Schema-checked selection, target and context recipes live
in `assets/`. Reports, logs, saved analyses and generated outputs remain outside
`specs/`. `manifest.json` identifies every source, original hash and compatibility
entry. Shared contract sidecars are owned separately by `specs/contracts` and
`specs/tools/import_contracts.py`.

Use the canonical entry point from any checkout:

```sh
python proof/frama-c/specs/runners/run.py codebase/verify_codebase.py -- --help
python proof/frama-c/specs/runners/run.py --provenance codebase/verify_codebase.py
```

Existing commands and Python imports keep working through small legacy shims.
Payload execution preserves the logical legacy `__file__`, module name, package,
specification and CLI argument behavior. Consequently `HERE`/`ROOT` and sibling
imports retain their original meaning. Tracebacks and function source inspection
use the canonical code filename. Most payloads are byte-identical. Source-reading generators receive explicit,
manifest-recorded resolver calls so they read canonical source instead of shims;
their original bytes are retained in `originals/`. Data aliases preserve their
original bytes.

`loader.source_path(path_or_module)` and `loader.source_text(...)` resolve the
canonical payload for static inspectors. `loader.provenance(...)` reports both
payload and shim hashes. The loader also injects the documented `__runner_source_path__` resolver for those
explicit compatibility edits. Modules expose `__runner_source__` and
`__runner_source_sha256__`. `inspect.getsource(function)` sees the payload;
`inspect.getsource(module)` and a deliberate read/hash of legacy `__file__` see the
shim unless the resolver is used. There is no hidden filesystem monkeypatch.
Captures that previously hashed only the legacy script must include its canonical
payload and loader (or the full runner tree). Historical old-path hashes stay
historical; relocation does not recertify old analyses.

Explicit output arguments such as `--out` and `--output-dir` are rejected when
they point into `specs`. Defaults based on the preserved legacy `HERE` remain
outside this tree. This guard is not an operating-system sandbox for arbitrary
subprocess behavior. Input selections/contracts may be read from `specs`.

`migrate.py plan --proof-root ... --out ...` writes a reviewable dry-run inventory.
`apply --plan ...` checks every source/tool hash, installs all canonical payloads
before replacing any entry, and journals each atomic replacement. `verify` checks
all byte identities. `rollback` refuses to discard edits, restores legacy payloads
and keeps canonical files/history. All migration outputs must be fresh and outside
`specs`. A partial apply is preserved rather than silently retried.

Only top-level maintained assets in the root, `codebase`, `core`, and `tcp` are
selected. Output/archive/private directories are not traversed. Historical
`*-profiles.json`, results, statuses, queue/lease/central inventory metadata are
excluded. Shared C/H/ACSL/patch/config dependencies are explicitly inventoried and
left in place unless a separate owner-approved mapping relocates them.

Dispatch and canonical source resolution derive paths directly from the legacy key.
The JSON manifest is migration metadata, not an executable runtime dependency;
ordinary Python source captures include the loader and payloads.
