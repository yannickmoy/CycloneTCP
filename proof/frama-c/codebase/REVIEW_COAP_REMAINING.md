# CoAP parser, caller and enabled-feature review

Twelve fresh attempts include actual parser callees and enable Observe in the
server proof profile. With the token-context repair and caller/callee follow-ups,
all twelve now have reviewed context results: three also have complete independent
proofs, and nine remain context-only. Production executable tokens are unchanged.

| Function | Independent WP report | Combined WP report | Reviewed outcome |
|---|---:|---:|---|
| `coapClientGetMaxBlockSize` | 3/3 | 1/1 | Independent and context |
| `coapServerGetDefaultSettings` | 34/34 | 16/16 | Independent and context |
| `coapServerSetNotificationType` | 42/42 | 40/40 | Independent and context |
| `coapClientMatchResponse` | Wall timeout | 39/39 | Context only |
| `coapClientGetType` | 17/17 modular | 11/11 | Context only; callee independent proof incomplete |
| `coapParseMessageHeader` | 31/34 | 15/15 | Context only |
| `coapGetType` | 12/14 | 4/4 | Context only |
| `coapParseOption` | Wall timeout | 354/354 | Context only |
| `coapClientGetPayload` | 23/23 modular | 513/513 with callees | Context only |
| `coapParseOptions` | 62/62 modular | 416/416 with callee | Context only |
| `coapGetPayload` | 108/109 | 496/496 with callees | Context only |
| `coapCompareToken` | Wall timeout | 6/6 in follow-up | Context only after flexible-array context repair |

Goal totals alone do not decide these outcomes. The accepted context cases have
all target-body properties Valid and no Unknown/Invalid reached callee property
in raw Eva. `coapClientGetType` calls the actual `coapGetType` body; its modular
independent report does not establish that callee's universal contract proof.
`coapClientMatchResponse` validates `coapCompareToken` only in its particular
caller context, with the local standard `memcmp` specification trusted. This
does not validate the separate generated entry for `coapCompareToken`.

The three payload/options callers initially had green target reports but retained
checks inside `coapParseOptions` or `coapParseOption`: validity, pointer values,
initialization, loop invariants and postconditions. The follow-up below closes
these checks in each caller's context; their independent callee proofs remain open.

## Enabled notification behavior and dependencies

The former notification profile selected only `ERROR_NOT_IMPLEMENTED`. The proof
runner now explicitly enables `COAP_SERVER_OBSERVE_SUPPORT` for server units.
The actual notification setter checks a null observer and invalid type, then
writes `observer->type`. Its new declaration/definition contracts distinguish
all three behaviors, require writable storage only on the writing branch, give
bounded effects and dependencies, and guarantee the initialized output on success.
The disabled feature retains its own constant-return contract.

Both feature settings compile and parse, and their compiled specifications and
bodies were inspected. The guards are inside the ACSL comment; the executable
baseline checker is unchanged. The source patch adds two preconditions, twelve
postconditions, eight net function frames, ten dependency clauses, six behaviors,
six assumptions, two complete/disjoint declarations each, and two net termination
and exit clauses each across the C/header pair. Counts include both configurations.

A From context with one non-null call over arbitrary types initially left a frame
and dependency Unknown. Splitting that call into valid-type and invalid-type
branches preserves the input domain and gives From separate call sites. With the
null call retained, all thirteen target properties are Valid, including two frame
and four dependency clauses. All three return values are reached. The harness
uses one static observer with arbitrary initial type; other storage arrangements
are outside this dependency check. No other dependency contract is certified by
this batch.

## Actual bodies and remaining model limits

The default-settings proof includes the real no-RTOS `OS_TASK_DEFAULT_PARAMS`
definition and enables both DTLS and Observe fields. The block-size helper's
compiled body assigns `COAP_BLOCK_SIZE_1024`; its return initialization, range
postcondition and frame are proved. Other maximum-message-size configurations
are not inferred proved from this run.

Existing parser contexts initialize packet bytes and cover lengths from zero to
`COAP_MAX_MSG_SIZE`, with separate outputs. Client wrappers also exercise null
arguments. They do not cover every contract-allowed buffer size, alias or layout.
The original generated token-comparison entry lacked adequate initialized trailing
token storage. The [follow-up record](coap-token-context-results.json) and
[context patch](coap-token-context.patch) replace it with two initialized local
arrays of `sizeof(CoapMessageHeader) + 15` bytes. Arbitrary header/token bytes
cover all four-bit lengths 0..15, including values above the usual protocol limit
of eight. Separate-buffer and same-pointer calls are included; shifted overlaps
and other storage arrangements are excluded.

That follow-up has **6/6 combined WP goals**, **16/16 target properties Valid**,
and **14/14 wrapper preconditions Valid**. All four `memcmp` requirements are
Valid and no raw Eva property is Unknown; all thirteen statements are reached.
Independent WP still times out. Standard `memcmp` remains a trusted library model.

Independent header/type proofs retain Typed-model validity/initialization goals
at byte-buffer casts. **Bytes is not a successful workaround here:** it rejects
bitfields and aborts even when its report lists all scheduled goals as Valid.
Those reports are rejected. Region encounters the already documented
[string-axiom error](../bugs/region-string-header/README.md).
The MatchResponse Bytes diagnostic reaches its wall limit and also logs the
unsupported-bitfield errors. No alternate-model experiment is accepted as proof.

Warnings on unrelated merged contracts, typed casts and flexible-array sizes are
retained for investigation. The global skipped alignment/function-pointer checks
are also retained; accepted target bodies make no indirect calls, and packed
header access is evaluated in the declared contexts.

## Evidence and replay

The [caller/callee record](coap-callee-context-results.json) preserves three later
Eva+WP runs. Each regenerates RTE and initialization checks for the entire reviewed
call chain before Eva, then selects every function in that chain for WP in the
saved state. Inputs and entry domains are unchanged. The reports prove:

- 416 goals for `coapParseOptions` and `coapParseOption` (41 + 375).
- 496 goals for `coapGetPayload` and its header/options parsers (65 + 15 + 41 + 375).
- 513 goals for `coapClientGetPayload` and that same chain (17 + 65 + 15 + 41 + 375).

Every selected body property and call precondition is Valid. Every original raw
Unknown has a matching Valid property, and no Unknown remains in the exported
reports. The unsupported `\aligned` warnings remain visible, while the actual
alignment properties are Valid; `LOAD16BE` expands to byte loads, not a dereference
through a `uint16_t *`. These are context proofs, not universal proofs of the callees.

[The result record](review-coap-remaining-results.json) preserves all twelve
initial outcomes, callee Unknown properties, scopes and input/evidence hashes.
The [incremental patch](review-coap-remaining.patch) contains the notification
contracts, enabled profile, regression test and added real translation units.
All seven source profiles compile/parse and match the approved executable baseline
after preprocessing. Nine feature-selection tests and 21 policy tests pass.

After these follow-ups the queue has 94 ordinary independent/context reviews, nine
ordinary context-only reviews, eleven conditional independent/context reviews,
seventeen conditional context-only reviews, 5,966 pending investigations and
516 pending scope/callee reviews. These source-bound records overlap older results;
the historical cumulative totals are unchanged.

For example, from the project root:

```sh
function=coapServerSetNotificationType
case_dir="proof/frama-c/codebase/out-review-coap-remaining/enabled/coap__coap_server_request.c/$function"
python3 proof/frama-c/gui.py "$case_dir/eva/$function/combined/command.txt"
```

Use the corresponding `source__file.c/function` directory for another entry.
The outer `command.txt` selects independent WP. Both forms were checked for the
eight accepted cases. Fresh batches use `review-coap-remaining-selection.json`
and the options from the [CoAP helper replay](REVIEW_COAP_ACCESSORS.md#evidence-and-replay),
with three workers and a fresh output directory. Current proof inputs intentionally
differ from older snapshots; preserve their historical hashes and records.

The token follow-up has its own saved state:

```sh
python3 proof/frama-c/gui.py proof/frama-c/codebase/out-review-coap-remaining/token-context/first/coap__coap_message.c/coapCompareToken/eva/coapCompareToken/combined/command.txt
```

Its independent GUI command is the outer function's `command.txt`. Both command
forms and the complete follow-up input/evidence manifests were checked separately.

Open the complete caller/callee proofs with:

```sh
python3 proof/frama-c/gui.py proof/frama-c/codebase/out-review-coap-remaining/options-callee-wp/wp-command.txt
python3 proof/frama-c/gui.py proof/frama-c/codebase/out-review-coap-remaining/coapGetPayload-callee-wp/wp-command.txt
python3 proof/frama-c/gui.py proof/frama-c/codebase/out-review-coap-remaining/coapClientGetPayload-callee-wp/wp-command.txt
```

Each directory also has `eva-command.txt` to regenerate the corresponding Eva
state with the same full call-chain RTE coverage. These commands were checked with
the GUI helper. The earlier batch's target-only `combined/command.txt` remains
historical evidence and does not reproduce this expanded callee proof by itself.
