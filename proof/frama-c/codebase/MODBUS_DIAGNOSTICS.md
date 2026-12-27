# Modbus diagnostics: short-packet rejection with DEBUG enabled

All 23 diagnostic functions prove their short-packet rejection scopes: 857/857 independent obligations, including 148/148 generated RTE obligations, and 68/68 combined obligations. Every scoped call returns ERROR_INVALID_LENGTH without reading the packet or changing memory. General payload parsing and logging remain unproved. Production C/H and the registry are unchanged.

The generated baseline enables both Modbus client and server and MODBUS_TRACE_LEVEL=5. This differs from the earlier PDU formatter profile. The initial proposed general/no-op setup was rejected by the native preprocessing audit before any proof was accepted. The final candidate retains the actual DEBUG-enabled bodies and records matching separate/native preprocessing, trace macro definitions and packet-reading branches for all functions. No logging stub or disabled feature substitutes for the real source.

| Function | Short scope | Independent WP |
| --- | --- | ---: |
| modbusDumpRequestPdu | length < 1 | 171/171 |
| modbusDumpResponsePdu | length < 1 | 177/177 |
| modbusDumpReadCoilsReq | length < sizeof(ModbusReadCoilsReq) | 22/22 |
| modbusDumpReadCoilsResp | length < sizeof(ModbusReadCoilsResp) | 18/18 |
| modbusDumpReadDiscreteInputsReq | length < sizeof(ModbusReadDiscreteInputsReq) | 22/22 |
| modbusDumpReadDiscreteInputsResp | length < sizeof(ModbusReadDiscreteInputsResp) | 18/18 |
| modbusDumpReadHoldingRegsReq | length < sizeof(ModbusReadHoldingRegsReq) | 22/22 |
| modbusDumpReadHoldingRegsResp | length < sizeof(ModbusReadHoldingRegsResp) | 18/18 |
| modbusDumpReadInputRegsReq | length < sizeof(ModbusReadInputRegsReq) | 22/22 |
| modbusDumpReadInputRegsResp | length < sizeof(ModbusReadInputRegsResp) | 18/18 |
| modbusDumpWriteSingleCoilReq | length < sizeof(ModbusWriteSingleCoilReq) | 22/22 |
| modbusDumpWriteSingleCoilResp | length < sizeof(ModbusWriteSingleCoilResp) | 22/22 |
| modbusDumpWriteSingleRegReq | length < sizeof(ModbusWriteSingleRegReq) | 22/22 |
| modbusDumpWriteSingleRegResp | length < sizeof(ModbusWriteSingleRegResp) | 22/22 |
| modbusDumpWriteMultipleCoilsReq | length < sizeof(ModbusWriteMultipleCoilsReq) | 32/32 |
| modbusDumpWriteMultipleCoilsResp | length < sizeof(ModbusWriteMultipleCoilsResp) | 22/22 |
| modbusDumpWriteMultipleRegsReq | length < sizeof(ModbusWriteMultipleRegsReq) | 32/32 |
| modbusDumpWriteMultipleRegsResp | length < sizeof(ModbusWriteMultipleRegsResp) | 22/22 |
| modbusDumpMaskWriteRegReq | length < sizeof(ModbusMaskWriteRegReq) | 29/29 |
| modbusDumpMaskWriteRegResp | length < sizeof(ModbusMaskWriteRegResp) | 29/29 |
| modbusDumpReadWriteMultipleRegsReq | length < sizeof(ModbusReadWriteMultipleRegsReq) | 46/46 |
| modbusDumpReadWriteMultipleRegsResp | length < sizeof(ModbusReadWriteMultipleRegsResp) | 18/18 |
| modbusDumpExceptionResp | length < sizeof(ModbusExceptionResp) | 31/31 |

Contracts require only the listed length restriction: no packet validity, initialization, writability or separation premise is needed before these early returns. The matching C/H contracts specify termination, no exits, no memory writes and a result dependency on length. A checked false assertion immediately after each early-return guard marks the excluded payload branch. All 23 exclusion assertions prove independently; all become unproved when their length restrictions are removed.

The combined caller exercises every short length using NULL, read-only, one-past and uninitialized automatic objects. All 92 target requirements, 115 positive assertions and 23 From clauses validate. Selected statuses are 370 Valid, 300 Dead and one Invalid: the deliberately false terminal assertion. Dead payload/logging properties are excluded paths, not positive coverage of those paths. The combined WP total includes caller goals and is not a per-function universal certificate for payload processing.

Native GCC ASan/UBSan tests execute 400 short calls across every below-header length and the four pointer shapes, checking mutable object preservation and zero emitted log bytes. Three positive controls exercise real DEBUG output for a request dispatcher, response dispatcher and exception response; they produce 229 bytes of expected logs. Original endian, debugDisplayArray and no-RTOS sources are linked, with no logging stubs or network activity. Native checks supplement the scoped proofs.

The original false-postcondition control driver expected 0/23 goals and failed its aggregate-count assertion. Its unchanged output contains 22/45 proved goals: each dispatcher postcondition splits into 12 goals, with one short-exit goal open and eleven excluded-payload goals proved. The remaining 21 functions each have one open false-postcondition goal. A separate read-only audit verifies that none of the 23 false postconditions is fully proved, checks exact nonempty schedules and unique goal identifiers, and retains the original failed expectation. Scope/removal controls are respectively 23/23 and 0/23. Strict compilation validates one candidate caller containing all 23 targets and 23 generated baseline callers.

All recorded input freezes match. Every automatic baseline reaches its wall limit. Thirty-one proof-policy and fifteen feature tests pass. The profile is C11 x86_64 little-endian, client/server enabled, DEBUG tracing and no RTOS; other profiles and valid-packet processing are outside the accepted scope.

Replay verify_modbus_diagnostics_short.py --run out-modbus-diagnostics-baseline --out FRESH. Native replay uses verify_modbus_diagnostics_native.py with --run, --candidate pointing to the short candidate, and fresh --out. [Goals, properties, controls and hashes](modbus-diagnostics-results.json); raw directories out-modbus-diagnostics-next and out-modbus-diagnostics-baseline.
