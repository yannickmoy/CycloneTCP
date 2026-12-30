# TFTP ERROR send / DATA receive replay

Run from the intended CycloneTCP source root. Every output directory must be fresh and outside `proof/frama-c/specs`. The original `README.md` and `run_phase.py` describe preserved initial preparation; use `run_phase_v4.py` for the successful source-spelling import workflow.

Reusable contracts are in `proof/frama-c/specs/contracts/packages/tftp-client-error-data`. The `v2` revision changes only two From clauses by adding `indirect:length`. It does not change guards, input domains, postconditions or executable bodies. All contracts remain unreviewed candidates, with active sender, alias, libc, packing/union and helper obligations explicitly unfinished.

A fresh final replay uses these entry points, each with a fresh `--out`:

1. `run_baseline.py --out BASELINE` generates the original diagnostic profile with15-second diagnostic limits. Its timeout/exit1 is not a certificate. Inspect the captured profile and input equality; its SDK fingerprint is empty.
2. `materialize.py --contracts CONTRACTS/v2 --out VIEWS` generates original/candidate/false source views and matched C/header interfaces. Its default fixtures are adjacent to the runner.
3. `run_phase_v4.py --run BASELINE --assets VIEWS --out SETUP --phase setup` performs zero-goal parse, strict native syntax and source preprocessing diagnostics.
4. `run_phase_v4.py --run BASELINE --assets VIEWS --out IMPORT --phase import` resolves concrete contracts, performs source-witnessed anonymous-field projection and checks effective imported contracts. It retains normalization/projection/comparison witnesses.
5. `run_phase_v4.py --run BASELINE --assets VIEWS --out EVA --phase final-eva --imports IMPORT` runs the12 actual-body contexts. Inspect the first reached obstructions before WP; no successful caller claim follows from unused Dead branches.
6. `run_phase_v4.py --run BASELINE --assets VIEWS --out WP --phase final-wp --imports IMPORT --eva EVA` runs22 fixed attempts: selected helpers, controls, independent targets and saved-Eva combined contexts. Limits remain120 seconds wall,1 second per prover, one prover job. Missing/failed/empty exports remain nonpositive.
7. For native replay, generate a separate source view with `materialize.py --contracts CONTRACTS/v2 --fixtures RUNNERS/fixtures-native-v2 --out NATIVE_VIEWS`, then run `run_phase_v4.py --run BASELINE --assets NATIVE_VIEWS --out NATIVE --phase native`. The native fixture successor corrects only enclosing-object pointer arithmetic. Initial fixture/run history is preserved and qualified. Native transport exclusions abort only; neither native view replaces real helpers with a successful provider.

Each separate phase prospectively captures source/config/tool inputs,751 installed shares,32,376 SDK headers and the full declared runtime/compiler/Python roots. The wrapper's historical `no_retroactive_primary_or_parse_capture` schema flag does not negate these prospective captures; only the automatic baseline lacks the SDK fingerprint.

`validate_final_v3.py` is read-only and accepts explicit `--assets EVIDENCE_ROOT --baseline BASELINE --out FRESH_SUMMARY`, plus matching repeated `--phase`, `--sdk`, `--runtime`, `--label` arguments. For a fresh final replay use labels `final-eva`, `final-wp`, `final-native`. Historical assessment/native phases may also be supplied as `assess-eva`, `assess-wp`, `initial-native`. SDK/runtime directories are the corresponding phase paths suffixed `-sdk` and `-runtime`. It validates nonempty successful exports, unique two/four-field goal identities, exact argv/inputs, full literal seven-column CSVs, native counters/symbols/libraries and first-fault controls. Solver result variance is recorded, not overridden by historical counts.

The archive/test/render/seal tools are separate historical-package publication tools. They are not required for read-only validation of a coordinator's fresh final replay. The handoff retains both the original native alias-fixture defect and the rejected reader invocation; neither is retroactively repaired by the successor.
