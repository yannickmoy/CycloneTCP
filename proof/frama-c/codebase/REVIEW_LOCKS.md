# No-RTOS lock and socket review

Seventeen functions now have checked independent WP and generated-context Eva+WP
results with the actual selected no-RTOS mutex bodies available. No executable C
or production contract was changed in this batch; proof targets link the pinned
`Common/os_port_none.c`, include `core/net.c` where needed, and inline the reached
lock implementations. `socketSetTxBufferSize` also uses the actual `tcpGetState`.

The earlier `netLock`/`netUnlock` Eva failures came from missing
`osAcquireMutex`/`osReleaseMutex` definitions. In the selected implementation these
functions are empty. This proves safety under the existing validity contracts;
it does not establish mutual exclusion or verify another RTOS backend.

The related socket bodies were inspected individually, including nullable/error
branches, DSCP/PCP bounds, bit flags, size clamps and initialized field reads.
VLAN, VMAN, TCP and keep-alive implementations remain enabled in the selected
profile. The nonempty RTE coverage checks remain active for these callers.

`socketSetDscp` initially retained one independent signed-shift goal after
inlining, although its combined proof passed. A separate clean retry with the
existing `CoreShift` tactic proved all 20 report obligations without modifying
the C expression, adding a precondition or suppressing a warning. The other
sixteen independent results come from the completed expanded batch. Records keep
these two runs distinct.

The [source-bound results](review-locks-results.json) retain per-function counts,
commands, input hashes, both attempts and the final outcome for each function.
The [incremental patch](review-locks.patch) changes only the proof target settings.
All seventeen entries are linked from the investigation queue; the original broad
sweep and cumulative historical counts are unchanged.

## Replay

From the project root, with the recorded toolchain on PATH:

```sh
python3 proof/frama-c/codebase/verify_codebase.py \
  --all-codebase --individual \
  --selection-file proof/frama-c/codebase/review-locks-selection.json \
  --jobs 1 --prover-jobs 1 --timeout 5 --wall-timeout 60 \
  --diagnostic-wall-timeout 20 --eva-timeout 20 --context-wp-timeout 45 \
  --eva-before-wp --eva-gate-wp --contract-interfaces --context-after-proved \
  --string-model local-no-non-escaping \
  --out proof/frama-c/codebase/out-review-locks-replay
```

Use a new output directory. The current target settings use `CoreShift` for DSCP.
To inspect its final combined attempt in the GUI:

```sh
python3 proof/frama-c/gui.py proof/frama-c/codebase/out-review-locks/dscp-final/core__socket.c/socketSetDscp/eva/socketSetDscp/combined/command.txt
```

Use the outer function `command.txt` for independent WP. The other sixteen saved
attempts are under `out-review-locks/expanded-final` using the usual
`source__file.c/function` directory pattern.
