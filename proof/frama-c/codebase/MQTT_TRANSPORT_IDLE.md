# MQTT resource-free cleanup and unsupported protocols

The five general functions remain **unreviewed**. These isolated candidates prove the scopes below with unchanged executable C. Baselines parsed successfully but all five timed out. Production C/H and the registry are unchanged.

| Function | Independent | Runtime checks | Combined caller replay | Caller preconditions / assertions | From |
| --- | ---: | ---: | ---: | ---: | ---: |
| Close | 74/74 | 39/39 | 10/10 | 24 / 48 | 3 Valid |
| Disconnect | 319/319 | 105/105 | 46/46 | 217 / 263 | 6 Valid |
| CloseConnection | 54/54 | 36/36 | 9/9 | 60 / 88 | No outputs |
| ShutdownConnection | 88/88 | 40/40 | 9/9 | 14 / 47 | 1 Valid |
| SaveSession | 15/15 | 7/7 | 6/6 | 22 / 67 | 1 Valid |

TLS is enabled in both source profiles. The transport profile also enables WS, WSS and WebSocket TLS; the public client profile has WebSocket disabled. These feature selections are preserved, not changed to obtain a proof.

CloseConnection allows a read-only context and requires only the protocol and reached handle fields initialized. TCP needs a NULL socket; TLS needs NULL socket and TLS context; WS/WSS need NULL WebSocket. Unknown protocols need no handle initialization. It performs no writes. As a void function without outputs, it has no From clauses to validate.

ShutdownConnection returns `ERROR_INVALID_PROTOCOL` without writes for every protocol other than 1, 2, 3 and 4 in its enabled profile. SaveSession returns `NO_ERROR` without writes for every protocol except TLS (2), including WS/WSS. Only the protocol field needs to be readable and initialized.

Close handles NULL context with `ERROR_INVALID_PARAMETER`. Otherwise, under its resource-free TCP/TLS or unknown-protocol scope, it writes only state zero and returns `NO_ERROR`. State need not be initialized beforehand. The proof includes actual CloseConnection and ChangeState bodies.

Disconnect permits NULL context and read-only state zero without requiring any other initialized field. It excludes active states 3, 4 and 6. Other states require a writable state field and resource-free handles; disconnecting state 10 additionally requires an unsupported protocol. State zero returns `NO_ERROR` without writes. Other non-10 states return `ERROR_NOT_CONNECTED` and clear state; state 10 returns `ERROR_INVALID_PROTOCOL` and clears state. Actual ShutdownConnection, CloseConnection and ChangeState bodies are included. Twelve loop invariants and a decreasing variant are proved.

The first CloseConnection candidate omitted WebSocket guards and left 9 of 54 goals open. The first Disconnect candidate closed 282/313 but lacked error/state relations needed for cleanup. Three additional checked invariants close 319/319. Earlier dependency clauses omitted actual address and branch-control dependencies; the final clauses account for context, state and, on the unsupported-protocol branch, protocol. All eleven final From rows pass. Earlier incomplete attempts are retained.

Eighty-three native source fixtures pass with original sources, ASan/UBSan and no helper replacements: 19 read-only transport cases, 62 non-NULL cleanup cases with complete byte-frame comparisons, and two NULL-wrapper cases. O3/LTO can eliminate calls, so these are source-fixture counts, not retained runtime calls. The initial frame-snapshot arrangement prevented specialization and left 62 binaries unable to link; independently constructing the expected frame after the call resolves that test limitation without changing production code.

Thirty-seven proof control jobs and fourteen strict compilations pass (twelve distinct caller inputs). They check false and wrong-state posts, resource/protocol/state guards, effect exclusion and a rejected zero variant. Ten controls were rerun against the final dependency views. Parsed bodies, inlining, declarations, source tokens, preprocessing and frozen inputs pass audit. Policy tests: 31 passed. Feature tests: 15 passed.

[Evidence and failed attempts](mqtt-transport-idle-results.json), candidate patches: [Close](mqtt-transport-idle-Close-proof.patch), [Disconnect](mqtt-transport-idle-Disconnect-proof.patch), [CloseConnection](mqtt-transport-idle-CloseConnection-proof.patch), [ShutdownConnection](mqtt-transport-idle-ShutdownConnection-proof.patch), [SaveSession](mqtt-transport-idle-SaveSession-proof.patch). Seven `verify_mqtt_transport_idle*.py` replay drivers are listed with hashes in the evidence. Use fresh output directories and `--help`; raw evidence is under `out-mqtt-transport-idle-next` and `out-mqtt-transport-idle-baseline`.
