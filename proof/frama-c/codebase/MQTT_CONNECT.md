# MQTT Connect scoped transitions

The general mqttClientConnect function remains **unreviewed**. These annotation-only candidates prove rejection/already-connected paths and the non-TLS PACKET_RECEIVED-to-IDLE transition. TLS remains enabled and WebSocket support remains disabled, matching the client baseline. The baseline parsed and passed integrity checks but hit its wall timeout. Production C/H, the target registry and library models are unchanged.

| Scope | Independent | Runtime checks | Combined | Caller preconditions / assertions | From |
| --- | ---: | ---: | ---: | ---: | --- |
| Invalid parameters, already connected, unsupported protocol and inactive states | 496/496 | 195/195 | 75/75 | 196 / 293 | 6 Valid |
| Saved packet, original loop | 133/133 | 60/60 | 33/33 | 24 / 48 | 1 Valid, 2 Unknown |
| Same saved packet scope, two prefix iterations unfolded | 325/325 | 164/164 | 31/31 | 24 / 48 | 3 Valid |

The error scope preserves all NULL parameter combinations. IDLE (state 3) returns NO_ERROR without writes and permits a read-only context with other fields uninitialized. States 0 and 1 require a protocol other than TCP/TLS and return INVALID_PROTOCOL. Other allowed inactive states return NOT_CONNECTED. Non-IDLE paths clear only state; resource-free TCP/TLS handles are required only where cleanup reads them. States 2, 4, 6, 8 and 9 are excluded from this candidate. Seven guarded requirements, twelve loop invariants and a decreasing variant describe this scope. Actual OpenConnection, EstablishConnection, CloseConnection and ChangeState bodies are inlined.

The saved-packet candidate starts in state 9, requires a non-NULL address and a protocol other than TLS, and writes state 3 and packetType INVALID before returning NO_ERROR. Six requirements and seven invariants cover only the fields read or written. Socket, packet storage, timestamps, timeout and server-address bytes may remain uninitialized. Actual SaveSession and ChangeState bodies are inlined. Caller scalar ranges cover the full protocol, port and signed cleanSession domains relevant to these scopes; the server address is never dereferenced.

Original Typed runs introduced implicit separation from systemTicks. Final runs use **-wp-alias-vars systemTicks**, and their logs contain no additional memory-model hypotheses. The error replay closes 496/496 without the optional two checked cuts used in a supplementary 498/498 run. Two alias-model runs initially hit a 180-second wall limit during goal generation/simplification; exact-source fresh 600-second replays close 496/496 and 325/325. These were wall timeouts, not evidence of false obligations.

For the saved transition, ordinary From retains a conservative loop SELF dependency for the two output fields. Increasing Eva's minimum loop unroll alone leaves both Unknown. Kernel **-ulevel 2** closes all three From rows while retaining a residual loop in the parsed body. Its complete independent 325-goal replay also closes; the original 133-goal loop/variant proof remains recorded. This transformation unfolds a prefix and does not assume that execution stops after two iterations.

All external effects, including the TLS initialization callback in the error view, are proved unreachable in the scoped paths. Safe generated-spec mode leaves external effects unspecified, with no false generated preconditions or assumed statement contracts. Controls validate all 24, 10 and 26 parsed effect-call sites in the error, saved and unfolded views. The corrected audit accounts for renamed inlined callback locals. Unsupported function-pointer validity remains a tool limitation outside these scopes; there is no live network/handshake or TLS session-saving certificate.

Twenty-two control jobs reject false posts, removed state/protocol guards, wrong state values and non-decreasing loop variants. Guard controls occur before loop invariants. Four strict caller compilations plus the separate Eva-unroll caller check pass. Matched contracts, source tokens, preprocessing, residual loops and frozen manifests pass audit.

Native ASan/UBSan checks pass 40 original-source error/already-connected fixtures with full byte-frame oracles where writable and a static read-only connected fixture. Six saved-transition fixtures **fail linking** because GCC retains unrelated helper references through the two-iteration loop; no binary ran for them. An additional unfrozen compiler-peeling diagnostic also fails linking and is not accepted evidence. No helper stubs, ignored unresolved symbols or production changes were used. O3/LTO can eliminate fixed calls; these counts describe source fixtures, not retained runtime calls.

Policy tests: 31 passed. Feature tests: 15 passed. This is one joint test batch with the lifecycle changes, with copied-log provenance recorded. These checks do not recertify earlier proof families.

[Evidence and failed attempts](mqtt-connect-results.json), [error-path patch](mqtt-connect-errors-proof.patch), [saved-transition patch](mqtt-connect-saved-proof.patch). Seven verify_mqtt_connect*.py drivers are recorded with hashes. Run from the CycloneTCP root, use --help and fresh output directories. For final independent results, run the alias candidate and then the replay driver with --wall-timeout 600. Raw evidence is under out-mqtt-connect-next and out-mqtt-connect-baseline.
