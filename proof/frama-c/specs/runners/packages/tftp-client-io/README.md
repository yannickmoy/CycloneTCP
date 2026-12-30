# TFTP client IO candidate package

Targets: `tftpClientWriteFile` and `tftpClientReadFile`. This is a source-bound
investigation, not a certificate. All review/acceptance flags remain false.

Run from the intended CycloneTCP root, with sibling Common available. Reusable
runner sources live here; candidate templates live under
`proof/frama-c/specs/contracts/packages/tftp-client-io`. Every output must be fresh
and outside `proof/frama-c/specs`.

Example portable final replay (replace `/path/to/evidence/io` with a fresh external
location; execute each next command only after the previous full capture closes):

```sh
python3 -B proof/frama-c/specs/runners/packages/tftp-client-io/run_baseline.py --out /path/to/evidence/io/baseline
python3 -B proof/frama-c/specs/runners/packages/tftp-client-io/materialize.py --contracts proof/frama-c/specs/contracts/packages/tftp-client-io/v2 --out /path/to/evidence/io/assets
python3 -B proof/frama-c/specs/runners/packages/tftp-client-io/run_phase_final.py --run /path/to/evidence/io/baseline --assets /path/to/evidence/io/assets --out /path/to/evidence/io/setup --phase setup
python3 -B proof/frama-c/specs/runners/packages/tftp-client-io/run_phase_final.py --run /path/to/evidence/io/baseline --assets /path/to/evidence/io/assets --out /path/to/evidence/io/import --phase import
python3 -B proof/frama-c/specs/runners/packages/tftp-client-io/run_phase_final.py --run /path/to/evidence/io/baseline --assets /path/to/evidence/io/assets --imports /path/to/evidence/io/import --out /path/to/evidence/io/eva --phase final-eva
python3 -B proof/frama-c/specs/runners/packages/tftp-client-io/run_phase_final.py --run /path/to/evidence/io/baseline --assets /path/to/evidence/io/assets --imports /path/to/evidence/io/import --eva /path/to/evidence/io/eva --out /path/to/evidence/io/wp --phase final-wp
python3 -B proof/frama-c/specs/runners/packages/tftp-client-io/run_phase_final.py --run /path/to/evidence/io/baseline --assets /path/to/evidence/io/assets --out /path/to/evidence/io/native --phase native
```

The automatic baseline intentionally uses 15-second diagnostic limits. It does
not include the complete native SDK/runtime freeze used by every separate phase.
Substantive commands retain 120 seconds wall time, one prover process and one-second
prover limits. The wrapper captures actual commands, installed models, the whole
Frama/Opam runtime, GCC/tool children, Python runtime, ELF dependencies and native
SDK headers. Inspect `status.json`, `freeze.json`, and before/after inputs, not just
the outer process exit. Individual failed or timed-out analyzer commands remain
nonpositive even if the input capture closes successfully.

`prepare_import_v4.py` resolves macro/profile and matching C/H interfaces, strips
only the selected inline interfaces from disposable original-body views, and
reimports concrete ACSL sidecars. It checks effective parsed contracts and
source-body token identity. Library recognition and exact header models are
retained. Other inherited contracts, unresolved bodies and library assumptions
remain explicit dependencies.

`run_phase_v4.py` is the immutable initial assessment entrypoint. The final
entrypoint uses the same helpers and bodies with the version-2 target dependency
clauses. Unchanged initial helper diagnostics stay unresolved; final target checks
do not convert them into certified providers. Final independent WP does not load
Eva status. Combined WP uses only successful, matching saved entry contexts. The final WriteFull/ReadCopy contexts select target plus wrapper; ten other final contexts select wrappers only. Both targets still receive a fresh independent and a fresh target-containing Eva→WP attempt. No wrapper-only result is target-body closure.

`validate_final.py` is read-only: pass `--baseline`, `--assets`, a fresh `--out`,
and aligned repeated `--phase DIR --sdk DIR-sdk --runtime DIR-runtime --label NAME`
arguments. For the complete historical sequence, labels are `assess-eva`,
`assess-wp`, `native`, `final-eva`, `final-wp`. For a final-only fresh replay use
`native`, `final-eva`, `final-wp`. It verifies nonempty successful exports, exact
four-field and unique two-field goal identities, passed/Valid consistency, all
seven CSV fields and literal continuations, actual ordered argv/inputs, and native
outputs/controls. It allows solver-result variance; it does not rerun proofs or
tests. Native and historical helper evidence remain separate.

Use `record_reader.py` to record postprocessing argv and before/after inputs; give
all consumed external phase/runtime roots through `--extra-root`. The full package
archive/audit and local one-shot publisher are separate from this fresh validator.
The publisher must not write its stdout into the `tftp-client-io-*.stdout` glob it
seals. No file in a completed evidence bundle should be changed.

The original-body proof results retain a confirmed counter-alias capacity defect.
The separate `fixes/tftp-read-file-counter-alias` proposal and external
`counter-repair-native-01` evidence test a local-counter repair without modifying
these formal inputs. Use `prepare_counter_repair.py` then `run_counter_repair.py`
under the same full runtime/SDK wrappers, with fresh repair/native output paths.
The exact launch JSON and source-bound audit record all commands. Shared
integration and repaired-body formal revalidation remain pending; no earlier
proof status is transferred.

For a fresh repair replay against the reviewed **unrepaired** source profile, use
`prepare_counter_repair_checked.py --assets ASSETS --tools PACKAGE --out REPAIR`
(the fixture default is PACKAGE), followed by
`run_counter_repair.py --run BASELINE --assets ASSETS --repair REPAIR --out NATIVE`
inside the full runtime and SDK wrappers. The checked materializer rejects source
that no longer has the reviewed original loop patterns; it must not be used to
reapply the repair to an already repaired source. Its preparation-only guard
revision does not alter any historical generated source/native run. The two
source fixtures are included here and hash-identical to the executed originals.
