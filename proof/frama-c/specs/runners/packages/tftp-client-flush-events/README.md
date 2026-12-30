# TFTP FlushFile / ProcessEvents investigation

This package preserves original executable bodies and publishes candidate ACSL
Importer templates. It is not a certificate. Shared canonical integration and
acceptance remain coordinator-owned; reviewed/accepted/certified stay false.

Run from the intended CycloneTCP root, with sibling Common and the measured
libraries/toolchain available. All output paths must be fresh and outside specs.

```sh
python3 -B proof/frama-c/specs/runners/packages/tftp-client-flush-events/run_baseline.py --out /external/flush-events/baseline
python3 -B proof/frama-c/specs/runners/packages/tftp-client-flush-events/materialize.py --out /external/flush-events/assets
python3 -B proof/frama-c/specs/runners/packages/tftp-client-flush-events/run_phase_v4.py --run /external/flush-events/baseline --assets /external/flush-events/assets --out /external/flush-events/setup --phase setup
python3 -B proof/frama-c/specs/runners/packages/tftp-client-flush-events/run_phase_v4.py --run /external/flush-events/baseline --assets /external/flush-events/assets --out /external/flush-events/import --phase import
python3 -B proof/frama-c/specs/runners/packages/tftp-client-flush-events/run_phase_v4.py --run /external/flush-events/baseline --assets /external/flush-events/assets --imports /external/flush-events/import --out /external/flush-events/eva --phase assess-eva
python3 -B proof/frama-c/specs/runners/packages/tftp-client-flush-events/run_phase_v4.py --run /external/flush-events/baseline --assets /external/flush-events/assets --imports /external/flush-events/import --eva /external/flush-events/eva --out /external/flush-events/wp --phase assess-wp
python3 -B proof/frama-c/specs/runners/packages/tftp-client-flush-events/run_phase_v4.py --run /external/flush-events/baseline --assets /external/flush-events/assets --out /external/flush-events/native --phase native
```

Close and inspect every capture before the next phase. The baseline uses fixed
15-second diagnostic limits and lacks the SDK/full-runtime capture of subsequent
phases. Parsing/native syntax success is not a proof. Substantive limits are
120 seconds wall time, one-second prover limits and one analyzer/prover job.
The outer wrappers retain every installed share file, full Frama/Opam/GCC/Python
runtime and resolved native/transitive ELF inputs, as well as native SDK headers.

The fourteen candidate interfaces are resolved under the measured profile,
matched to declarations/definitions, removed from disposable original-body views,
then imported as concrete ACSL. No earlier helper result becomes a certificate.
Source/contract lookup precedes generation; nine retained selected interfaces and
external model/backend contracts remain dependency boundaries. Actual no-RTOS
ResetEvent/WaitForEvent bodies are selected with fresh guarded candidates.

FlushFile's NULL and nonactive state exits preserve unused storage and readonly
contexts. Its active domain remains incomplete. ProcessEvents requires the
reached socket field and count storage; its NULL-socket contract is conditional.
General backend/storage/alias/callback/progress obligations remain open. No
whole-context initialization or clock-equality premise is supplied.

Native tests retain actual socket/UDP empty-queue/no-RTOS helpers. Normal returns
cover NULL/invalid socket errors, inactive/future/exhausted-retry states, actual
WriteFile/ReadFile waiting calls, and all 16-bit Flush ACK block values with finite
size boundaries. Retry-send and nonNULL Flush send paths stop at named abort-only
backend exclusions; they do not observe later retry timestamp/count updates or
network progress. The two actual volatile samples remain distinct in source and
formal obligations. No normal-return backend is substituted.

Final independent and Eva→WP passes are separate fresh processes on one unchanged
positive source/contract snapshot. The final combined selection explicitly names
the target and entry wrapper. All incomplete/failed/empty JSON exports remain
nonpositive, with exact four-field identities, unique two-field keys and literal
seven-column CSVs retained. The final read-only validator uses explicit phase,
assets, baseline and output paths; it does not rerun proofs or tests.

The final v2 snapshot changes no preconditions. It adds six explicit quiet-state
guarantees and a guarded loop invariant/frame to FlushFile. Reproduce v2 with:

```sh
python3 -B proof/frama-c/specs/runners/packages/tftp-client-flush-events/materialize.py --contracts proof/frama-c/specs/contracts/packages/tftp-client-flush-events/v2 --out /external/flush-events/assets-v2-base
python3 -B proof/frama-c/specs/runners/packages/tftp-client-flush-events/prepare_loop_revision.py --assets /external/flush-events/assets-v2-base --annotation proof/frama-c/specs/runners/packages/tftp-client-flush-events/flush-loop.acsl.in --out /external/flush-events/assets-v2
```

Run fresh setup/import with `run_phase_final.py`, these v2 assets and fresh output
paths. Then run `--phase final-eva`, followed by `--phase final-wp --eva` pointing
to the completed final Eva output, both with `--imports` pointing to the new
import output. The fixed final schedule has12 Eva contexts and14 WP attempts:
three controls, five Flush modular callers, two independent targets and four
combined target/caller contexts. Incomplete helper and active-domain obligations
remain explicit. Native is retained from the initial executable view after final
native preprocessing/token identity audit; no postcondition is validated by that
identity check.
