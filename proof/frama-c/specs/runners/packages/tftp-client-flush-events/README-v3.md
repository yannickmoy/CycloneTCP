# TFTP FlushFile / ProcessEvents replay

Run from the intended CycloneTCP root with sibling Common and the measured
libraries/toolchain. These are unaccepted, source-bound candidate specifications;
all reviewed/accepted/certified flags remain false. Outputs must be fresh and
outside specs. Use the existing README.md for the original baseline and initial
assessment/native sequence; do not overwrite its historical outputs.

The fourteen interface templates in contracts/packages/tftp-client-flush-events/v2
are resolved, matched to actual declarations/definitions, removed from disposable
original-body views and imported as concrete ACSL. No earlier helper proof is an
accepted provider. Existing library models and unresolved helper obligations remain
explicit. The first refinement adds six quiet-state guarantees plus a guarded
state loop invariant/frame. The second changes only two guarded local-error loop
invariants. Both preserve all requirements and executable bodies, and introduce no
active progress or clock-equality premise.

```sh
python3 -B proof/frama-c/specs/runners/packages/tftp-client-flush-events/run_baseline.py --out /external/flush-events/baseline
python3 -B proof/frama-c/specs/runners/packages/tftp-client-flush-events/materialize.py --contracts proof/frama-c/specs/contracts/packages/tftp-client-flush-events/v2 --out /external/flush-events/base-v2
python3 -B proof/frama-c/specs/runners/packages/tftp-client-flush-events/prepare_loop_revision.py --assets /external/flush-events/base-v2 --annotation proof/frama-c/specs/runners/packages/tftp-client-flush-events/flush-loop.acsl.in --out /external/flush-events/assets-v2
python3 -B proof/frama-c/specs/runners/packages/tftp-client-flush-events/prepare_error_revision.py --assets /external/flush-events/assets-v2 --previous proof/frama-c/specs/runners/packages/tftp-client-flush-events/flush-loop.acsl.in --annotation proof/frama-c/specs/runners/packages/tftp-client-flush-events/flush-loop-v3.acsl.in --out /external/flush-events/assets-v3
python3 -B proof/frama-c/specs/runners/packages/tftp-client-flush-events/run_phase_final_v3.py --run /external/flush-events/baseline --assets /external/flush-events/assets-v3 --phase setup --out /external/flush-events/setup
python3 -B proof/frama-c/specs/runners/packages/tftp-client-flush-events/run_phase_final_v3.py --run /external/flush-events/baseline --assets /external/flush-events/assets-v3 --phase import --out /external/flush-events/import
python3 -B proof/frama-c/specs/runners/packages/tftp-client-flush-events/run_phase_final_v3.py --run /external/flush-events/baseline --assets /external/flush-events/assets-v3 --imports /external/flush-events/import --phase final-eva --out /external/flush-events/eva
python3 -B proof/frama-c/specs/runners/packages/tftp-client-flush-events/run_phase_final_v3.py --run /external/flush-events/baseline --assets /external/flush-events/assets-v3 --imports /external/flush-events/import --eva /external/flush-events/eva --phase final-wp --out /external/flush-events/wp
```

Close every capture before the next phase. The baseline uses 15-second diagnostic
limits and lacks later SDK/runtime capture; that gap is not repaired retroactively.
Substantive limits are 120 seconds wall time, one-second prover limits and one
analyzer/prover job. Full Frama/Opam/GCC/Python/transitive tool runtime, installed
shares, native headers and declared inputs are captured from each phase start.

The final schedule is 12 Eva contexts and 9 WP attempts: three controls, two
independent targets and four combined target/caller contexts. The first refined
pass retains five modular Flush caller checks against the same interface. Those
contract-relative results do not establish the target body. No helper closure,
termination, arbitrary backend/frame or active input-domain theorem is inferred
from finite entries or failed/empty exports.

Initial native execution uses actual no-RTOS, socket, empty UDP queue and libc
bodies. Two abort-only UDP-send boundaries stop before later clock/retry effects.
Native observations are retained across annotation-only revisions only after
strict preprocessing/token identity checks; they do not prove new ACSL clauses.
All five memory diagnostics, two deliberately false oracles and two excluded send
boundaries retain exact initial source locations/hashes.

validate_final_v3.py is a read-only replay reader with explicit --baseline,
--assets, repeated --phase/--sdk/--runtime/--label and fresh --out arguments. Labels
assess-eva, assess-wp, initial-native, refinement1-eva, refinement1-wp, final-eva,
and final-wp identify historical and final phases. It checks ordered argv, nonempty
successful exports, exact two/four-field goal keys, complete literal CSV rows,
actual native counts and first fault sites. It allows genuine solver variance;
failed/timeout exports remain diagnostics. Archive/test tooling is a separate
worker-history check, not required to reinterpret a fresh proof result.
