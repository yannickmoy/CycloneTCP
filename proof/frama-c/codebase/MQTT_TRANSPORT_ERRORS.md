# MQTT transport error paths

The five general functions remain **unreviewed**. These isolated proofs cover unsupported protocols and guarded missing-handle errors with TLS, WebSocket and WebSocket TLS enabled. All baselines parsed but timed out. Production C/H, the registry and library models are unchanged.

| Function | Independent | Runtime checks | Combined caller replay | Caller preconditions / assertions | From |
| --- | ---: | ---: | ---: | ---: | ---: |
| OpenConnection | 146/146 | 87/87 | 21/21 | 22 / 81 | 1 Valid |
| EstablishConnection | 107/107 | 50/50 | 12/12 | 22 / 81 | 1 Valid |
| SendData | 80/80 | 36/36 | 11/11 | 22 / 81 | 1 Valid |
| ReceiveData | 86/86 | 40/40 | 12/12 | 52 / 91 | 2 Valid |
| WaitForData | 307/307 | 111/111 | 15/15 | 133 / 135 | 5 Valid |

The first four functions return ERROR_INVALID_PROTOCOL for every unsigned protocol value other than 1, 2, 3 and 4. Only the protocol field must be readable and initialized, except for ReceiveData's counter requirements. Unused data, server-address and SendData output pointers may be NULL or point to uninitialized/read-only storage. Caller ranges cover the full scalar domains for lengths, flags, timeouts and ports.

ReceiveData writes zero to *received before checking the protocol. Its counter must be writable and separate from the protocol field; it need not be initialized. The counter may alias the unread data pointer or the context's packetLen/packetPos fields. Those aliases are checked in abstract callers and native full-frame fixtures. A read-only context with a separate writable counter is allowed. There is no claim for NULL counters or counter/protocol overlap.

WaitForData returns ERROR_FAILURE for a missing TLS context, a NULL WS/WSS object, or a WSS object whose TLS context is NULL. Unknown protocols return ERROR_INVALID_PROTOCOL. Seven guarded requirements cover only the fields read and the loaded WebSocket pointer value. Partially initialized and read-only nested objects are allowed; socket and timeout fields remain unread. The first candidate left one pointer-value check open at 306/307; the explicit guarded object-pointer requirement closes 307/307. Both caller replays closed 15/15, but the final preconditions are separately validated at all 133 call sites.

OpenConnection and ReceiveData initially hit WP translation errors in automatically generated unbounded callee pointer ranges: the opaque socket handle in tlsSetSocketCallbacks and the receive data pointer. Fresh runs use **-generated-spec-mode safe**, retaining unspecified external effects instead of generating those ranges. The exported specifications contain no false preconditions. Explicit checks prove every external call unreachable under the target scopes, so no successful callee behavior is assumed. Earlier combined-only successes (15/15 and 11/11) and translation failures are preserved. No external body or model was changed.

OpenConnection retains callback-cast and unsupported function-pointer validity warnings. The entire TLS/callback path is excluded by the proved scope; no callback validity is certified. Socket, TLS, WebSocket, locking and polling branches remain in source and parsed output. No live-connection, handshake, receive or polling behavior is certified.

Thirty-three proof control jobs and ten strict caller compilations pass. Controls reject false posts, removed guards and a wrong counter value, and validate effect exclusion and pointer/counter requirements. Parsed bodies, declarations, generated specifications, source tokens, preprocessing and frozen inputs pass audit. All 251 caller preconditions, 469 caller assertions and ten From rows pass. Policy tests: 31 passed. Feature tests: 15 passed.

Forty-six native source fixtures pass with original sources, ASan/UBSan and no helper replacements: 40 unknown-protocol cases, four missing-handle wait cases and two receive-counter alias cases with complete byte-frame comparisons. O3/LTO can eliminate calls, so these counts do not represent retained runtime calls or exhaustive dynamic-domain execution.

[Evidence and failed attempts](mqtt-transport-errors-results.json), candidate patches: [OpenConnection](mqtt-transport-errors-OpenConnection-proof.patch), [EstablishConnection](mqtt-transport-errors-EstablishConnection-proof.patch), [SendData](mqtt-transport-errors-SendData-proof.patch), [ReceiveData](mqtt-transport-errors-ReceiveData-proof.patch), [WaitForData](mqtt-transport-errors-WaitForData-proof.patch). Four verify_mqtt_transport_errors*.py replay drivers are listed with hashes in the evidence. Use fresh output directories and --help; raw evidence is under out-mqtt-transport-errors-next and out-mqtt-transport-errors-baseline.
