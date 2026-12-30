# DNS Resolve and ProcessResponse investigation

Reviewed, accepted and certified remain false. Selected early behaviors are separate from unresolved full targets, runtime safety, helper and ordinary caller obligations. No general API, lifetime, authenticity or delivery certificate is claimed. Production executable tokens and existing helper contracts remain unchanged.

Resolve consumes strlen before interface/output access. Its long-name contract requires initialized readable terminated name storage and returns ERROR_INVALID_LENGTH. Response copies interface->netContext before unsigned total-minus-offset and asks actual netBufferAt for the computed payload. Empty buffer with positive offset can return NULL after wrapped subtraction in the actual body, while the existing helper no-overflow precondition excludes that formal context. Native behavior does not repair this pruning.

The first matched Response C/H contract failed parsing because NetInterface is incomplete in the public header; no proof goals were scheduled. The single approved placement correction retains the new guarded Response contract at the C definition and leaves its public header original. Resolve C/H clauses match. Old target/helper clauses and normalized declaration/definition differences remain audited; this is a body-contract investigation, not public-header closure.

Worker selected long-name64/64 and short-message106/106 schedules export zero RTE. Full Resolve180 and Response326 announced goals time out at90seconds without JSON. Missing-name and missing-context selected controls also pass64/64 and106/106 with zero RTE and are insensitive. False-post controls fail the actual inserted postconditions. Long-name From remains Unknown: actual indirect byte dependencies are absent from the candidate's declared indirect range. No refinement silently repairs it.

Pilot02 and complement03 execute disjoint substantive invocation identities with identical generated C/H and fixtures. Four actual exported goal-overlap pairs are explicitly retained; invocation partitioning is not a disjoint goal partition or a whole-function inventory. Thirty WP stages and55 finite Eva contexts retain missing, unsupported, Unknown, Invalid, Dead and pruned outcomes. The fixture caller WP exits before scheduling because unsized-array validity is unsupported. General Resolve114/Response218, ordinary callers66 and combined747 announcements time out without JSON. Actual Resolve caller cuts are0/2; zero named direct Response cuts do not close dynamic callback callers.

Independent helper results remain separate: Find22/41, Create40 announced without JSON, Delete36/36, Encode79/83, Parse59/72, Compare55/78, Source5/23, Length24/24, At25/39, Register70/71, Unregister61/64, DynamicPort5/17, locks4/5 each and swaps2/2 each. Delete's modular unregister contract and all standard library/model dependencies remain explicit. No arbitrary callback preservation or successful substitute provider is assumed.

Both native original/candidate plain and sanitized positives observe24 early,16 cache,6 creation,126 rejection,64 answer, two ordinary caller, two readonly and three alias cases. Actual response stores addresses before clock/timestamp/TTL rereads, and TTL multiplication can wrap before clamping. Exact output self-alias and a name pointer inside a cache slot cleared by actual creation are finite observations. Registered callbacks invoke actual Response and actual unregister changes subsequent table iterations. Full-table oldest cache eviction and active ownership cleanup are outside this successful finite matrix.

Thirteen controls per view retain their actual categories, including NULL/storage/extent failures, off-domain encoder-overlap ASan WRITE1 and the captured ABI output-over-interface misalignment. Four excluded backends abort explicitly. Eight delegating observers preserve actual returns/writes. Native01 failed before execution on fixture system-header ordering and hidden MAP_ANONYMOUS; native02 changes only fixture include order and _DEFAULT_SOURCE. Strict builds retain only the existing socket_misc sign-compare exception.

Separate32MiB actual allocation-exhaustion children check two-family Resolve cache/registration/server prefix writes and real cleanup. Retained allocation counts are environment-specific. DNS cache entries are borrowed context slots, not heap allocations; the full-table native case concerns the UDP callback table. General allocation, alias, callback, lifetime, packed-cast and effective-type guarantees remain open.

The138 assets,19 report artifacts, six input manifests,2075 raw files,50448 prior hashes and8233 current inputs are sealed. All751 installed share files and eight executables are captured; native headers use actual GCC dependencies, without an exhaustive SDK/runtime claim. Consumed native and project proof-header hashes are pinned against the reference. All34 direct C/H,2282 project source comparisons, exact omitted generated Resolve interface plus two strategy units, full seven-field property multiplicity/continuations, actual source ordering and parsed contracts are checked. No model change, initialization bridge, raised limit, synthetic inventory or summed certificate is used.

| Schedule | Coordinator result | Runtime checks Valid/total |
|---|---:|---:|
| pilot/independent-resolve | No JSON; announced 180 | Unavailable |
| pilot/selected-long-name | 64/64 | 0/0 |
| pilot/independent-response | No JSON; announced 326 | Unavailable |
| pilot/selected-short-message | 106/106 | 0/0 |
| complement/helper-dnsFindEntry | 22/41 | 10/24 |
| complement/helper-dnsCreateEntry | No JSON; announced 40 | Unavailable |
| complement/helper-dnsDeleteEntry | 36/36 | 11/11 |
| complement/helper-dnsEncodeName | 79/83 | 37/37 |
| complement/helper-dnsParseName | 59/72 | 24/30 |
| complement/helper-dnsCompareName | 55/78 | 26/41 |
| complement/helper-dnsCheckSourceAddr | 5/23 | 3/17 |
| complement/helper-netBufferGetLength | 24/24 | 9/9 |
| complement/helper-netBufferAt | 25/39 | 13/19 |
| complement/helper-udpRegisterRxCallback | 70/71 | 21/22 |
| complement/helper-udpUnregisterRxCallback | 61/64 | 21/23 |
| complement/helper-udpGetDynamicPort | 5/17 | 3/7 |
| complement/helper-netLock | 4/5 | 1/1 |
| complement/helper-netUnlock | 4/5 | 1/1 |
| complement/helper-swapInt16 | 2/2 | 0/0 |
| complement/helper-swapInt32 | 2/2 | 0/0 |
| complement/false-resolve-post | 1/2 | 0/0 |
| complement/false-response-post | 0/1 | 0/0 |
| complement/missing-name-long | 64/64 | 0/0 |
| complement/missing-context-short | 106/106 | 0/0 |
| complement/general-resolve | No JSON; announced 114 | Unavailable |
| complement/general-response | No JSON; announced 218 | Unavailable |
| complement/affected-caller-requirements | 6/12 | 0/0 |
| complement/ordinary-callers | No JSON; announced 66 | Unavailable |
| complement/combined-target-helpers | No JSON; announced 747 | Unavailable |

Selected early behaviors omit global runtime checks. Response C-only placement retains the original public header; full targets/helpers/callers remain incomplete. Invocation partitioning is distinct from overlapping exported goal sets. Native observations are finite and allocation counts environmental.

Goal outcome differences: {}

Stage status differences: {}

Warning differences: {"complement/general-response": {"coordinator": {"Cast with incompatible pointers types": 21, "Using specification of function mdnsCompareName": 0, "\\aligned not supported": 1, "\\valid_function not supported": 1, "\\valid_function not yet implemented": 0, "incomplete": 0, "might be unsound": 2, "unbound variable in of_term": 176, "unsupported logic": 0}, "worker": {"Cast with incompatible pointers types": 21, "Using specification of function mdnsCompareName": 0, "\\aligned not supported": 1, "\\valid_function not supported": 1, "\\valid_function not yet implemented": 0, "incomplete": 0, "might be unsound": 2, "unbound variable in of_term": 202, "unsupported logic": 0}}, "pilot/independent-response": {"coordinator": {"Cast with incompatible pointers types": 21, "Using specification of function mdnsCompareName": 0, "\\aligned not supported": 1, "\\valid_function not supported": 1, "\\valid_function not yet implemented": 0, "incomplete": 0, "might be unsound": 2, "unbound variable in of_term": 201, "unsupported logic": 0}, "worker": {"Cast with incompatible pointers types": 21, "Using specification of function mdnsCompareName": 0, "\\aligned not supported": 1, "\\valid_function not supported": 1, "\\valid_function not yet implemented": 0, "incomplete": 0, "might be unsound": 2, "unbound variable in of_term": 192, "unsupported logic": 0}}}

Native allocation-failure count variance (environment-dependent): {"early": {"coordinator_retained": 19682, "limit_bytes": 33554432, "qualification": "Actual libc failure; environmental counts need not match and are not a resource theorem.", "worker_retained": 19682}, "original": {"coordinator_retained": 19682, "limit_bytes": 33554432, "qualification": "Actual libc failure; environmental counts need not match and are not a resource theorem.", "worker_retained": 19682}}
