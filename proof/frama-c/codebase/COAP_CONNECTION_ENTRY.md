# CoAP connection entry and resource-free cleanup

Four scoped functions close 268/268 independent goals, including 108 generated RTE obligations, and 40/40 combined caller goals. The existing DTLS-enabled, no-RTOS feature profile is retained. Production C/H, target registry and installed models remain unchanged.

| Function | Independent | RTE | Combined |
| --- | ---: | ---: | ---: |
| coapClientConnect | 146/146 | 49 | 23/23 |
| coapClientDisconnect | 83/83 | 37 | 8/8 |
| coapClientShutdownConnection | 13/13 | 6 | 4/4 |
| coapClientCloseConnection | 26/26 | 16 | 5/5 |

Connect accepts NULL arguments and already-connected or invalid states; disconnected and connecting progress states remain outside this scope. NULL context/address returns ERROR_INVALID_PARAMETER without touching context storage. An already-connected state returns NO_ERROR, needs only a readable initialized state and a formable mutex address, and leaves other context/address fields uninitialized if they were uninitialized. Invalid uint32 states 3..UINT32_MAX return ERROR_WRONG_STATE and set DISCONNECTED; these require writable state, a NULL socket and a non-DTLS transport value. The actual clock read requires initialized systemTicks. The address and port are not consumed on these paths.

Disconnect permits NULL context or the complete uint32 state domain with a NULL socket and non-DTLS transport. It returns ERROR_INVALID_PARAMETER for NULL, otherwise NO_ERROR and initializes state to DISCONNECTED. ShutdownConnection only requires an initialized readable transport value other than DTLS; it returns NO_ERROR without writes and does not read socket or DTLS state. CloseConnection additionally requires an initialized NULL socket and performs no writes. Non-DTLS values cover the full uint32 domain except 2, not just the named UDP enum. No scope requires DTLS context initialization.

Original close/shutdown helper bodies and the complete original no-RTOS OS unit are used; reached clock/mutex functions are kernel-inlined. Temporary inlined-helper contracts are removed at both source and header locations. The Connect loop uses checked state/frame/termination invariants. Active networking, DTLS shutdown and resource release are excluded by independently proved conditions; their missing general contracts remain visible. Original target/helper preprocessed bodies match, and both baseline feature configurations are byte-identical.

All 102 target caller requirements, 65 positive caller assertions and eight From clauses are Valid. Combined selected statuses are Connect157 Valid/32 Dead, Disconnect97/24, Shutdown29/4 and Close26/14, each with one deliberately false terminal assertion Invalid. Connect's raw Eva state-preservation loop invariant is Unknown but closes in combined WP and independent proof. Dead properties in excluded networking/DTLS branches are not coverage.

The first Connect and Disconnect contracts each left the mutex-address pointer-formation RTE open (145/146 and82/83). Adding the exact object-pointer requirement for &context->mutex closes both; neither mutex writability nor initialization is required by the actual empty OS functions. Eight strict actual baseline/candidate caller builds and exact C/H contracts pass. Eleven controls reject four false postconditions, reject removal of the mutex/protocol/socket restrictions, validate the corresponding retained requirements, and reject a zero loop variant (one of two variant goals remains open).

Typed implicitly assumes the complete client and server-address allocations are separated from systemTicks for Connect. This remains a model qualification; no volatile clock entry-snapshot equality is claimed. Unsupported alignment/function-pointer checks and warnings in unselected transport-opening code remain visible. The scoped proofs do not establish active connection progress or cleanup of live resources.

Native GCC O1 without inlining and ASan/UBSan execute 786,439 calls, using four audited original target bodies and the complete original OS unit. Whole context/surrounding/address frames and untouched clock storage pass over low/high uint32 states, non-DTLS transport values, all sampled uint16 ports, NULL arguments and read-only no-write cases. Six excluded backends have direct abort controls. Five outside-scope controls reach opening, establishment, DTLS shutdown, TLS release and socket release. Native initialized-byte tests supplement, rather than replace, partially initialized formal callers.

All four automatic baselines hit their wall limits. Thirty-one proof-policy and fifteen feature tests pass. Replay verify_coap_connection_entry.py with --function Connect, Disconnect, ShutdownConnection or CloseConnection, or verify_coap_connection_entry_native.py; use --run out-coap-connection-entry-baseline and fresh --out. Each annotation patch is a scoped candidate; replay drivers construct the exact helper views. Results remain reviewed=false. [Schedules, controls, native evidence and hashes](coap-connection-entry-results.json) retain the evidence.
