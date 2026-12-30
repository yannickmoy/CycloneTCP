# TFTP lifecycle candidate package

This package keeps reusable interfaces and runners separate from external evidence.
The selected functions are `tftpClientInit` and `tftpClientCloseConnection`.
Every candidate remains unreviewed, unaccepted and uncertified.

From the CycloneTCP root, with the sibling Common/CycloneCRYPTO/CycloneSSL trees:

```sh
python3 -B proof/frama-c/specs/runners/packages/tftp-client-lifecycle/run_baseline.py \
  --assets proof/frama-c/specs/runners/packages/tftp-client-lifecycle \
  --out /absolute/fresh/evidence/baseline
python3 -B proof/frama-c/specs/runners/packages/tftp-client-lifecycle/replay_imported.py \
  --run /absolute/fresh/evidence/baseline \
  --out /absolute/fresh/evidence/replay
```

The baseline is a 15-second diagnostic profile generator, not a certificate. Its
SDK fingerprint is empty. The separate replay phases capture the SDK/toolchain,
all installed model/share files, plugin binaries, source inputs and exact argv.
Each phase uses one analyzer/prover job, a 120-second command wall limit and
one-second prover limit. Failed commands and incomplete exports are preserved.

`materialize_v2.py` consumes the sibling contract package's `.acsl.in` templates,
then extracts exact actual bodies and original declaration prefixes. It generates
matched temporary C/H clauses solely to resolve macros and merged signatures.
`prepare_import_v2.py` emits concrete ACSL Importer syntax, removes exactly those
interfaces from disposable original-body views, imports them, and checks effective
consumption. It retains existing body annotations and all other helper/model
interfaces. `sizeof` typedef expansion is checked against complete identical
struct definitions; no value, initialization, lifetime or clock bridge is added.
Never pass unresolved templates directly to `-acsl-import`.

`run_imported.py` performs final Eva and final modular/independent/context-loaded
WP. The fresh native replay uses `run_inline_historical.py` only for unchanged
native/profile machinery; C compilation ignores annotations. Actual Init,
CloseConnection, socketClose, accessor, locks, Deinit and CloseFile bodies remain.
Explicit abort boundaries exclude TCP abort, multicast update and buffer freeing;
they do not return fabricated success. Native tests are finite observations.

`validate_imported_v2.py` is a read-only explicit-path reader. Supply the baseline,
task/assets root, each completed phase and its SDK wrapper directory with repeated
`--phase`/`--sdk`, plus a fresh `--out`. It does not rerun analyzers or tests. It
requires final-eva and final-wp; native and historical assess phases can be added.
It preserves four-field goal keys, full multiline seven-column CSVs, warnings,
From rows, failed exports, actual argv and source-bound native fault attribution.

The archive/report/seal scripts additionally consume this investigation's history;
they are not generic fresh-profile validators. Historical failed materialization,
literal-interface checking, interrupted library-entry Eva and old inline outcomes
remain under the external evidence root. The active final source snapshot is the
imported view, with open backend/model and unsafe broad-domain limitations stated
in the handoff. Canonical project adoption and consumer invalidation belong to the
coordinator; this lane-local catalog is a reusable candidate publication only.
