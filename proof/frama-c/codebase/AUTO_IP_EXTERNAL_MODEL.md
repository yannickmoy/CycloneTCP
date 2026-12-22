# autoIpChangeState: explicitly assumed external callback

With the external callback model enabled, the constructed Eva+WP run has
**44/44 target properties Valid** and **39/39 WP goals proved** (all Qed).
Both the null-callback path and the modeled non-null callback path are reachable.
All nine wrapper call preconditions are Valid. This is a **conditional,
context-scoped result**, not a verification of application callback code.

Fresh independent WP proves **70/72 goals**. Its two remaining obligations use
`\valid_function`, which Frama-C 33 WP does not implement. Eva proves these checks
in the constructed context. No unconditional or cumulative codebase proof count
has been increased.

## Assumption and annotations

The model in [auto_ip_callback.h](../models/auto_ip_callback.h) declares a named
external function with no body for independent WP:

```c
/*@
   requires \valid(context);
   terminates \true;
   exits \false;
   assigns context->state;
   allocates \nothing;
   frees \nothing;
*/
extern void proofAutoIpStateChangeCallback(AutoIpContext *context,
   NetInterface *interface, AutoIpState newState);
```

The header and definition of `autoIpChangeState` include this entry restriction:

```c
requires context->stateChangeEvent == \null ||
   context->stateChangeEvent == proofAutoIpStateChangeCallback;
```

A comment directly above the requirement explains that application code is
unavailable, that the named target represents an **assumed** contract, and that
callers must establish the pointer restriction. The original indirect call has
`calls proofAutoIpStateChangeCallback;`. No executable production C was changed.

The model is explicitly selected by the target's `model_headers` setting. Its
header defines `FRAMAC_AUTO_IP_CALLBACK_MODEL`; the dependent ACSL clauses are
conditional on that macro. Without the model, the previous conservative callback
contract remains. The ordinary native build never includes the model header.
Merely matching the callback's C type does not establish this contract.

Under the model, the callback behavior has a four-field caller frame and preserves
the updated timeout, zero retransmission count and initialized timestamp.
Termination and normal return are guaranteed in the selected no-RTOS profile.
The callback may change the state arbitrarily: its behavior deliberately does
**not** promise `context->state == newState`. The real no-RTOS clock and lock
bodies are included and inlined. RTOS/concurrent execution is outside this result.

## Eva abstraction and coverage

The assumed frame does not restrict reads or value dependencies. No artificial
`\from` clause was added. Eva normally needs dependencies for a specification-only
callee; the installed version's missing-dependency fallback assumes `\from
\nothing`, which would add an unjustified restriction. See the
[Frama-C explanation of missing assigns/from](https://www.frama-c.com/value-eva/gui/tutorial/2017/03/17/A-simple-Eva-tutorial-part-2.html).

Instead, Eva alone includes the explicitly labeled
[abstract callback body](../models/auto_ip_callback_eva.c), which uses
`Frama_C_make_unknown` on the complete representation of `context->state`.
It overapproximates every resulting state value while preserving other production
storage. The builtin's entropy bookkeeping is model-only. This is not a discovered
or verified application implementation; independent WP sees only the declaration.

The [entry context](contexts/auto_ip_change_state.c) uses separate initialized
local context/network/interface storage, arbitrary scalar `newState` and `delay`,
null or local interface, and null or modeled callback. The trace shows the callback
returning with arbitrary state, then the caller returning with both callback
choices represented. Eva alone reports 33 Valid and three Unknown target
properties (relational postconditions); WP completes these and the additional
frame/termination obligations. No target property is Dead or Unknown after WP.
Other aliasing and storage arrangements are not covered by this Eva result.

## Evidence and retained limitations

The [source-bound result](auto-ip-external-model-results.json) preserves input and
output hashes, tool versions, raw statuses and the scoped review. The
[incremental patch](auto-ip-external-model.patch) includes annotations, models,
context, runner support and tests. Native executable-baseline and final input
integrity checks passed; 25 policy/interface/status tests passed. GUI launch
preparation and reverse patch checking also passed.

The generic runner still reports independent WP as `blocked` on degenerated
unsupported function-validity goals. A separate completed diagnostic, without
that early abort, establishes the 70/72 count. Its two remaining goal IDs are:

- `typed_autoIpChangeState_assert_rte_pointer_value` (callback null test).
- `typed_autoIpChangeState_assert_rte_pointer_value_2` (indirect call).

The raw combined status remains `unproved` solely because WP prints memory-model
hypotheses; no target goal remains unproved. The scoped review accounts for each:

- Separation of context storage from `systemTicks` is already an explicit target
  precondition, Valid at the harness call.
- Separation of context/state from `Frama_C_entropy_source` concerns only the Eva
  abstraction and holds for the separately allocated local context. Its callback
  contract remains an assumption; the abstraction is not claimed certified by WP.

These warnings were retained, not globally suppressed. Unsupported alignment and
function-validity checks are Valid by Eva in this entry context. Skipped inlined
statement specifications do not replace the real clock/lock bodies. An unrelated
function-pointer conversion warning in `netInit` is outside the selected function.
Application callback safety, its frame, termination and lifetime behavior still
need separate verification when a concrete implementation becomes available.

WP repeats a call-point goal name across the default, callback and no-callback
behaviors. The report checker now distinguishes `(goal, behavior)` while still
rejecting duplicate obligations within a behavior and incomplete schedules.
Successful runs with declared external assumptions receive separate conditional
statuses rather than ordinary `proved` / `context_proved` classifications.

## Replay and GUI

From the CycloneTCP root, rerun into a fresh output directory:

```sh
python3 proof/frama-c/codebase/verify_codebase.py \
  --all-codebase --individual \
  --selection-file proof/frama-c/codebase/auto-ip-change-state-selection.json \
  --out proof/frama-c/codebase/out-auto-ip-external-model-replay \
  --jobs 1 --prover-jobs 3 --wall-timeout 120 --timeout 3 \
  --eva-timeout 60 --context-wp-timeout 90 \
  --contract-interfaces --context-after-proved
```

This selects the model automatically from `targets.json`. The nonzero runner exit
reflects the retained limitations above. Inspect the completed Eva+WP result in
the same saved setting:

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-auto-ip-external-model-final/ipv4__auto_ip_misc.c/autoIpChangeState/eva/autoIpChangeState/combined/command.txt
```

For the completed independent diagnostic:

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-auto-ip-external-model-independent-diagnostic/command.txt
```

All commands retain the local string model and the Alt-Ergo/Z3/CVC5 portfolio.
Regenerate saved Eva states after changing sources, contracts or models. Raw `out-*`
artifacts are ignored by Git; the model, context, result and replay documentation
are suitable for version control.
