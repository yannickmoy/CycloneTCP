# autoIpChangeState: guarded requirements and callback boundary

This records the earlier attempt without an external callback assumption. See
[the subsequent explicitly assumed model](AUTO_IP_EXTERNAL_MODEL.md) for the
conditional Eva+WP result and current replay commands.


The declaration and definition now require writable context storage and an
initialized callback pointer. The context itself cannot be null: this function
writes its state fields before testing the callback. Network-context requirements
are guarded by the actual callback branch:

```c
requires context->stateChangeEvent == \null ||
   \initialized(&context->netContext);
requires context->stateChangeEvent == \null ||
   \valid(context->netContext);
```

The contract also requires an initialized interface argument and null-or-object
pointer when it is passed to the callback, and a valid function pointer when a
callback is present. No requirement forces the callback to be null.

For the selected no-RTOS clock configuration (`__linux__`, `__FreeBSD__` and
`_WIN32` undefined), the entry contract explicitly requires initialization of
`systemTicks` and the separation hypothesis reported by the Typed model:

```c
requires \separated(context + (..), &systemTicks);
```

The `no_callback` behavior has a precise four-field write frame and `\from`
dependencies, postconditions for timeout/state/reset count and initialization of
the timestamp, and no program exit. The termination guarantee is conditional on
no callback. The `callback` behavior deliberately leaves effects and termination
open. Other platform clock implementations retain the conservative specification.

The runner includes and inlines the **real** `osGetSystemTime`, `netLock`,
`netUnlock`, `osAcquireMutex` and `osReleaseMutex` bodies. It adds no replacement
clock or lock stubs. The no-RTOS lock bodies are empty in the actual dependency;
this configuration does not establish RTOS concurrency behavior.

## Result

The full function remains **unresolved**. The normal independent and combined
runs stop on `Unknown callee` and missing `calls` specifications for
`context->stateChangeEvent`. An unsupported `\valid_function` warning is also
present, but that warning alone is not the reason for rejecting the proof.

Propagating entry requirements is sufficient only for unchanged values before
an intervening unknown call. After the callback, `context` might have been freed
or `context->netContext` changed. The later `netLock` therefore needs a callback
contract preserving the context's lifetime and an initialized, valid network
context pointer. A function-pointer validity requirement does not specify those
effects. The callback comes from application-supplied settings; no concrete
registered implementation was found in the repository.

Eva reports 10 Valid, 22 Dead and two Unknown target properties. The callback
branch is dead in its generated entry context, so those results do not validate
registered callbacks. The two Unknown values concern state/timeout postconditions.

A separate `-wp-bhv no_callback` diagnostic closes **15/15 selected obligations**
(14 report entries and one trivial unreachable obligation), all by Qed. These are
only the no-callback postconditions and write-frame clauses. This selection omits
default RTE obligations and the callback behavior; it is **not a complete function
or RTE proof**. The Typed separation warning remains printed, with exactly the
same condition now stated explicitly as a precondition. No global proof count
is increased. Dependency (`\from`) clauses were reviewed against the body;
WP does not independently certify them.

Native executable-baseline and input-integrity checks passed. Production changes
are ACSL only. The [source-bound result](auto-ip-change-state-results.json) and
[incremental patch](auto-ip-change-state.patch) preserve the scope and evidence.

## Replay and GUI

From the CycloneTCP root, choose a fresh directory:

```sh
python3 proof/frama-c/codebase/verify_codebase.py \
  --all-codebase --individual \
  --selection-file proof/frama-c/codebase/auto-ip-change-state-selection.json \
  --out proof/frama-c/codebase/out-auto-ip-change-state-replay \
  --jobs 1 --prover-jobs 3 --wall-timeout 120 --timeout 3 \
  --eva-timeout 60 --context-wp-timeout 90 \
  --contract-interfaces --context-after-proved
```

Investigate the full Eva+WP attempt:

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-auto-ip-change-state-final/ipv4__auto_ip_misc.c/autoIpChangeState/eva/autoIpChangeState/combined/command.txt
```

The outer `autoIpChangeState/command.txt` selects independent WP. To reproduce
only the narrow no-callback diagnostic, use its separately saved command:

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-auto-ip-change-state-no-callback-final/command.txt
```

Do not confuse that behavior-filtered view with the full-function attempt.
Regenerate saved Eva states after source changes.
