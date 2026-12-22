# Targeted retry after the all-function contracts

This experiment keeps production C and its annotations fixed. It retries
**16 previously unproved callers** affected by new explicit write frames and
**21 transitive callee candidates**, rather than repeating the entire codebase.
The [selection](targeted-contract-selection.json) contains 37 exact inventory
IDs; the [plan](targeted-contract-plan.json) records the caller/callee dependency
edges. Outcomes and their limitations are recorded in
[targeted-contract-results.json](targeted-contract-results.json).

Final outcomes across the 37 functions are **one accepted proof**, **one
conditional caller success**, **22 wall timeouts**, **ten tool errors** and
**three model-warning blockers**. Independently, **12 of 21** callee candidates
close the selected frame/exit/termination checks. Production annotations and
executable C are unchanged.

## Selection and proof settings

All four previously unproved, already-contracted callers of newly framed
callees are included: `ipv4CheckFragOverlap`, `ipv4InsertHole`,
`ipv6CheckFragOverlap` and `ipv6InsertHole`. The other twelve callers sample
CoAP, IP checksums, IPv6 address selection, IGMP/MLD, LLDP, Modbus and MQTT-SN.
The selection includes the transitive new frame dependencies, such as
`netBufferAt`, instead of assuming their frames have been verified.

The full RTE attempts use the existing per-file feature profiles, the local
string model without `non_escaping`, Eva before WP, and the Qed/strategy,
Alt-Ergo, Z3 and CVC5 portfolio. Independent WP has a 60-second wall limit and
five seconds per prover goal. Eva has ten seconds; the additional WP run loading
the saved Eva state has thirty seconds. Existing reviewed target settings,
including memory models and inlining, are retained.

Separately, every selected new callee gets a frame/exit/termination-only check.
These initially use the Bytes model; unsuccessful checks are retried with Typed.
They use Qed, Alt-Ergo, Z3 and CVC5, five seconds per goal and sixty seconds per
function. A successful JSON report is insufficient: nonzero process exits,
substantive model warnings and incomplete reports remain failures. In particular,
Bytes can emit some valid goals and subsequently abort on a bit-field.

Frame-only successes do not establish RTE safety, caller preconditions,
initialization, postconditions or termination when the specification says
`terminates \false`. Each success may still assume its own callee contracts.
The records keep these distinct from independent full-contract and generated
entry-context results. No target is automatically marked reviewed by this retry.

## Conditional caller success

`ipCalcUpperLayerChecksum` changes from historical `unproved` to
`unreviewed_target`: its independent WP run closes **15/15 goals**, including
three RTE goals, with no blocking warnings. Its generated Eva-context check also
succeeds. The caller assumes the new read-only contract of `ipCalcChecksum`;
that callee's RTE and frame checks remain incomplete. In particular, its
candidate contract does not yet express the readable, initialized input-byte
requirements needed by the implementation. The caller result is therefore kept
conditional and is not promoted into the accepted independent proof total.

## Accepted constant-return helper

`mqttSnParsePingResp` is newly accepted. Its body only returns `NO_ERROR` and
never accesses its argument: there are no memory accesses, arithmetic operations,
calls or loops requiring RTE guards. The primary run proved its sole scheduled
`assigns` goal but rejected the missing RTE coverage. After reviewing the body,
its entry in [targets.json](targets.json) explicitly allows zero RTE guards for
this function alone. A fresh replay then passes the normal acceptance checks.

This raises the cumulative independent count from **349 to 350**. It is a small
constant-return helper proof, not validation of MQTT-SN message parsing. Its
Eva-context result is not counted again, and the conditional checksum caller is
not imported into either cumulative success category.

```sh
python3 proof/frama-c/codebase/verify_codebase.py --dirs mqtt_sn \
  --functions mqttSnParsePingResp --individual \
  --out proof/frama-c/codebase/out-targeted-contract-reviewed \
  --jobs 1 --wall-timeout 60 --timeout 5 --eva-timeout 10 \
  --context-wp-timeout 30
```

## Replay and GUI

From the CycloneTCP root:

```sh
python3 proof/frama-c/codebase/verify_codebase.py \
  --all-codebase --individual \
  --selection-file proof/frama-c/codebase/targeted-contract-selection.json \
  --out proof/frama-c/codebase/out-targeted-contract-retry \
  --jobs 3 --wall-timeout 60 --diagnostic-wall-timeout 60 --timeout 5 \
  --eva-timeout 10 --context-wp-timeout 30
```

Use a new output directory when preserving a previous run. A nonzero runner
exit is expected while selected proofs remain incomplete. For independent WP:

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-targeted-contract-retry/ipv4__ipv4_frag.c/ipv4InsertHole/command.txt
```

For WP loading the saved Eva state, with the same generated entry context:

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-targeted-contract-retry/ipv4__ipv4_frag.c/ipv4InsertHole/eva/ipv4InsertHole/combined/command.txt
```

The saved Eva state must exist; regenerate the run after moving the checkout.
The GUI's outer resource budget differs from the batch runner, as explained in
the [GUI guide](../GUI.md). The supplemental frame and Qed command arrays are
also retained in the result record, with their local logs under ignored
`out-targeted-contract-*` directories.

## Findings to address before a wider retry

1. **Open-ended byte frames can prevent WP from generating goals.** Calls whose
   output is a local scalar can trigger `Invalid infinite range` for generated
   clauses such as `assigns ((char *)output)[..]`. Parsing alone did not detect
   this problem. Prefer typed scalar/field frames where possible and explicit
   finite ranges for buffers. A finite allocation-block formulation removes this
   particular frontend error in an isolated probe; it still leaves initialization
   and frame obligations and is not a generally verified replacement.
2. **Read-only frames do not specify lookup results.** The fragment routines need
   validity, initialization and writable-result properties tied to the actual
   multi-part-buffer representation. Their linked-list traversals also need
   structural and termination hypotheses; no acyclicity assumption was invented.
3. **Input and output contracts remain missing.** Many new candidates specify
   effects but have no validity/initialization preconditions or postconditions
   guaranteeing initialized outputs. These cannot be supplied by longer solver
   timeouts alone.
4. **Memory models and loop frames still matter.** Typed union-model warnings,
   Bytes bit-field limitations, and missing loop write frames remain separate
   blockers. `netBufferAt` needs a loop frame even though its intended function
   frame is read-only. Switching memory models can expose ordinary unresolved
   validity goals after removing a model warning.

The prior outcomes are historical runs, not a controlled same-budget A/B test
with the new contracts removed. A change of status therefore is not by itself a
measurement of the contracts' performance benefit.

The standalone [range probe](contract_range_probe.c) reproduces the WP frontend
error without networking dependencies:

```sh
frama-c -machdep x86_64 proof/frama-c/codebase/contract_range_probe.c \
  -then -wp -wp-model Bytes -wp-fct call_open -wp-rte \
  -rte-initialized call_open -wp-prover qed
```

Replacing both occurrences of `call_open` with `call_finite` removes that error
and closes three of five Qed goals. Initialization and a frame obligation remain.
The external callee contracts in this probe are assumptions; it is a translation
diagnostic, not a full implementation proof.

## Caller outcomes

These are the fixed-budget primary runs; supplemental Qed/model diagnostics
are retained separately. `unreviewed_target` is a conditional success.

| Caller | Historical outcome | Independent WP retry | Saved-Eva WP |
|---|---|---|---|
| `coapClientMatchResponse` | `blocked` | `wall_timeout` | `timeout` |
| `coapClientGetPayload` | `blocked` | `tool_error` | `unavailable` |
| `coapClientGetType` | `blocked` | `tool_error` | `unavailable` |
| `ipCalcUpperLayerChecksum` | `unproved` | `unreviewed_target` | `context_proved` |
| `igmpHostGetRetransmitStatus` | `wall_timeout` | `wall_timeout` | `timeout` |
| `ipv4CheckFragOverlap` | `wall_timeout` | `wall_timeout` | `timeout` |
| `ipv4InsertHole` | `wall_timeout` | `wall_timeout` | `unproved` |
| `ipv6CheckFragOverlap` | `wall_timeout` | `wall_timeout` | `timeout` |
| `ipv6InsertHole` | `wall_timeout` | `wall_timeout` | `unproved` |
| `ipv6SelectSourceAddr` | `blocked` | `blocked` | `blocked` |
| `lldpGetTlv` | `wall_timeout` | `tool_error` | `tool_error` |
| `lldpMibGetLldpMessageTxInterval` | `blocked` | `tool_error` | `unavailable` |
| `mldNodeGetRetransmitStatus` | `wall_timeout` | `wall_timeout` | `timeout` |
| `modbusClientCheckResp` | `blocked` | `tool_error` | `unavailable` |
| `mqttSnClientProcessConnAck` | `blocked` | `tool_error` | `unavailable` |
| `mqttSnClientProcessPingResp` | `blocked` | `wall_timeout` | `unproved` |

All six caller tool errors report `Invalid infinite range` in a generated
byte frame. The blocked IPv6 source-selection run reports a Typed union-model
warning; a supplemental Bytes attempt exhausts its shorter diagnostic budget.
The eight wall timeouts are not claims of a runtime defect.
