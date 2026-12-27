# Modbus public read/write rejection: independent frame gap

Ten public Modbus operations remain short of a full independent proof. Full WP aborts on an unbounded generated parser write range. Excluding frame properties yields 288/288 passing obligations, including 110/110 generated RTE obligations; the combined caller passes 120/120. The passing independent goals remain conditional on the unproved memory-frame premises. Production C/H and the registry are unchanged.

| Function | Independent, excluding assigns | Generated RTE |
| --- | ---: | ---: |
| modbusClientReadCoils | 28/28 | 11/11 |
| modbusClientReadDiscreteInputs | 28/28 | 11/11 |
| modbusClientReadHoldingRegs | 29/29 | 11/11 |
| modbusClientReadInputRegs | 29/29 | 11/11 |
| modbusClientWriteSingleCoil | 29/29 | 11/11 |
| modbusClientWriteSingleReg | 29/29 | 11/11 |
| modbusClientWriteMultipleCoils | 29/29 | 11/11 |
| modbusClientWriteMultipleRegs | 29/29 | 11/11 |
| modbusClientMaskWriteReg | 29/29 | 11/11 |
| modbusClientReadWriteMultipleRegs | 29/29 | 11/11 |

Each target contract covers invalid arguments and inactive states. NULL context or required data pointers produce ERROR_INVALID_PARAMETER. Quantity limits are1..2000 for bit reads,1..125 for register reads,1..1968 for multiple-coil writes,1..123 for multiple-register writes, and1..125 read plus1..121 write for the combined operation. Invalid quantities also reject before context dereference. Otherwise only readable, initialized context->state is required, and it must exclude CONNECTED, SENDING, RECEIVING and COMPLETE. The result is ERROR_NOT_CONNECTED without memory changes. No output/source buffer access, writability, initialization or separation is required in these scopes; one-past object pointers are retained. The specification covers the full uint32 quantity and state domains, full uint16 addresses/data, and full signed bool domain where relevant.

Original transaction loops and all helper calls are preserved. Checked branch-exclusion assertions precede the formatter, transaction and parser calls. Loop invariants constrain error to NO_ERROR or ERROR_NOT_CONNECTED and retain the inactive state; the variant is1 before the single rejection iteration and0 afterward. Focused independent checks pass30 exclusion assertions,40 invariant obligations,20 variant obligations,38 termination obligations,140 assertions including110 RTE, and20 result postconditions. These overlap the consolidated non-frame run and must not be added to its total.

The full run and a separate assigns-only attempt both fail while translating the generated unbounded output effect of a missing parser contract. No finite effect stub or contradictory callee contract replaces it. The consolidated -@assigns selection deliberately leaves both function and loop frames outside its result; this is not a full certificate. Combined Eva/WP can eliminate the inactive transaction paths in its caller context, so its120/120 result does not resolve the universal frame gap.

Caller checks validate all54 target requirements,74 positive assertions and20 From clauses, including uninitialized data objects and partially initialized contexts. Combined statuses are401 Valid,40 Dead and one Invalid (the deliberately false terminal assertion). Thirty dead exclusion assertions and ten dead accesses are outside the reached paths, not transaction coverage. Read-only and one-past contexts exercise early parameter rejection; inactive calls include a read-only context and states6..UINT_MAX. No reachable unknown callee effect is accepted as positive evidence.

Native GCC ASan/UBSan tests execute2,877,039 original-target rejection calls, sweeping16-bit address, quantity and inactive-state patterns, NULL argument cases, read-only and one-past objects, and zero/upper/wrap-adjacent quantity boundaries. Whole context and data frames are checked. Twenty-one explicit abort sentinels replace transaction helpers only in the native test binary. All30 positive branch controls (formatter, transaction and parser for each API) and a direct abort control terminate as expected, demonstrating that entering any such path is detected. No network activity occurs and native tests do not establish the real helper implementations.

Proof controls retain ten open deliberately false early-return assertions,30 open transaction-exclusion assertions when the inactive-state requirement and matching invariant are removed, and ten open decrease obligations after replacing each variant by zero (the ten nonnegativity goals still pass). One strict candidate caller and ten generated baseline callers compile. Matching C/H contracts, native preprocessing equality and frozen inputs pass. Initial setup failed because these public header declarations had no existing contracts; the second driver inserts matching declarations without changing executable tokens. The first consolidated selector invocation rejected a leading-minus option argument; the fresh corrected invocation preserves the error artifact.

All ten automatic baselines hit their wall limits. Thirty-one proof-policy and fifteen feature tests pass. The generated profile enables Modbus client TLS, C11 x86_64 little-endian and no RTOS; enabled transaction/TLS code is preserved but excluded by the stated scope.

Replay verify_modbus_api_rejection_headers.py --run out-modbus-api-rejection-baseline --out FRESH for the full attempted analysis. Use verify_modbus_api_properties_selected.py --candidate CANDIDATE --out FRESH for the explicitly non-frame selection. Native replay is verify_modbus_api_rejection_native.py --run BASELINE --candidate CANDIDATE --out FRESH. [Goals, properties, failures, controls and hashes](modbus-api-rejection-results.json); raw directories out-modbus-api-rejection-next and out-modbus-api-rejection-baseline.
