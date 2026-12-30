# Parallel mDNS client query sending

**Investigated; reviewed=false, accepted=false, certified=false.** The candidate adds only a normal-return set to mdnsClientSendQuery. Inputs remain unrestricted, write effects open, terminates false and exits true. No production executable/model/configuration change or general API certificate.

The worker's refined target exported15/40 goals (RTE12/31); its selected return post passed1/1. This is conditional on added helper posts. In particular selected mdnsCreateMessage post0/1 failed Why3 translation with unbound variable in of_term and undefined ChunkDesc array-size/Typed warnings. This is neither a timeout nor a counterexample. Selected SendMessage/SetLength posts1/1 do not close their full obligations. Worker full Create23/86, Delete4/14, SetLength111/128; full Send76, UDP122, caller56/200 and combined427 schedules reached90s without JSON. Pilot40/noJSON and selectedpost0/1 remain separate, with no best-of aggregation.

The single refinement adds only return-set posts independently at each original C/H location. All prior clauses remain byte-preserved, including SetLength's stronger C versus weaker header contract. There is no initialized-output/freshness/allocator-success bridge. Primary/helper/ordinary-caller/combined schedules and actual requirement cuts stay separate. Zero extracted target cuts on a missing caller report is not caller closure.

CreateMessage precedes all entry/name reads: actual resource failure may leave NULL or uninitialized live entries unused. Successful creation has distinct reached name/type/interface and ownership requirements. Encoder0 is ignored, producing ten tested malformed questions; unsupported types0/48/99 leave question fields untouched, and observers deliberately avoid reading those bytes. Actual no-address UDP errors are ignored by SendMessage, so NO_ERROR is not evidence of delivery.

Each original/refined native view runs plain and ASan/UBSan matrices with19direct calls,2actual Resolve and2actual dnsTick callers,23actual Create/Send/Delete calls,46UDP attempts and6clock samples. Five observers delegate actual bodies without replacing results. Three sanitizer controls, two actual IP-family paths to excluded backend, and five direct exclusion controls run per view. A separate32MiB real allocation-failure child checks NULL/sparse entry and timer failure before actual cleanup; retained counts are environment-specific. Native01 duplicate0/ANY is retained historically; native02 changes only that fixture value to48.

Twenty finite Eva/From contexts retain full nonvalid/Dead/pruned/fallback rows. False-post WP controls export normal and false posts separately; false posts remain unproved and finite Eva marks them Invalid. No target From is invented for open heap/network effects; zero rows is not a dependency certificate.

The measured profile retains IPv4/IPv6 and DNS/MDNS/NBNS/LLMNR, no-RTOS and disabled DNS/MDNS tracing/responder features. Only two actual strategy units are omitted; no generated callee-interface argument occurs in this frontend. Installed libraries, original callee contracts, Typed limitations and unsupported checks remain assumptions/gaps. All751 installed share files/eight selected tools and actual consumed native -M dependencies are frozen; this is not exhaustive SDK/OS/plugin capture. Strict native exceptions permit socket_misc sign-comparison diagnostics only. Coordinator replays compare all captured project C/H, exact generated views, full seven-column properties, argv, unique four-field goal identities, valid passed verdicts, schedules, warnings, native bindings and history. No native finite result proves universal memory safety, ownership, initialization, concurrency or network delivery.

The fresh coordinator schedules and any outcome differences follow. Worker limitations above remain applicable even if individual fresh solver outcomes differ.

| Schedule | Coordinator result | Runtime checks Valid/total |
|---|---:|---:|
| formal/independent-return-set | 15/40 | 12/31 |
| formal/selected-return-post | 1/1 | 0/0 |
| formal/helper-mdnsCreateMessage | 23/86 | 21/77 |
| formal/helper-mdnsDeleteMessage | 4/14 | 2/8 |
| formal/helper-mdnsSendMessage | No JSON; announced 76 | Unavailable |
| formal/helper-dnsEncodeName | 79/83 | 37/37 |
| formal/helper-udpAllocBuffer | 4/7 | 2/5 |
| formal/helper-ipAllocBuffer | 6/9 | 4/7 |
| formal/helper-netBufferAlloc | 22/35 | 17/25 |
| formal/helper-netBufferAt | 25/39 | 13/19 |
| formal/helper-netBufferSetLength | No JSON; announced 128 | Unavailable |
| formal/helper-netBufferFree | 9/11 | 0/0 |
| formal/helper-memPoolAlloc | 4/6 | 1/2 |
| formal/helper-memPoolFree | 3/4 | 0/0 |
| formal/helper-osAllocMem | 2/3 | 0/1 |
| formal/helper-osFreeMem | 2/3 | 0/0 |
| formal/helper-udpSendBuffer | No JSON; announced 122 | Unavailable |
| formal/helper-swapInt16 | 2/2 | 0/0 |
| formal/selected-post-mdnsCreateMessage | 0/1 | 0/0 |
| formal/selected-post-mdnsSendMessage | 1/1 | 0/0 |
| formal/selected-post-netBufferSetLength | 1/1 | 0/0 |
| formal/false-length-post | 1/2 | 0/0 |
| formal/false-return-post | 1/2 | 0/0 |
| formal/fixture-send-v4 | 1/3 | 0/0 |
| formal/general-target | 14/39 | 12/31 |
| formal/affected-caller-requirements | No JSON; announced 56 | Unavailable |
| formal/affected-helper-requirements | 0/16 | 0/0 |
| formal/ordinary-callers | No JSON; announced 200 | Unavailable |
| formal/combined-target-helpers | No JSON; announced 427 | Unavailable |

Post-only return-set target remains conditional on helper additions. Worker Create selected post0/1 is a Why3 translation failure. Full safety/frame/helper/caller obligations remain open; fresh selected-post outcomes do not establish closure. Native formatting/error/caller observations are finite and allocation counts environmental.

Goal outcome differences: {}

Stage status differences: {"formal/helper-netBufferSetLength": {"coordinator": {"returncode": null, "schedules": ["128"], "timeout": 90}, "worker": {"returncode": 0, "schedules": ["128"], "timeout": null}}}

Warning differences: {"formal/helper-netBufferSetLength": {"coordinator": {"Cast with incompatible pointers types": 0, "Using specification of function mdnsCompareName": 0, "\\aligned not supported": 1, "\\valid_function not supported": 1, "\\valid_function not yet implemented": 0, "incomplete": 0, "might be unsound": 0, "unbound variable in of_term": 0, "unsupported logic": 0}, "worker": {"Cast with incompatible pointers types": 0, "Using specification of function mdnsCompareName": 0, "\\aligned not supported": 1, "\\valid_function not supported": 1, "\\valid_function not yet implemented": 0, "incomplete": 4, "might be unsound": 0, "unbound variable in of_term": 0, "unsupported logic": 0}}, "formal/helper-udpSendBuffer": {"coordinator": {"Cast with incompatible pointers types": 16, "Using specification of function mdnsCompareName": 0, "\\aligned not supported": 1, "\\valid_function not supported": 1, "\\valid_function not yet implemented": 0, "incomplete": 0, "might be unsound": 25, "unbound variable in of_term": 210, "unsupported logic": 0}, "worker": {"Cast with incompatible pointers types": 16, "Using specification of function mdnsCompareName": 0, "\\aligned not supported": 1, "\\valid_function not supported": 1, "\\valid_function not yet implemented": 0, "incomplete": 0, "might be unsound": 25, "unbound variable in of_term": 189, "unsupported logic": 0}}}

Native allocation-failure count variance (environment-dependent): {"original": {"coordinator_retained": 18463, "limit_bytes": 33554432, "qualification": "Actual libc failure; environmental counts need not match and are not a resource theorem.", "worker_retained": 18463}, "return-set": {"coordinator_retained": 18463, "limit_bytes": 33554432, "qualification": "Actual libc failure; environmental counts need not match and are not a resource theorem.", "worker_retained": 18463}}

Fresh coordinator replay has23 complete and6 missing WP schedules. The fixed90-second SetLength run did not export JSON/CSV; its historical111/128 result is retained separately and is not fresh evidence. Paired43CSV reports differ only in516autoIpChangeState and86ethUpdateErrorStats generated-directory rows, with all other six fields and duplicate multiplicities equal. The historical44th CSV is the missing fresh SetLength export. Full raw hashes, status/warning variance and the read-only reader index correction are in coordinator-review.json.
