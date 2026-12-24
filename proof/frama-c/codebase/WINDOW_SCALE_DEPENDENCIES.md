# TCP window-scale dependency follow-up

`socketAllocate` previously ended Eva with a missing-`\from` error when using
the imported contract of `tcpComputeWindowScaleFactor`. The helper writes
`rcvWndShift` from a loop whose count depends on `rxBufferSize`.

The annotation-only change specifies the output dependency, including the buffer
size as an indirect control dependency, termination, no abnormal exit, and an
initialized output. When window scaling is disabled, the helper writes nothing;
its contract now expresses that branch separately. Existing validity and input
initialization requirements are retained. No executable C was changed.

## Checked results

- **Helper, independent WP:** all **17 report obligations** pass, including RTE,
  initialization, frame, output initialization and loop-variant obligations.
- **Helper, Eva+WP:** all **13 target properties** are Valid, with **7 WP report
  obligations** discharged. This is the generated one-socket entry context, not
  every memory shape allowed by the contract.
- **Dependency validation:** a separate source-based `-from-verify-assigns` run
  reports both the helper's assigns and from clauses Valid in that entry context.
  WP success alone is not being presented as validation of dependencies.
- **Caller:** Eva now completes without the missing-`\from` error. `socketAllocate`
  remains deferred because `tcpGetDynamicPort`, `udpGetDynamicPort` and
  `tcpKillOldestConnection` still lack explicit write-effect contracts.

The focused runner completed its native executable-equivalence, input and evidence
checks. The final checkpoints were revalidated after the follow-up diagnostics.
These results are separate from the active frozen broad sweep and do not change
its counts. The helper's earlier broad result already had green WP obligations
but was classified as an unreviewed target; this is a strengthened-contract
reproof and review, not a wholly new function proved for the first time.

The disabled configuration passes native syntax checking. Frama-C parsing of the
whole translation unit is blocked by an existing, separate `tcpIsDuplicateAck`
contract that references `sndWndShift` when that field is absent. No proof of the
disabled profile is claimed. An initial command-line `-D` probe was overridden by
the included proof configuration; the retained `disabled-final/config/net_config.h`
instead undefines and resets the option after including that configuration.

## Replay

From the project root, with the recorded toolchain on PATH:

```sh
python3 proof/frama-c/codebase/verify_codebase.py \
  --all-codebase --individual \
  --functions tcpComputeWindowScaleFactor socketAllocate \
  --jobs 1 --prover-jobs 1 --timeout 5 --wall-timeout 60 \
  --diagnostic-wall-timeout 20 --eva-timeout 20 --context-wp-timeout 45 \
  --eva-before-wp --eva-gate-wp --contract-interfaces --context-after-proved \
  --string-model local-no-non-escaping \
  --out proof/frama-c/codebase/out-window-scale-replay
```

The runner returns 1 because the caller remains unresolved. Use a fresh output
directory for a new attempt, or `--resume` with exactly matching inputs/settings.

Open the saved combined helper attempt in the GUI:

```sh
python3 proof/frama-c/gui.py proof/frama-c/codebase/out-window-scale-dependencies/final/core__tcp_misc.c/tcpComputeWindowScaleFactor/eva/tcpComputeWindowScaleFactor/combined/command.txt
```

For independent WP, use the helper's outer `command.txt` instead. For the caller's
remaining Eva issues, use
`out-window-scale-dependencies/final/core__socket_misc.c/socketAllocate/eva/socketAllocate/command.txt`
under the same `proof/frama-c/codebase` directory.

The [incremental patch](window-scale-dependencies.patch) and
[source-bound result record](window-scale-dependencies-results.json) are versioned;
large logs and saved states are in the ignored `out-window-scale-dependencies`.
That directory also retains diagnostic attempts. In particular, a From experiment
loaded a saved state and inherited its report export path, overwriting an earlier
report. The affected `first` run is explicitly diagnostic; `final` is the clean,
revalidated record. The final From check starts from source and exports separately.
