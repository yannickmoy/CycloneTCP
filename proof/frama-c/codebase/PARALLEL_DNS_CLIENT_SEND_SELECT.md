# DNS SendQuery and SelectNextServer investigation

Reviewed, accepted and certified remain false. Functional formatting, return, memory/frame/dependency and caller verification only. No general API, successful delivery, primitive, randomness-quality, authenticity or cryptographic-security claim.

Send's guarded initial reads and early invalid-type/exhausted-index behaviors do not form a complete safe-input domain. Invalid type reads only type. Supported families form an interface-context member address before checking exhausted index, then scan and write serverIpAddr before allocation. Failed allocation leaves name/id/port unused but preserves prefix reads and server writes. Whole IpAddr copies can include unused union/padding; native claims concern selected initialized members. Encoder zero and SetLength status are ignored; actual UDP status is returned after free.

Select caches interface, increments unsigned index with wrap, obtains an identifier through the unchanged functional helper, sets retry count and calls Send. Success samples actual time and adjusts timeout/retries; failure uses cached interface and reread port to unregister before FAILED. Callback/table/lifetime/alias and general network obligations remain open.

Pilot full Send379 and Select42 and exhausted selections82 timed out90s without JSON. After that freeze, precisely two C-only loop annotations were added: checked initialization/preservation, index bounds/frame and variant. All four initial C/H function contracts and helper clauses remain byte-identical; no extra entry requirement, list preservation or destination-initialization bridge was supplied.

Final full Send408/Select42, UDP122, general131/34, caller136/466 and combined724 all timed out90s without JSON. Loop-flow24/24 exports zero runtime checks; frames246/248, invalid-type82/82 and exhausted81/82 export zero runtime checks and overlap. Select post0/1 remains open. These schedules are not additive or full target proofs. Removed-requirement selected schedules are insensitive to the omitted input checks; existing frame timeouts do not show detection. Full helper, runtime, initialization, termination and caller obligations remain separate.

Thirty-three finite Eva/From contexts retain every selected and full property row. Sparse IPv6 zero-list input returns before allocation natively; Eva's unsupported memcmp fallback can admit a path to deliberately unused id and report Invalid/unreachable. This remains nonpositive, without initializing unused fields or changing the model. Dead/pruned paths and valid dependency rows do not establish caller closure.

Native original/early plain and sanitized matrices each cover9early,4zero-list scans,16formatted sends,8selections,3Resolve,2Tick,2actual Response-error calls and10malformed-name checks. Actual22allocation/free/resize,20UDP,15unregister and5clock observations are recorded. Fourteen interposed identifier calls do not count every internally bound helper call or establish randomness quality. Seven observers delegate to actual bodies and preserve returns; four backend exclusions are abort-only. All observed selection outcomes are real source/network errors; Select success is not covered.

Twelve abort controls per view include NULL entries/interfaces, unterminated name, reached IPv4/IPv6 backends, four direct exclusions and an off-domain encoder-overlap case. The latter is ASan stack-buffer-overflow WRITE1 at b+64 before the trailing assertion: a live64-byte buffer beginning x+NUL is used as both source and destination, violating the existing helper separation requirement. Frozen binding-profile metadata still says “assertion failure, not a sanitizer witness”; that text is preserved as erroneous historical metadata and is superseded by postprocessing-correction.json and all four hash-bound raw logs. Failed validation01 is preserved; no proof/native rerun followed the correction.

Real32MiB allocation-failure child runs retain actual UDP buffers, then exercise sparse sends and Select/Tick prefixes and free held blocks. Retained counts are environmental, not a resource theorem. Local malformed questions of total16 need17bytes after actual parsing; no delivery or network acceptance follows. Unsupported aliases/lifetimes and portable object-provenance guarantees remain outside finite native observations.

The92assets,18reports,5input manifests,2395raw files,47951prior hashes and8135current inputs are sealed. Fifty-seven complete CSVs preserve four literal behavior continuations. Eighteen native compile units and36 actual-M dependency units are checked, with only socket_misc sign-comparison exceptions. All751 share files and eight executables are frozen; actual-M is not an exhaustive SDK/runtime image. The omitted generated dnsSendQuery callee interface plus two strategy units is explicit. Normalized helper declarations are unannotated while definitions retain unchanged merged contracts. Production executable code and installed models remain unchanged.

| Schedule | Coordinator result | Runtime checks Valid/total |
|---|---:|---:|
| formal/independent-send | No JSON; announced 408 | Unavailable |
| formal/independent-select | No JSON; announced 42 | Unavailable |
| formal/send-loop-flow | 24/24 | 0/0 |
| formal/send-frames | 246/248 | 0/0 |
| formal/selected-invalid_type | 82/82 | 0/0 |
| formal/selected-exhausted_v4 | 81/82 | 0/0 |
| formal/selected-exhausted_v6 | 81/82 | 0/0 |
| formal/selected-select-post | 0/1 | 0/0 |
| formal/helper-dnsEncodeName | 79/83 | 37/37 |
| formal/helper-udpAllocBuffer | 4/7 | 2/5 |
| formal/helper-ipAllocBuffer | 6/9 | 4/7 |
| formal/helper-netBufferAlloc | 22/35 | 17/25 |
| formal/helper-netBufferAt | 25/39 | 13/19 |
| formal/helper-netBufferSetLength | 110/127 | 62/73 |
| formal/helper-netBufferFree | 9/11 | 0/0 |
| formal/helper-memPoolAlloc | 4/6 | 1/2 |
| formal/helper-memPoolFree | 3/4 | 0/0 |
| formal/helper-osAllocMem | 2/3 | 0/1 |
| formal/helper-osFreeMem | 2/3 | 0/0 |
| formal/helper-udpSendBuffer | No JSON; announced 122 | Unavailable |
| formal/helper-udpUnregisterRxCallback | 62/64 | 21/23 |
| formal/helper-swapInt16 | 2/2 | 0/0 |
| formal/false-send-post | 1/2 | 0/0 |
| formal/false-select-post | 0/2 | 0/0 |
| formal/missing-type-invalid | 82/82 | 0/0 |
| formal/missing-interface-exhausted | 81/82 | 0/0 |
| formal/fixture-callers | 16/24 | 0/0 |
| formal/general-send | No JSON; announced 131 | Unavailable |
| formal/general-select | No JSON; announced 34 | Unavailable |
| formal/affected-caller-requirements | No JSON; announced 136 | Unavailable |
| formal/ordinary-callers | No JSON; announced 466 | Unavailable |
| formal/combined-target-helpers | No JSON; announced 724 | Unavailable |

Two loop annotations preserve the initial entry/helper contracts. Full targets remain incomplete; overlapping zero-runtime loop/frame/behavior selections are not a combined proof. Native error/caller observations are finite and allocation counts environmental. Frozen binding metadata mislabels the overlap control; hash-bound raw ASan logs and the correction supersede that wording.

Goal outcome differences: {"formal/helper-udpUnregisterRxCallback": [{"behavior": "", "coordinator_passed": true, "function": "udpUnregisterRxCallback", "goal": "typed_udpUnregisterRxCallback_loop_invariant_7_preserved", "property": "udpUnregisterRxCallback_loop_invariant_7", "worker_passed": false}]}

Stage status differences: {}

Warning differences: {"formal/helper-udpSendBuffer": {"coordinator": {"Cast with incompatible pointers types": 16, "Using specification of function mdnsCompareName": 0, "\\aligned not supported": 1, "\\valid_function not supported": 1, "\\valid_function not yet implemented": 0, "incomplete": 0, "might be unsound": 25, "unbound variable in of_term": 199, "unsupported logic": 0}, "worker": {"Cast with incompatible pointers types": 16, "Using specification of function mdnsCompareName": 0, "\\aligned not supported": 1, "\\valid_function not supported": 1, "\\valid_function not yet implemented": 0, "incomplete": 0, "might be unsound": 25, "unbound variable in of_term": 167, "unsupported logic": 0}}, "formal/independent-send": {"coordinator": {"Cast with incompatible pointers types": 15, "Using specification of function mdnsCompareName": 0, "\\aligned not supported": 1, "\\valid_function not supported": 1, "\\valid_function not yet implemented": 0, "incomplete": 0, "might be unsound": 6, "unbound variable in of_term": 69, "unsupported logic": 0}, "worker": {"Cast with incompatible pointers types": 15, "Using specification of function mdnsCompareName": 0, "\\aligned not supported": 1, "\\valid_function not supported": 1, "\\valid_function not yet implemented": 0, "incomplete": 0, "might be unsound": 6, "unbound variable in of_term": 78, "unsupported logic": 0}}}

Native allocation-failure count variance (environment-dependent): {"early": {"coordinator_retained": 19682, "limit_bytes": 33554432, "qualification": "Actual libc failure; environmental counts need not match and are not a resource theorem.", "worker_retained": 19682}, "original": {"coordinator_retained": 19682, "limit_bytes": 33554432, "qualification": "Actual libc failure; environmental counts need not match and are not a resource theorem.", "worker_retained": 19682}}

Raw CSV review reconstructs all 57 paired exports byte for byte (114 files; eight physical behavior continuations across both copies). Generated builtin directory variance is paired exactly: 684 autoIpChangeState and 114 ethUpdateErrorStats rows, with all other fields and multiplicity retained. Seven UDP unregister registry status rows differ with the other six fields identical; these accompany one independently identified WP loop invariant goal improvement and are not seven additional proofs. The original qualification reader rejected this actual status variance before any review mutation; its bytes and the exact corrected qualification are retained.
