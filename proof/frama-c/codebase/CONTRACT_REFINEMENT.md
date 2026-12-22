# Refining the targeted contracts

A subsequent [buffer-predicate refactoring](BUFFER_PREDICATES.md) replaces
repeated chunk conditions in `netBufferAt` and `ipv4FindHole`. Their latest
results remain 43/43 and 14/15 respectively; use that report for their newer
source hashes and GUI commands.

This refinement covers the 37-function selection from
[TARGETED_CONTRACT_RETRY.md](TARGETED_CONTRACT_RETRY.md): 16 callers and 21
callee dependencies. Contracts for 36 functions were refined; the already
reviewed constant-return `mqttSnParsePingResp` is replayed unchanged. This is
not a blanket claim about every function in the repository.


## Results

The final outcomes are **18/37 modular independent WP successes**, six completed
attempts with unproved goals, and 13 wall-clock timeouts. All selected translation
units pass native compilation, Frama-C parsing and the executable-baseline check.
The frozen-input checks also pass. The three inlining follow-ups pass the normal
coverage and report gates, not just the interactive prover display.

Of the 18 modular successes, **14 have their selected callee dependencies closed**.
One (`mqttSnParsePingResp`) was already counted: the other 13 raise the cumulative
accepted independent total from 350 to **363**. This additional dependency check
covers the selected cohort; it does not establish a composed whole-stack theorem
or verify the external/string-library models.

Four modular caller proofs remain conditional: `coapClientGetType`,
`coapClientGetPayload`, `coapParseOptions` and `ipCalcUpperLayerChecksum` still
rely on unresolved selected callees. They are excluded from the cumulative
independent total.

Two further targets close all their recorded generated-context Eva/WP properties:
`coapGetType` and `coapClientMatchResponse`. The first raises the cumulative
additional context-only total from two to **three**. The second still depends on
the unresolved `coapCompareToken` contract and is reported as conditional rather
than added to that total. The earlier generated-context success for
`ipv6GetAddrScope` is superseded by its independent inlining proof.

See [contract-refinement-results.json](contract-refinement-results.json) for
source/configuration hashes, tool versions, full per-function evidence, dependency
accounting and the separate primary/follow-up runs.

| Function | Independent WP outcome | Proved/scheduled goals |
|---|---|---:|
| `coapClientMatchResponse` | wall_timeout | incomplete run |
| `coapClientGetPayload` | proved, callee-conditional | 23/23 |
| `coapClientGetType` | proved, callee-conditional | 17/17 |
| `coapCompareToken` | wall_timeout | incomplete run |
| `coapGetPayload` | unproved | 80/81 |
| `coapGetType` | unproved | 12/14 |
| `coapParseMessageHeader` | wall_timeout | incomplete run |
| `coapParseOption` | wall_timeout | incomplete run |
| `coapParseOptions` | proved, callee-conditional | 54/54 |
| `ipCalcChecksum` | wall_timeout | incomplete run |
| `ipCalcUpperLayerChecksum` | proved, callee-conditional | 21/21 |
| `netBufferAt` | proved, selected callees closed | 43/43 |
| `igmpHostGetGroupRetransmitStatus` | proved, selected callees closed | 14/14 |
| `igmpHostGetRetransmitStatus` | proved, selected callees closed | 36/36 |
| `ipv4CheckFragOverlap` | wall_timeout | incomplete run |
| `ipv4FindHole` | unproved | 14/15 |
| `ipv4InsertHole` | wall_timeout | incomplete run |
| `ipv6CheckFragOverlap` | wall_timeout | incomplete run |
| `ipv6FindHole` | unproved | 14/15 |
| `ipv6InsertHole` | wall_timeout | incomplete run |
| `ipv6GetAddrScope` | proved, selected callees closed | 51/51 |
| `ipv6GetMulticastAddrScope` | proved, selected callees closed | 7/7 |
| `ipv6SelectSourceAddr` | wall_timeout | incomplete run |
| `lldpMgmtGetMsgTxInterval` | proved, selected callees closed | 10/10 |
| `lldpGetFirstTlv` | proved, selected callees closed | 17/17 |
| `lldpGetNextTlv` | wall_timeout | incomplete run |
| `lldpGetTlv` | wall_timeout | incomplete run |
| `lldpMibGetLldpMessageTxInterval` | unproved | 15/18 |
| `mldNodeGetGroupRetransmitStatus` | proved, selected callees closed | 14/14 |
| `mldNodeGetRetransmitStatus` | proved, selected callees closed | 36/36 |
| `modbusClientCheckResp` | wall_timeout | incomplete run |
| `modbusClientGetResponsePdu` | proved, selected callees closed | 20/20 |
| `modbusClientParseExceptionResp` | unproved | 19/21 |
| `mqttSnClientProcessConnAck` | proved, selected callees closed | 58/58 |
| `mqttSnClientProcessPingResp` | proved, selected callees closed | 21/21 |
| `mqttSnParseConnAck` | proved, selected callees closed | 19/19 |
| `mqttSnParsePingResp` | proved, selected callees closed | 1/1 |

## Annotation changes

- Specify valid readable/writable parameters, initialized fields and bounded
  input byte ranges. Preserve documented null/error paths in the CoAP wrappers
  and LLDP getter instead of excluding them with unconditional nonnull inputs.
- Guarantee initialized outputs on successful returns. Parser contracts also
  bound consumed lengths; `netBufferAt` guarantees readable returned extents,
  and conditionally propagates writable/initialized backing-buffer properties.
- Replace selected open-ended parameter frames with actual modified fields or
  outputs. Fragment insertion and overlap handling leave `assigns` unspecified
  where dynamic backing-store writes or drop/deallocation effects still need
  modeling. These omitted frames are not read-only guarantees.
- Add loop frames, bound/pointer/initialization invariants and decreasing
  variants to indexed loops and bounded parser/checksum scans. Fragment-hole
  searches have loop frames and validity invariants, but still need an ordered
  or acyclic list model before termination can be proved.
- Use bounded header-byte initialization rather than whole-structure
  initialization on CoAP's flexible-array header. The latter triggered an
  internal WP duplicate-definition error. Two explicit byte-initialization
  assertions provide proof cut points at header casts.

The change affects 36 production C/header files. Relative to the pre-refinement
snapshot, the lexical clause deltas (including header copies) are: 289
`requires`, 56 `ensures`, 25 loop invariants, 10 loop frames, eight loop variants
and two assertions added; nine function frames, nine `terminates` and seven
`exits` occurrences removed overall. Negative counts include removal of
redundant header contracts when a complete type is available only at the
function definition. These are source annotation counts, not proved goals.
Production noncomment C tokens are unchanged. The
[incremental patch](contract-refinement.patch) is against the pre-refinement
working-tree snapshot (the earlier all-function contracts), not clean upstream.
It contains production annotations only; the working tree already includes it.
Its reverse-application check passes.

Some contracts deliberately impose stronger entry assumptions than the
implementation's smallest possible footprint, particularly initialized context
structures and fragment backing storage. Callers must establish them. No
axioms, assumed assertions, or restrictions to error-only paths were introduced.
The configured packet sizes, feature profile, ABI and memory model remain part
of each proof's scope.

## Replay

From the repository root:

```sh
python3 proof/frama-c/codebase/verify_codebase.py \
  --all-codebase --individual \
  --selection-file proof/frama-c/codebase/targeted-contract-selection.json \
  --out proof/frama-c/codebase/out-refined-contracts-final \
  --jobs 3 --wall-timeout 90 --diagnostic-wall-timeout 90 --timeout 3 \
  --eva-timeout 10 --context-wp-timeout 30
```

The runner uses the local string model without `non_escaping`, Eva before WP,
and Qed/Alt-Ergo/Z3/CVC5. Independent WP starts a fresh process without importing
Eva facts. A separate attempt loads the generated entry-context Eva state.
The local string-model adjustment is an explicit modeling assumption.

For example, open the independent `netBufferAt` proof with:

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-refined-contracts-final/core__net_mem.c/netBufferAt/command.txt
```

To inspect the combined Eva/WP attempt for a remaining CoAP parser:

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-refined-contracts-final/coap__coap_message.c/coapParseMessageHeader/eva/coapParseMessageHeader/combined/command.txt
```

Use a new output directory to preserve an earlier run. A nonzero runner exit
is expected when any selected proof remains unresolved. Logs, sessions and
saved Eva states are ignored temporary output; the curated JSON and this report
are intended for version control.

## Acceptance and remaining limitations

The runner now lets a missing explicit callee frame reach WP instead of stopping
immediately at the generated-assigns warning. It records
`assumed_generated_assigns`; an otherwise complete independent run with that
warning is `generated_effects_conditional`, not an accepted proof. Other
substantive warnings retain their existing handling. Silence from a warning
category does not validate an inferred frame.

The CoAP client getters only perform null checks and direct calls: they have
no local RTE guards. Their individually reviewed `allow_no_rte` entries still
require every scheduled precondition, frame and postcondition obligation to
pass. Their callees must also be verified before composing a proof.

Generated-entry-context successes are reported separately. An Eva entry that
makes the target unreachable, or a run containing dead target obligations, is
not counted as a proof.

Remaining obstacles include typed views of packet bytes and bit-fields,
backing-buffer ownership/initialization, list structure and deallocation
summaries, and expensive Bytes-model goals. A further issue is scalar-return
initialization at modular calls: WP can leave the caller's initialization flag
unconstrained even after proving callee output initialization. A standalone
minimal experiment reproduces this; adding a return-value equality or an
explicit return dependency did not close the initialization goal. It must not
be hidden by assuming the caller's local variable initialized.


## Inlining workaround and minimal reproducer

The target configuration now inlines `mqttSnParseConnAck` into
`mqttSnClientProcessConnAck`, `mqttSnParsePingResp` into
`mqttSnClientProcessPingResp`, and `ipv6GetMulticastAddrScope` into
`ipv6GetAddrScope`. Their callee bodies and runtime guards remain part of the
analysis. This avoids the unconstrained modular return-initialization flag;
it does not add an initialization assumption or modify executable C.

Replay the three targeted checks and the multicast-scope callee check with:

```sh
python3 proof/frama-c/codebase/verify_codebase.py \
  --all-codebase --individual \
  --selection-file proof/frama-c/codebase/contract-refinement-inline-selection.json \
  --out proof/frama-c/codebase/out-refined-contracts-inline-clean \
  --jobs 3 --wall-timeout 90 --diagnostic-wall-timeout 90 --timeout 3 \
  --eva-timeout 10 --context-wp-timeout 30
```

The general 37-function command above now also picks up these final target
settings; its fresh results should be compared with the overlaid final outcomes,
not solely the earlier primary snapshot.

[return_initialization_probe.c](return_initialization_probe.c) reproduces the
remaining scalar-return issue without project dependencies:

```sh
frama-c proof/frama-c/codebase/return_initialization_probe.c \
  -then -wp -wp-rte -rte-initialized caller,set_output \
  -wp-fct caller,set_output -wp-prover qed -wp-cache none -wp-print
```

The callee writes its output and returns zero; its contract guarantees both.
The caller's return initialization still remains unknown. With the generated
Why3 configuration from the replay above, the body-inlining workaround closes
all eight obligations (including Frama-C's two auxiliary obligations):

```sh
frama-c -wp-why3-config proof/frama-c/codebase/out-refined-contracts-final/why3.conf \
  proof/frama-c/codebase/return_initialization_probe.c \
  -inline-calls set_output -inline-stmt-contracts \
  -then -wp -wp-rte -rte-initialized caller -wp-fct caller \
  -wp-prover qed,alt-ergo,z3,cvc5 -wp-cache none -wp-timeout 3
```

The six completed but unresolved independent attempts are:

- `ipv4FindHole` and `ipv6FindHole`: 14/15 goals each. The returned descriptor's
  typed initialization/writability guarantee does not close from the buffer
  byte-range guarantees. Additional proved buffer-view assertions did not close
  it; splitting its postcondition exhausted the diagnostic budget.
- `coapGetType`: 12/14, at the header-byte bridge assertion and bit-field access.
  The Typed model's byte/structure cast remains problematic; the Bytes model
  does not support these bit-fields. Its generated-context proof succeeds.
- `coapGetPayload`: 80/81, scalar-return initialization after the header parser.
- `lldpMibGetLldpMessageTxInterval`: 15/18, global context pointer validity,
  the propagated callee readability precondition and scalar-return initialization.
- `modbusClientParseExceptionResp`: 19/21, initialization at the returned PDU
  pointer/typed packet view. Inlining the buffer accessor removes one obstacle
  but still leaves an initialization goal.

The 13 timeouts are listed above. They include the four fragment overlap/insert
functions, IPv6 source selection, CoAP header/option/token operations, the checksum
loop, LLDP scanning and Modbus response checking. A timeout does not identify a
C defect or prove that the remaining obligations are false. Fragment searches
still need list-structure and drop/deallocation effects; their generated Eva
entry states do not provide usable reachable coverage.

Validation also includes the 15 report-gate and six process-policy tests.
Intermediate aborted or formatting-rejected attempts are not certificates and
are not used in the curated counts.
