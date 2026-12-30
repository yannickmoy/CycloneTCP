# TFTP client finalizers: reusable, unaccepted proof package

Targets: `tftpClientDeinit` and `tftpClientCloseFile`. Run from CycloneTCP.
Sidecar templates are in `specs/contracts/packages/tftp-client-finalizers`; they
must be resolved under the measured profile before ACSL Importer consumption.
`prepare_import.py` strips only matched interfaces from disposable original-body
views, checks seven effective interfaces, and audits typedef/sizeof expansion.
Other inline helper/model contracts and body annotations remain in the views.

Use a fresh external output directory for each command:

```sh
python3 -B proof/frama-c/specs/runners/packages/tftp-client-finalizers/run_baseline.py \
  --assets proof/frama-c/specs/runners/packages/tftp-client-finalizers/baseline-profile \
  --out /external/fresh-baseline
python3 -B proof/frama-c/specs/runners/packages/tftp-client-finalizers/replay_v1.py \
  --run /external/fresh-baseline --out /external/fresh-replay
```

The top-level `selection.json` is the preserved malformed first-baseline input;
the supported profile is `baseline-profile/selection.json`. Diagnostic baselines
have a 15-second wall limit and no retroactive SDK fingerprint. Separate setup,
import, Eva, WP and native phases have full declared source/model/SDK captures.
Substantive commands use 120-second wall / 1-second prover / one prover job.

The replay runs actual-body Eva/From before modular WP, independently checks the
targets, and performs a fresh final two-mode pass. It does not interpret a timeout,
empty report or build failure as success. `validate_v4.py` accepts explicit
`--assets`, `--baseline`, repeated `--phase`/`--sdk`, and fresh `--out` paths. It
reads evidence without rerunning proofs or tests, validates ordered source inputs,
full seven-column CSVs, unique goal identities and actual native control sites.
`audit_tests_v1.py` is the separate archive/patch/current-source and policy/feature
check stage. Historical archive checks are not part of portable proof acceptance.

Absent and closed-socket paths have guarded frames and conditional termination.
Open cleanup remains an unresolved candidate domain: arbitrary socket/network
storage, aliasing and backend lifetime are not established. Missing open assigns
can make modular NULL-caller frame obligations literally false. Do not repair this
by interpreting finite native checks as a general frame theorem. Native protected
pages are operational checks, not an ACSL mprotect model. Abort-only backend
boundaries do not provide success. Retained Init/default-context templates are
unaccepted support and are not called by these two targets.

The catalog is lane-local publication. Canonical integration, affected-consumer
invalidation, review and acceptance remain coordinator-owned. All reviewed,
accepted and certified flags stay false.
