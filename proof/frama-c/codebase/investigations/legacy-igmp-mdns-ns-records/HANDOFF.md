# mDNS Authority record processing investigation

Restricted early-return attempt; no general API, helper or public-caller certificate. reviewed=false; accepted=false; certified=false.

|Schedule|Valid/total|RTE valid/total|
|---|---:|---:|
|primary/dnsParseName|107/107|30/30|
|primary/mdnsResponderGetNextHostRecord|390/398|59/59|
|primary/mdnsResponderGetNextTiebreakerRecord|570/577|89/94|
|primary/mdnsResponderParseNsRecords|341/343|70/72|
|primary/swapInt16|2/2|0/0|
|evidence/combined-empty|88/88|0/0|
|evidence/combined-one6|88/88|0/0|
|evidence/false-dnsParseName|6/9|0/0|
|evidence/false-mdnsResponderGetNextHostRecord|0/1|0/0|
|evidence/false-mdnsResponderGetNextTiebreakerRecord|2/4|0/0|
|evidence/false-mdnsResponderParseNsRecords|21/23|0/0|
|evidence/modular-proofParserOutside|6/6|0/0|
|evidence/modular-proofReadonly|7/12|0/0|

Missing schedules, not certificates:
- primary/dnsCompareEncodedName: exit=wall_timeout, announced=266, JSON=False
- primary/mdnsCompareName: exit=wall_timeout, announced=306, JSON=False
- primary/mdnsCompareRecord: exit=wall_timeout, announced=148, JSON=False
- evidence/modular-proofEmpty: exit=1, announced=None, JSON=False
- evidence/modular-proofHostEmpty: exit=1, announced=None, JSON=False
- evidence/modular-proofHostOne: exit=wall_timeout, announced=None, JSON=False
- evidence/modular-proofOne4: exit=1, announced=None, JSON=False
- evidence/modular-proofOne6: exit=1, announced=None, JSON=False
- evidence/modular-proofRejected: exit=1, announced=None, JSON=False
- evidence/modular-proofTieEmpty: exit=wall_timeout, announced=None, JSON=False
- evidence/modular-proofTieRejected: exit=1, announced=None, JSON=False
- evidence/ordinary-false-separation: exit=1, announced=None, JSON=False
- evidence/ordinary-mdnsResponderProcessQuery: exit=wall_timeout, announced=1244, JSON=False

Domains and limitations:

Restricted functional memory/frame/dependency/termination investigation only. No general Authority processing, tiebreaker ordering, sorting, alias, callback or public receive-path certificate. Independent target/helpers, modular callers, actual Eva/From, saved contexts and finite native observations are separate. Missing/interrupted exports are diagnostic; no partition or prior-helper union is claimed.

Captured enabled dual-family mDNS profile: IPv4 slots1, IPv6 slots3, hostname32 characters/storage33, size_t64 and uint_t/int_t32, bool_t32, packed DNS header12/resource10, little endian, noRTOS, logical message limit1232. DNS-SD disabled; measured actual trace macros are unchanged. No inactive-family or logger theorem is transferred.

Primary requires readable initialized query.dnsHeader and pointed network-order nscount. Zero count leaves query.length and offset unused in Tie. Nonzero count additionally requires readable initialized length and offset<12 or offset>=length; no inference from logical length to physical storage. All four enabled host valid fields must be readable initialized and either all zero or exactly one nonzero. An active row must be readable to form its embedded record pointer, but payload bytes need no initialization. No whole-context initialization/writability, separation, hostname bytes or tieBreakLost read/write requirement is imposed. Sparse/readonly and fully initialized finite cases remain distinct.

Actual target calls Tie(context,query,offset,NULL) before Host(context,NULL), with no initial context-state guard. Under the candidate, Tie returnsNULL and Host returnsNULL or an embedded record pointer, so the first while iteration breaks without writing tieBreakLost. This is a proposed no-write/termination theorem contingent on fresh helper return/frame/termination and local initialization obligations, not a conclusion from declarations alone. The sole target loop annotation records no_peer:record1==NULL with local assigns and variant1; no general equality/progress theorem follows.

Fresh matched Host contract admits all-inactive with arbitrary unused current pointer, or exactly one active with currentNULL. Two fixed-count loop invariants express the conditional selected pointer under the captured1/3 layout. Fresh Tie contract admits zero network-order count or a reached outside-name offset, with one first-iteration/NULL-result/local-assigns loop invariant. Fresh Parser adds outside_offset and scalar/pointer From while retaining original guarded validity/initialization, termination/decreases/exits/posts and all loop annotations. These limited domains are independently scheduled; prior iterator/parser results are history only.

Exactly four private C/H contracts, six global flag/selection predicates and four function-local loops change; executable tokens are identical. Eight original helper/caller C/H specifications, statement contracts and loops remain intact. General CompareName/CompareEncodedName/CompareRecord diagnostics retain original contracts. Comparator record/payload/descriptor reads, libc, frames, return initialization and termination remain open cuts where unproved; no successful comparator or initialization provider is introduced.

General source behavior: peer nonNULL/hostNULL sets tieBreakLost TRUE; peerNULL/hostnonNULL breaks without writing; bothNULL breaks. Bothnonnull compares query peer versus host with host descriptorNULL; positive setsTRUE, negative exits unchanged, equal advances both actual iterators using their prior returned record pointers and original query offset. No branch clears an existing flag. General strict ordering/progress/finite-set/sortedness and unsupported equal-type name records are not covered. Arbitrary NS/SOA/CNAME/PTR host payloads can require descriptors although Host passesNULL; native tests use only bounded A/AAAA cases.

Ten modular/actual contexts include zero/rejected-peer, sparse one IPv4/IPv6 row, readonly target, inactive/single Host, zero/rejected Tie and outside Parser. Loaded empty/one6 saved contexts, when available, are conditional and distinct from independent target WP. Actual original ProcessQuery is a broad caller diagnostic with scoped call requirements. Constructed ordinary accepted-peer and multi-host challenges deliberately exceed the primary domain; the peer fixture retains a real callocNULL branch, while the multi-host fixture needs no allocation. Candidate rejection is not automatically a storage defect.

Thirteen intended-precondition controls are retained even when a CSV is missing or a label stays Unknown. Effective requires exit0 plus exact named invalid Eva alarm bound to source/CSV file+line+callee+label and no earlier alarm. All earlier entry cuts remain visible. False-post efficacy additionally requires the exact false clause and non-bottom target final state; subsequent caller pruning is separate. Named false WP, actual-body false Eva, false-separation WP and four native false aborts have independent accounting.

Native per view284 explicit primary calls:272 partial/readonly early matrix calls, six former iterator-caller cases (two early and four accepted-peer), and six unsorted/duplicate/equal-prefix cases. Thus274 primary calls satisfy the restricted domain and10 are broader. Direct Host/Tie calls242 and other direct helper calls8 are separate, with no dynamic nested count. Four false-post aborts per view use early inputs and do not establish broad-domain consistency. No native production ProcessQuery or network reachability observation is claimed.

Native early matrix preserves zero-count unused length, negative/noncanonical nonzero valid flags, arbitrary network counts0/1/256/65535, outside offsets and readable partial/readonly rows; it does not read uninitialized tieBreakLost or payload. Broader initialized A/AAAA fixtures exercise actual name parsing, compression, class cacheflush masking, data comparisons, equal-prefix progression and duplicate handling. Progress fixtures compare full initialized context frames except the expected tieBreakLost write and unchanged packet bytes. These finite observations are not general sorting/termination/alias/frame or protocol-valid-packet proofs.

Eight actual definitions across four TUs and eight strict whole-TU checks are selection/linkage counts, not universal execution. Extraction retains each actual declaration/global prefix once and selected definitions verbatim; source globals are audited, including the multicast constant. Real libc allocation/memory/string comparison is used, with no interposition or body replacement. Native calloc failure aborts the finite fixture rather than supplying a fabricated success. Raw preprocessing hashes/diffs, indentation normalization and token identity are distinct; UBSan only. Packed/cast storage is a captured GCC/little-endian ABI observation, not portable effective-type/provenance or logical-versus-allocation extent certification.

Original15-second baseline is a timeout diagnostic. Candidate1/setup1 completes29 preprocessing/profile/positive+false annotation/fixture/strict checks before substantive approval; no semantic preparation correction or substantive refinement/retry occurred. A separate unexecuted final-reader draft initially failed Python syntax because preparation substituted literal stdout newline escapes; exact rejected draft/diff/history are preserved. No analysis input, native oracle or executed reader was changed by that draft-only correction.

Every accepted completed substantive and auxiliary phase captures source/transitive headers/configurations, resolved tools, all751 installed share files including driver/gen files, and27856 native header files. This is not a full OS/runtime-image freeze. Wrapper stdout/status is outside captured task roots and separately retained. Generated config relocation is permitted only for the exact three-line include-root pattern with included-file hash bound. Literal seven-field CSV rows, continuations, statuses and duplicate multiplicities remain intact; no builtin-directory exception is introduced. Genuine solver/property-status variance is recorded separately from semantic key equality.

Reader1 originally reported completion before restart, but surviving after-manifest, validation and expectations are truncated to4194304 bytes; its small status/freeze do not prove a usable surviving closure. Audit1 has only zero-byte capture artifacts and no closure. Missing original bytes are not reconstructed or claimed equivalent. Fresh reader2 derives new aggregates only from original verified raw runs.

|Finite context|Selected property statuses|From statuses|
|---|---|---|
|evidence/combined-empty|{'Valid': 93, 'Dead': 733}|{'Valid': 3}|
|evidence/combined-one6|{'Valid': 119, 'Dead': 708, 'Unknown': 2}|{'Valid': 2, 'Unknown': 2}|
|evidence/eva-proofEmpty|{'Valid': 88, 'Dead': 733}|{'Valid': 3}|
|evidence/eva-proofHostEmpty|{'Dead': 762, 'Valid': 54}|{'Valid': 1}|
|evidence/eva-proofOne4|{'Valid': 96, 'Dead': 724, 'Unknown': 1}|{'Valid': 2, 'Unknown': 1}|
|evidence/eva-proofOne6|{'Valid': 114, 'Dead': 708, 'Unknown': 2}|{'Valid': 2, 'Unknown': 2}|
|evidence/eva-proofParserOutside|{'Dead': 779, 'Valid': 34, 'Unknown': 1}|{'Unknown': 1}|
|evidence/eva-proofReadonly|{'Valid': 96, 'Dead': 724, 'Unknown': 1}|{'Valid': 2, 'Unknown': 1}|
|evidence/eva-proofRejected|{'Valid': 106, 'Dead': 717, 'Unknown': 1}|{'Valid': 3, 'Unknown': 1}|
|evidence/eva-proofTieRejected|{'Valid': 63, 'Dead': 755, 'Unknown': 1}|{'Valid': 2, 'Unknown': 1}|
|evidence/ordinary-proofOrdinaryHost|{'Dead': 778, 'Invalid or unreachable': 2, 'Valid': 32}|{}|
|evidence/ordinary-proofOrdinaryPeer|{'Dead': 773, 'Valid': 72, 'Invalid or unreachable': 2}|{}|

13 effective intended precondition controls; 0 ineffective/missing. Named false-post WP, exit0/reached Eva and native aborts remain separate. Completed nonempty schedules use strict boolean passed iff Valid and unique two/four-field identities. All seven CSV fields and multiplicities are retained; genuine solver/status/missing-report variance remains explicit.

Previous1,332-file AnswerRecords seal rehashed unchanged.31 policy and15 feature tests passed under a separate contemporaneous capture. Replay uses explicit fresh baseline and phase paths through run_frozen.py and candidate-1/replay.py, evidence.py, native_replay.py. Read-only replay_validator.py --baseline BASE --primary PRIMARY --evidence EVIDENCE --native NATIVE --reference TASK/replay-expectations2.json has no central-queue/history/test dependency. No later lease started.
