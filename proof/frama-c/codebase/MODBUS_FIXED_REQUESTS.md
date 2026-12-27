# Fixed Modbus client request formatters

All seven original formatters were investigated with their actual MBAP, endian, clock and diagnostic helpers. Packed-buffer access, byte-value/initialization and frame obligations remain open; these results are not complete independent certificates. Production C/H and the target registry are unchanged.

| Function | Independent WP | Generated RTE | Combined WP |
| --- | ---: | ---: | ---: |
| modbusClientFormatReadCoilsReq | 62/83 | 40/47 | 9/14 |
| modbusClientFormatReadDiscreteInputsReq | 62/83 | 40/47 | 9/14 |
| modbusClientFormatReadHoldingRegsReq | 62/83 | 40/47 | 9/14 |
| modbusClientFormatReadInputRegsReq | 62/83 | 40/47 | 9/14 |
| modbusClientFormatWriteSingleCoilReq | 61/84 | 40/48 | 9/14 |
| modbusClientFormatWriteSingleRegReq | 62/83 | 40/47 | 9/14 |
| modbusClientFormatMaskWriteRegReq | 65/89 | 42/50 | 12/18 |

Each contract requires a writable context and initialized transactionId, unitId and no-RTOS systemTicks. Other context fields and output bytes need no prior initialization. The contract records the exact 12-byte ADU (14 bytes for mask-write), incremented 16-bit transaction ID, reset transmit position, SENDING state, initialized timestamp, and preserved context outside the written fields. Address and register/mask values retain their full 16-bit domains. Read quantities retain all uint32 values and serialize their low 16 bits. Coil values retain the entire signed bool_t domain: any nonzero value selects the ON constant. These low-level formatters do not validate protocol quantity limits; the public read/write API performs that check separately.

Original swapInt16, modbusClientGetRequestPdu, modbusClientFormatMbapHeader, modbusDumpRequestPdu and osGetSystemTime bodies are kernel-inlined. Temporary helper contracts are removed at the interfaces. The no-RTOS clock remains a read of the original volatile tick source, not a constant-return model. Native preprocessing and separate-versus-amalgamated comparisons check every helper and target body. The initial read-coil diagnostic included the clock first, producing a TRACE_LEVEL redefinition warning; its selected native bodies still matched. Final candidates include the clock after the target, preserving diagnostic macro setup without that warning.

Three Eva calls per target cover transaction IDs zero, 65535 and arbitrary uint16, with arbitrary addresses, quantities, units, masks, signed coil values and ticks. Only fields needed for entry and selected canaries are initialized. The single-coil data dependency is indirect:value because the parameter selects between two constant stores. The initial direct-value clause remains archived with its Unknown From result; the corrected clause validates. No artificial self-dependency or whole-output initialization requirement is added.

Across final runs, 63 target caller requirements, 213 positive caller assertions and 49 From locations validate in the recorded property stages. The only Invalid property is the deliberate terminal false assertion. Unknown target byte/transaction postconditions remain explicit. Caller assertions that become Valid in combined WP may use those unproved target contracts and are conditional evidence, not proof of the missing implementation obligations. Passing independent goals can also depend on earlier unproved packed-access premises. Typed cast warnings and skipped alignment guards remain qualifications.

Native GCC ASan/UBSan tests execute 1,376,262 original-target calls across all seven functions. The tests sweep every 16-bit address/value pattern, selected uint32 upper words, all transaction-ID values plus explicit wrap, units, tick extremes, and signed boolean boundaries. Each call checks the complete context against a byte-level reference, including unchanged fields and request-buffer tail; the original clock value is preserved. These are bounded native checks and do not replace the missing formal proofs. No network activity occurs.

Fourteen proof controls pass: the real success result proves for each function and a false result postcondition remains open. Fourteen strict caller compilations, seven matching C/H contract audits and all input freezes pass. Fresh automatic baseline outcomes and all intermediate attempts are recorded in the results JSON. Thirty-one proof-policy and fifteen feature tests pass. No installed model or executable source was changed.

The profile is client-enabled C11 x86_64 little-endian with the baseline TLS setting and no RTOS. Some candidates reused the first target's already-generated command as a template while the same-unit baseline ran sequentially; target selection, initialization checks, caller entry and output paths were explicitly replaced, and the actual template commands are hashed in each manifest. Replay verify_modbus_fixed_requests_dependencies.py --kind KIND --run out-modbus-fixed-requests-baseline --out FRESH. Native replay is verify_modbus_fixed_requests_native.py with --run and fresh --out. [Goals, properties, controls, attempts and hashes](modbus-fixed-requests-results.json) retain the exact evidence.
