# Explicit dependencies for LLDP and Modbus helpers

The declaration and definition contracts of `lldpMgmtGetMsgTxInterval` and
`modbusClientGetResponsePdu` now include explicit `\from` dependencies for
outputs and return values. Production executable tokens are unchanged.

For Modbus, the length depends on `context->responseAduLen` as both a value
and a branch condition. The output address is an indirect dependency; the
returned PDU pointer depends directly on `context`:

```c
assigns *length \from context->responseAduLen,
   indirect:context->responseAduLen, indirect:context, indirect:length;
assigns \result \from context;
```

For LLDP, separate null-parameter and valid-parameter behaviors avoid reading
`context->msgTxInterval` as a dependency when `context` is null. The successful
output depends on that field; parameter pointers are indirect dependencies.
The behaviors also specify the return codes and copied value from the body.
Preprocessing directives inside the ACSL comment preserve the disabled-TX
case, which writes no memory and returns `ERROR_READ_FAILED`.

## Results

| Function | Independent WP | Eva+WP |
|---|---|---|
| `lldpMgmtGetMsgTxInterval` | 25/25 selected goals proved | Independent proof retained |
| `modbusClientGetResponsePdu` | 21/21 selected goals proved | Independent proof retained |
| `lldpMibGetLldpMessageTxInterval` | 15/18 | Incomplete: 12 valid properties, two dead properties in the success branch |
| `modbusClientParseExceptionResp` | 19/21 | Context proved: all 15 target properties valid |

The missing-`\from` Eva errors have disappeared. The Modbus caller no longer
loses the path at the callee's return-pointer postcondition and gains a
context-specific success. Its independent pointer/PDU initialization goals
remain unresolved. The LLDP caller's generated context does not reach its
success branch; its dead properties are not counted as proofs.

Additional `-from-verify-assigns` checks validate all three LLDP dependency
clauses and both Modbus dependency clauses in the recorded check contexts.
The LLDP check constructs an initialized context with arbitrary transmit
interval and exercises null/non-null argument combinations. These checks do
not establish coverage of every memory layout allowed by the contracts.
The initial Modbus dependency check was unknown until `responseAduLen` was
explicitly listed as an indirect dependency as well as a direct one.

The disabled-TX LLDP contract also parses successfully. Source-token,
native-compilation, parsing and frozen-input checks pass. The
[patch](explicit-from.patch) contains only annotation changes. The
[result record](explicit-from-results.json) preserves both source-bound replay
batches, accepted outcomes, dependency-check commands and entry-source text.
Cumulative results are 363 independent WP proofs and six additional
context-only Eva+WP successes.

## Replay and GUI

From the CycloneTCP root, rerun all four functions with the final contracts:

```sh
python3 proof/frama-c/codebase/verify_codebase.py \
  --all-codebase --individual \
  --selection-file proof/frama-c/codebase/explicit-from-selection.json \
  --out proof/frama-c/codebase/out-explicit-from-replay \
  --jobs 2 --wall-timeout 120 --diagnostic-wall-timeout 120 --timeout 5 \
  --eva-timeout 30 --context-wp-timeout 30
```

The runner exits nonzero while independent caller proofs remain incomplete.
The final Modbus-only retry uses `explicit-from-modbus-selection.json` and
`out-explicit-from-modbus` with the same options.

Open the saved successful Modbus Eva+WP attempt:

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-explicit-from-modbus/modbus__modbus_client_pdu.c/modbusClientParseExceptionResp/eva/modbusClientParseExceptionResp/combined/command.txt
```

Inspect the saved incomplete LLDP Eva+WP attempt:

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-explicit-from/mibs__lldp_mib_impl_config.c/lldpMibGetLldpMessageTxInterval/eva/lldpMibGetLldpMessageTxInterval/combined/command.txt
```
