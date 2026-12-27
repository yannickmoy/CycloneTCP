# MQTT-SN transport no-op scopes

Four scoped helpers close independent and caller-based proofs. General helpers remain unreviewed. Production C/H, target registry and installed models are unchanged.

| Function | Independent | Runtime checks | Combined | Caller requirements / assertions | From |
| --- | ---: | ---: | ---: | ---: | --- |
| EstablishConnection | 27/27 | 15/15 | 9/9 | 18 / 33 | 1 Valid |
| ShutdownConnection | 14/14 | 6/6 | 8/8 | 18 / 33 | 1 Valid |
| SaveSession | 15/15 | 7/7 | 8/8 | 18 / 33 | 1 Valid |
| CloseConnection | 27/27 | 16/16 | 9/9 | 33 / 30 | assigns nothing |

EstablishConnection, ShutdownConnection and SaveSession return NO_ERROR without writes whenever transportProtocol is not DTLS(2). This includes UDP(1) and other native unsigned32 enum representations. Only that field must be readable and initialized; context state, socket, DTLS handles, gateway address and session data may remain uninitialized and unwritten. The contracts describe existing behavior for nonstandard transport encodings rather than adding protocol validation.

CloseConnection requires readable initialized transport and socket fields with a null socket. If the transport is DTLS, its DTLS-context field must also be readable, initialized and null. Otherwise the DTLS field is not read. Under these requirements the function has no writes. Read-only contexts are admitted by all four scopes. CloseConnection is void and assigns nothing, so it has no From row; the three returned-error dependencies validate separately.

MQTT-SN and DTLS remain enabled in the pinned C11/x86_64 profile. All DTLS/socket branches remain parsed and excluded by scope requirements. No bodyless callee specification establishes the no-op outcomes: six checked false assertions exclude all called helper statements (Establish2, Shutdown1, Save1, Close2). This certifies the stated paths only and does not prove a DTLS handshake, session save, shutdown or resource release. Unsupported alignment/valid_function guards are not claimed covered.

Abstract callers cover transport intervals0..1,3..INT_MAX,INT_MAX+1..UINT_MAX, plus DTLS2 for empty CloseConnection. The other context fields remain uninitialized in these callers. Six read-only protocol cases per returning helper and seven for CloseConnection supplement the interval callers. All87 requirements and129 caller assertions are Valid in the final combined reports. All three From rows are Valid. Eva-only Unknown relational posts remain in the separate raw exports; independent WP and combined records close them.

Eighteen control jobs meet expectations: four false postconditions remain unproved; three non-DTLS guards and two CloseConnection resource guards prove and fail when their corresponding requirement is removed; all six effect-exclusion assertions prove. Eight strict baseline/candidate callers compile. Matched C/H contracts, original executable tokens, identical native preprocessing, exact nonempty schedules and frozen input manifests pass audit.

Final native ASan/UBSan replay passes25 original-body binaries containing43 source calls. Eighteen binaries exercise each returning helper with read-only and partially initialized contexts (36 calls); seven CloseConnection binaries call only the read-only context. Protocols0,1,3,INT_MAX,INT_MAX+1,UINT_MAX are tested, with DTLS2 added for CloseConnection. No helper replacements are linked. O3/LTO can eliminate calls, so these are source-fixture counts, not guaranteed runtime calls. ASan/UBSan do not validate every uninitialized-read property; those claims rely on the formal callers.

The first native batch passed the18 returning-helper fixtures but all seven CloseConnection binaries failed linking: adding their partial-context calls retained socketClose/tlsFree references. A separate read-only-only batch passed those seven, then the final driver replayed the accepted combination in fresh outputs. Native partial-context CloseConnection coverage is not claimed by this batch. The previous connection-entry report contains separately instrumented original cleanup tests and is not recounted here.

All four automatic general baselines hit the wall limit. Candidate command templates reuse the identifier baseline's identical client feature profile with the transport source and target selections explicitly replaced; the fresh transport baseline is retained separately. Proof-policy31 and feature15 tests pass. Two maintained drivers and four annotation-only patches accompany the evidence.

Use verify_mqtt_sn_transport_scopes.py --function EstablishConnection|ShutdownConnection|SaveSession|CloseConnection, --run out-mqtt-sn-identifier-baseline and a fresh --out directory. Native replay is _native_final.py. [Detailed evidence](mqtt-sn-transport-scopes-results.json). Raw artifacts: out-mqtt-sn-transport-scopes-next and out-mqtt-sn-transport-scopes-baseline.
