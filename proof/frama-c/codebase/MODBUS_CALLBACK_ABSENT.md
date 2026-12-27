# Modbus server wrappers with callbacks absent

Eight wrappers close under explicit absent-callback scopes. Lock and Unlock have no external effect. The six read/write wrappers return ERROR_INVALID_ADDRESS without reading or writing outputs. Registered application callbacks and their effects remain outside these proofs. Production C/H, target registry and installed models are unchanged.

| Wrapper suffix | Independent | Generated RTE | Combined | Caller requirements / assertions | Valid From clauses |
| --- | ---: | ---: | ---: | ---: | ---: |
| Lock | 15/15 | 11/11 | 4/4 | 15 / 15 | 0 |
| Unlock | 15/15 | 11/11 | 4/4 | 15 / 15 | 0 |
| ReadCoil | 18/18 | 12/12 | 4/4 | 55 / 74 | 1 |
| ReadDiscreteInput | 29/29 | 20/20 | 6/6 | 77 / 84 | 1 |
| WriteCoil | 18/18 | 12/12 | 4/4 | 15 / 18 | 1 |
| ReadHoldingReg | 29/29 | 20/20 | 6/6 | 77 / 84 | 1 |
| ReadInputReg | 29/29 | 20/20 | 6/6 | 77 / 84 | 1 |
| WriteReg | 18/18 | 12/12 | 4/4 | 15 / 18 | 1 |

Each contract requires a readable connection, its initialized context pointer, a readable server context, and initialized null pointers for exactly the callback fields consulted by that wrapper. ReadDiscreteInput requires both readDiscreteInputCallback and readCoilCallback null; ReadHoldingReg and ReadInputReg each require their specific callback and the shared readRegCallback null. Unrelated callback fields, socket/TLS handles, protocol state and outputs may remain uninitialized. Output pointers are unused and may be null, read-only, one-past or aliased into server fields. No separation requirement is introduced. Connections embedded in context.connection and a separate read-only connection/server pair are included.

All 171 independent obligations, including 118 generated RTE obligations, and 38 supplementary combined obligations pass. All 346 caller requirements, 392 positive assertions and six return-dependency clauses validate. Void lock/unlock wrappers have assigns nothing and no return dependency. Full uint16 address/value intervals and full signed bool_t state/commit intervals are retained in the formal callers. Every final Eva and combined report contains only the deliberate terminal false assertion Invalid or unreachable; no other caller path was pruned by an invalid assertion.

Thirty-five controls meet expectations: eight false postconditions remain unproved; eight scope assertions prove; removing each of eleven individual null-callback requirements makes the corresponding scope assertion fail; eleven callback-entry false assertions prove in eight effect-control runs. Sixteen baseline/candidate strict caller compilations, parsed-function checks, matching declaration/definition contracts, unchanged executable tokens and original native-preprocessing comparisons pass. The first control preparation began before the last baseline caller existed and stopped with FileNotFoundError; it produced no accepted proof run. The complete second control batch is the accepted evidence.

WP warns about missing calls specifications, possible recursion/nontermination and unsupported valid_function checks at the retained indirect calls. These calls are independently shown unreachable under the absent-callback requirements; no callback body, termination or frame assumption is used to establish this scope. Alignment checks remain subject to the recorded WP support limitations. No general callback contract or callback-enabled formal result is claimed.

Native ASan/UBSan tests execute 7,864,320 absent-callback calls using the original production wrapper bodies with O1/no-inline and no replaced helpers. Every uint16 address is exercised across three connection shapes (separate, embedded and read-only) and five output-pointer shapes. Complete context/connection frames, canaries and output values are checked. bool_t cases include 0, 1, -1, INT_MIN and INT_MAX; they and value encodings are paired with addresses, not a Cartesian enumeration of all inputs.

A further 917,504 native dispatch-control calls use explicit application callbacks that record invocation, arguments and selected callback identity, returning ERROR_FAILURE for read/write operations. They test primary-only, fallback-only and primary-with-fallback precedence, exact forwarding and return propagation. These are finite observations with supplied callbacks, not proofs of arbitrary application code. No network activity occurs.

All eight general automatic baselines hit the wall limit. Candidate/native runs use the recorded MODBUS_SERVER_SUPPORT and MODBUS_SERVER_TLS_SUPPORT enabled profile, C11 x86_64 little-endian and no RTOS. All frozen manifests match. Proof-policy 31 and feature 15 tests pass. Across sixteen duplicated target specifications, the candidate adds 152 clauses: 92 requires, sixteen each terminates/exits/assigns and twelve ensures.

Replay verify_modbus_callback_absent.py --function SUFFIX --run out-modbus-exception-first --out FRESH. Native replay is verify_modbus_callback_absent_native.py with the same --run. Eight annotation-only patches accompany the isolated views. [Exact goals, hashes and evidence](modbus-callback-absent-results.json); raw directories out-modbus-callback-absent-next and out-modbus-callback-absent-baseline.
