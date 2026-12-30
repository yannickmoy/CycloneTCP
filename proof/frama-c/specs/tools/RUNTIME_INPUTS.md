# Prospective runtime input discovery

`runtime_inputs.discover()` returns a `Census` of resolved input files and discovery metadata. It executes installed tools only for configuration queries and `ldd`; it does not execute a proof or validate a model. Use it with trusted installed tools and explicitly trusted extra ELF binaries. Unused default alt-ergo/z3/cvc5 executables may be absent and are listed as unavailable in metadata. Explicit configured prover paths/commands and extra tools remain required. Missing required tools, unresolved ELF libraries, unsupported prover command composition and unresolved driver imports fail closed.

The default census includes Frama-C and plugin runtime trees, Why3 shares/drivers, installed prover libraries, GCC runtime/toolchain files and compiler children, startup objects and sanitizer dependencies, Python standard-library files including existing bytecode and extension dependencies, current loaded modules, declared local Python sources/caches, explicit input roots, native headers, executable script interpreters and transitive ELF libraries. Why3 partial-prover paths and prover command executables are resolved from supplied configurations. Explicit external driver files and their quoted imports can be supplied separately.

The importer captures the selected Why3 configuration using installed precedence:
explicit `-wp-why3-config`, then `WHY3CONFIG`, then `$HOME/.why3.conf`. Extra
configuration files and comma-separated WP driver paths are also captured.
Explicit paths become absolute before changing analysis directories; missing
declared files and unsupported list-edit selectors are rejected. An absent
ordinary home default is recorded and permitted. Relative/empty `WHY3CONFIG`
requires an explicit absolute configuration. Repeated explicit candidates are
all captured conservatively; discovery does not claim to model their merge.
`runtime-before.json` and `runtime-after.json` are reserved against output
collisions. These follow-up fixes are bound by the external
`default-config-proposal-v1/FINAL_MAP.json`; earlier census/test revisions remain
unchanged evidence.

```python
import os
import sys
sys.dont_write_bytecode = True
os.environ['PYTHONDONTWRITEBYTECODE'] = '1'
from runtime_inputs import discover

options = dict(configurations=[why3_config], python_sources=runner_sources,
               input_roots=extra_source_roots, driver_files=external_drivers,
               extra_binaries=already_built_trusted_native_binaries)
before = discover(frama_c, **options)
before_hashes = before.hashes()
# Persist hashes, metadata, actual command and source/profile identities here.
# Execute the bounded analysis/native operation under the same environment.
after = discover(frama_c, **options)
after_hashes = after.hashes()
assert before.files == after.files and before_hashes == after_hashes
```

Persist both discovery metadata records and both hashes; rediscovery detects changed membership as well as file content. `-B`/`PYTHONDONTWRITEBYTECODE` prevents cache writes but does not prevent reading existing `.pyc`. This module includes stdlib caches, loaded-module caches and existing sibling/legacy caches of explicitly supplied Python sources. Supply source roots for future lazy local imports. A `PYTHONPYCACHEPREFIX` tree is included when active in the current interpreter.

The caller must supply custom tools, lazy external imports, plugins/data outside inferred roots and custom driver files. Newly built native binaries need their actual dependency census checked before execution; capturing GCC sanitizer libraries alone is not a universal native-linkage theorem. Loader behavior, arbitrary shell wrappers, locale/runtime data, kernel state, concurrent mutations between snapshots and a complete OS/process image are not certified. Prover command shell composition is deliberately unsupported. Raw resolved paths and recorded query commands remain evidence, rather than a portable installation guarantee.

The integration wiring is owned by the coordinator. Old captures are not retroactively expanded. In particular historical lane runtime-v4 wrappers omitted local tool/project `__pycache__` even though they captured stdlib bytecode; this is a provenance qualification, not evidence that any omitted cache changed or affected a result.

The adjacent `original_spelling.py` supports one narrow additional witness: an object-like macro expanding to exactly `struct Tag` or `union Tag` for a matched anonymous member. Comments cannot supply directives, all visible lexical definitions must agree, and undef/function-like/extra-token/literal/continuation forms are rejected. This is not a C preprocessor or type-equivalence theorem. Subsequent original-body import/typecheck and effective-contract comparison remain mandatory.

Validation evidence (external, no raw payload in this directory):
`/home/moy/framac-proof-evidence/worker-igmp/integration-audit-20261230/tool-tests02`
and `runtime-census02` in the same parent. The measured census covered 37,581 unchanged files, 751 share files, 230 ELF objects and 712 bytecode files; 79 selected regression tests passed for the initial integration; the prospective optional-default revision adds four regressions (25 runtime tests). These measurements describe that installation and snapshot, not every deployment.

The final wired main revision, including default/extra configurations and driver
lists, passed all 110 shared tooling tests. The 15 listed tool-source inputs
were unchanged across the run. The coordinator receipt is
`/home/moy/framac-proof-evidence/integration-pending-20261230/tooling-checks02.json`.
The earlier 79/91/95-test and census observations remain versioned historical
evidence; their counts are not added into a synthesized final suite.
