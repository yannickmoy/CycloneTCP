# Modbus connection entry paths

Five functions are independently proved in explicit entry/resource-free scopes:386/386WP obligations and63/63combined obligations. TLS remains enabled. Connection progress, live socket/TLS resources and general lifecycle correctness remain unproved. Production C/H and the target registry are unchanged.

| Function | Independent WP | Generated RTE | Combined WP |
| --- | ---: | ---: | ---: |
| modbusClientConnect | 128/128 | 38/38 | 21/21 |
| modbusClientDisconnect | 157/157 | 57/57 | 25/25 |
| modbusClientClose | 50/50 | 21/21 | 7/7 |
| modbusClientShutdownConnection | 27/27 | 14/14 | 5/5 |
| modbusClientCloseConnection | 24/24 | 14/14 | 5/5 |

Connect accepts NULL context or server address without reading context fields. With both pointers present, it covers already-connected state2 and wrong states3..UINT32_MAX; states0and1, which open/establish a connection, are excluded. The server address only needs to be a defined pointer value: its contents are not read on these paths. Already-connected contexts may be readonly, with other fields uninitialized. Wrong states require writable state and initialized NULL socket/tlsContext; cleanup changes state toDISCONNECTED and returnsERROR_WRONG_STATE.

Disconnect covers NULL context, already-disconnected state0 and wrong states1,3..5,7..UINT32_MAX. Active states2and6 are excluded. Already-disconnected contexts may be readonly without initialized resource pointers. Wrong-state cleanup has the same resource-free conditions and effects as Connect. Both loops retain the original bodies with five invariants, a local-error frame and variant(error==NO_ERROR?1:0). All invariant establishment/preservation and variant obligations prove. Eva alone leaves the state-equality invariant Unknown; independent and combined WP discharge it.

Close accepts NULL context and otherwise requires writable state plus initialized NULL resource pointers; it initializes state toDISCONNECTED and returnsNO_ERROR. It does not require the old state to be initialized. ShutdownConnection and CloseConnection require readable initialized NULL socket/tlsContext fields; they leave memory unchanged, and ShutdownConnection returnsNO_ERROR. Their context itself may be readonly. These transport helpers do not accept NULL context.

The original CloseConnection helper is kernel-inlined in the three public entry functions, with its temporary declaration/definition contracts removed. Target and helper native preprocessing/body identity checks pass. Non-NULL socket/TLS branches remain present in the feature-enabled source but are outside these contracts; no empty backend implementation supplies a formal result. No clock or network call is reached in the selected scopes. All size_t metadata and unrelated fields remain unconstrained; full32-bit enum representations and full16-bit server ports are retained.

The final callers validate64target requirements,54positive assertions and12From clauses. The sole Invalid property in each run is a deliberate terminal false assertion. Dead properties in excluded progress/live-resource branches are retained, not counted as coverage. Context success is reported separately from independent WP. These are source-bound scoped proofs, not a certificate for every connection state or backend.

Native GCC ASan/UBSan tests execute2,621,439calls over16-bit sweeps plus high-word/upper-half state patterns, every server port, NULL parameter cases, whole-context frames and four readonly paths. They link the original client C unit and native-body-audited original transport close/shutdown helpers. Excluded network/progress backends are abort sentinels. Seven separate outside-scope controls reach those sentinels for opening, establishing, active disconnect timing, socket/TLS shutdown and socket/TLS close. Native contexts are initialized; the formal callers separately exercise partial initialization.

Thirteen proof controls pass: five false postconditions remain0/1; both state-scope assertions prove1/1and fail0/1when the exact restriction is removed; both real variants prove2/2while zero variants retain only nonnegativity1/2. Ten strict caller compilations, five matching C/H contract audits and all input freezes pass. All five automatic baselines hit their wall limits. Thirty-one proof-policy and fifteen feature tests pass. No installed model changed.

The initial Connect generator stopped before analysis because its public header had no existing contract. The corrected driver inserts the declaration contract without touching preceding declarations. The first control generator also stopped before analysis because its clause matcher selected multiple guarded requirements; the final matcher removes only the exact state restriction. Both setup attempts are preserved.

Replay verify_modbus_connection_entry_headers.py --function Connect|Disconnect|Close|ShutdownConnection|CloseConnection --run out-modbus-connection-entry-baseline --out FRESH. Native replay is verify_modbus_connection_entry_native.py with --run and fresh --out. The profile is client/TLS-enabled C11 x86_64 little-endian, no RTOS. [Exact schedules, properties, controls, clause counts and hashes](modbus-connection-entry-results.json) retain the evidence.
