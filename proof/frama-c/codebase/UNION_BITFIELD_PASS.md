# Union/bitfield contract and context pass

This pass attempted all **43 identified targets** in
[the selection](union-bitfield-selection.json): 31 switch-table functions,
nine MQTT-SN functions and three packet processors. It also checked 16 supporting
bus functions and ten Typed model migrations, outside that denominator. The scope
includes the recorded failures and direct representation users in the inspected
units; it does not cover every possible compile-time configuration.

[Per-function evidence](union-bitfield-results.json) preserves the input hashes,
scope, warnings and separate independent/Eva/combined outcomes.

| Observation over the 43 targets | Count |
| --- | ---: |
| All reported independent WP goals Valid | 6 |
| All target properties Valid in raw Eva | 34 |
| All target properties Valid in a usable combined report | 38 |
| All target properties Valid in either Eva or combined | 40 |
| Unconditional full-contract certificates added | **0** |

The first four rows overlap. They are diagnostic progress, not sound whole-function
certificates: Typed union warnings, assumed hardware effects and callee closure
remain material. Two parsers have all raw Eva target properties Valid but an empty
WP schedule that the combined-report validator rejects. We do not turn that empty
schedule into an independent proof.

## Changes and remaining limits

MQTT-SN contracts describe valid initialized strings or binary ranges, exact
capacity bounds, guarded error paths, initialized by-value flags and separation.
Six formatters now have every independent WP goal Valid, but their union warnings
remain. Combined runs resolve all target properties in those six and the will
message setter. The two parser bodies have all raw Eva checks Valid. Header-helper
preconditions/postconditions and missing effects still need closure; target-green
rows do not certify them.

Switch contracts describe readable interfaces and entries, conditional initialized
getter outputs, loop bounds/frames/variants and explicitly assumed device effects.
Getters retain uninitialized output storage in their harnesses. The contexts retain
all register bytes, free/occupied slots, valid/invalid table indices, SPI/null
choices, and SMI/NIC fallbacks where implemented. They cover separate local storage,
not arbitrary heaps, aliases, DMA or interrupt interleavings.

All 31 switch targets have all target-body properties Valid in raw Eva and the
combined attempt. For 15 add/delete functions this required retaining the relation
between getter success and initialized output. Return splitting alone and a larger
`slevel` did not suffice. The effective Frama-C 33 settings are recorded per context:

```sh
-eva-split-return-function DRIVER_GetStaticFdbEntry:0 \
-eva-partition-history 2 -eva-interprocedural-history
```

Use the actual getter name in place of `DRIVER_GetStaticFdbEntry`. These options
change precision, not the set of allowed inputs. The runner now emits them after
its general precision preset. The 15 detailed attempts are saved in
`out-union-bitfield-pass/switch-path-final`; an integrated runner replay checks
the persisted configuration. Global timeouts and union warnings still prevent
unqualified independent proofs. Polling getters retain `terminates \false`
because arbitrary device readiness does not guarantee progress.

The 16 bus leaves use explicit device-only callback models. Some indirect-call
goals remain obstructed by the [calls-normalization issue](../bugs/wp-calls-normalization/README.md).
The comparison reproduced that issue unchanged in Frama-C 34.0. No production
temporary-variable workaround or actual board/DMA model was silently introduced.

Three packet targets remain incomplete:

- `ipv4ProcessDatagram`: missing handler effects and a missing `\from` in the
  error-statistics dependency abort Eva. Generated handler frames also lose
  interface/context information.
- `ndpProcessNeighborAdv`: three buffer-helper/pointer checks remain Unknown;
  many later checks are Dead in the empty-cache harness. That harness must be
  expanded before claiming success-path coverage. Definition-only field
  requirements also need a public abstraction where the header sees an incomplete
  interface type.
- `nbnsProcessMessage`: Eva leaves three checks Unknown; WP aborts with
  `Duplicate definition (Definitions.Symbol:IsInit_S120)`. The unmodified failing
  command and backtrace are retained for reduction and version comparison.

## Two implementation fixes

The [pure executable patch](mqtt-byte-safety-fixes.patch) contains two authorized
repairs, pinned in the approved baseline:

1. `mqttSnClientSetWillMessage`: check the supplied binary payload length against
   capacity instead of applying `strlen` to a `void *` payload. The old code could
   overread a nonterminated payload or accept an oversized zero-leading payload.
2. `mqttSnFormatPublish`: convert both short-topic characters to `uint8_t` before
   shifting/combining them. This avoids signed-char negative shifts and sign
   extension of the low byte.

`check_mqtt_byte_safety.py` extracts the actual production bodies and header helper.
ASan/UBSan reproduce all three failures before the repairs and pass afterward.
Checks include boundary payload lengths, null/error cases and all 65,025 nonzero
two-byte topic names. Its configuration is generated from versioned inputs:

```sh
python3 proof/frama-c/codebase/check_mqtt_byte_safety.py \
  --out proof/frama-c/codebase/out-mqtt-byte-safety-human
```

## Plain Typed policy

All ten active Typed+raw profiles were migrated to Typed. Four require selective
`-wp-alias-vars`: `systemTicks` for `arpChangeState` and `ndpChangeState`,
`lldpMibBase` for `lldpMibSetLldpAgentContext`, and `webSockRandCallback` for
`webSocketRegisterRandCallback`. Comparisons retain all 6, 6, 4 and 14 respective
WP goals Valid and remove the extra memory-model hypotheses, just as their raw
controls do. The other six profiles need no such override. This does not resolve
Typed's separate limitations for heterogeneous union accesses.

## Replay and provenance

Run the MQTT group with its matching selection and overrides:

```sh
python3 proof/frama-c/codebase/verify_codebase.py \
  --all-codebase --individual \
  --selection-file proof/frama-c/codebase/union-bitfield-mqtt-selection.json \
  --target-overrides proof/frama-c/codebase/union-bitfield-mqtt-targets.json \
  --out proof/frama-c/codebase/out-union-mqtt-human \
  --jobs 4 --prover-jobs 1 --timeout 2 --wall-timeout 25 \
  --eva-timeout 50 --context-wp-timeout 45 \
  --contract-interfaces --context-after-proved --continue-on-model-warnings \
  --string-model local-no-non-escaping --eva-before-wp
```

Use the corresponding `union-bitfield-switch-*`, `union-bitfield-packet-*`, or
`typed-default-*` selection/target pair for the other groups, and a fresh output
directory. Switch selection includes its 16 supporting leaves. The combined
`union-bitfield-followup-*` pair includes those 47 switch targets, the three
packets and ten model migrations. Expect a nonzero runner exit for unresolved
goals or model warnings; inspect the separate context records.

Open any saved `command.txt` or `combined-command.txt` with
`python3 proof/frama-c/gui.py PATH`. Manual precision retries have their own
saved Eva states and commands; the original follow-up snapshot predates that
precision refinement.

The initial group attempts and manual switch retries used the previous local
string axioms. The later [strncmp retry](STRNCMP_ZERO_RETRY.md) changed that model;
future runs use the new pinned companion. Historical records retain their original
hashes and are not presented as recertification under the new model. Native
approved-token checks passed around the completed batches. The latest policy and
baseline tests passed 47 tests and 103 subtests; the C regression replay also passed.
