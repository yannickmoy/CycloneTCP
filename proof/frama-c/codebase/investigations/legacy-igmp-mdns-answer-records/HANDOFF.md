# mDNS Known Answer and Answer record investigation

Restricted early-return attempt; no general API, helper or public-caller certificate. reviewed=false; accepted=false; certified=false.

|Schedule|Valid/total|RTE valid/total|
|---|---:|---:|
|primary/dnsParseName|107/107|30/30|
|primary/mdnsDeleteMessage|4/14|2/8|
|primary/mdnsResponderParseKnownAnRecord|296/300|96/100|
|primary/netBufferFree|9/11|0/0|
|primary/swapInt16|2/2|0/0|
|primary/swapInt32|2/2|0/0|
|evidence/combined-known-short|109/109|0/0|
|evidence/false-dnsParseName|6/9|0/0|
|evidence/false-mdnsResponderParseAnRecord|484/488|0/0|
|evidence/false-mdnsResponderParseKnownAnRecord|2/5|0/0|
|evidence/modular-proofAnswerAbsent|12/12|0/0|
|evidence/modular-proofAnswerReadonly|3/11|0/0|
|evidence/modular-proofAnswerStopped4|12/12|0/0|
|evidence/modular-proofAnswerStopped6|12/12|0/0|
|evidence/modular-proofAnswerUnsupported|12/12|0/0|
|evidence/modular-proofCompareOutside|5/5|0/0|
|evidence/modular-proofKnownReadonly|2/7|0/0|
|evidence/modular-proofParserOutside|6/6|0/0|

Missing schedules, not certificates:
- primary/dnsCompareEncodedName: exit=wall_timeout, announced=266, JSON=False
- primary/mdnsCompareName: exit=wall_timeout, announced=798, JSON=False
- primary/mdnsCompareRecord: exit=wall_timeout, announced=148, JSON=False
- primary/mdnsResponderParseAnRecord: exit=wall_timeout, announced=4014, JSON=False
- primary/netBufferSetLength: exit=wall_timeout, announced=369, JSON=False
- evidence/combined-answer-stopped: exit=wall_timeout, announced=2017, JSON=False
- evidence/false-mdnsCompareName: exit=wall_timeout, announced=38, JSON=False
- evidence/modular-proofKnownEmpty: exit=1, announced=None, JSON=False
- evidence/modular-proofKnownQuestions: exit=1, announced=None, JSON=False
- evidence/modular-proofKnownShort: exit=1, announced=None, JSON=False
- evidence/ordinary-false-separation: exit=1, announced=None, JSON=False
- evidence/ordinary-mdnsProcessResponse: exit=wall_timeout, announced=241, JSON=False
- evidence/ordinary-mdnsResponderProcessQuery: exit=wall_timeout, announced=1174, JSON=False

Domains and limitations:

Restricted functional memory/frame/dependency/termination investigation only. Neither broad answer suppression nor active conflict processing is certified. Independent targets and helpers, modular callers, actual Eva/From, saved contexts and finite native observations remain separate. Missing/interrupted exports are not proof; no partition or historical-helper union is claimed.

Captured enabled dual-family mDNS profile: IPv4 slots1, IPv6 slots3, hostname32 characters/storage33, size_t64 and uint_t/int_t32, packed DNS header12/resource10, pseudo-header family sizes12/40, little endian, noRTOS, logical message limit1232, actual net memory block1536, disabled pool and MEM_TRACE_LEVEL0, recursion4. DNS-SD disabled; measured actual trace macros are not changed. No disabled-family or logging theorem is transferred.

KnownAn qdcount nonzero needs only readable initialized response.dnsHeader and pointed qdcount. qdcount0/ancount0 additionally needs reached ancount; response.length, query, queryRecord, interface and queryOffset remain unused. Positive ancount requires readable initialized length<=12. Arbitrary host-order counts are admitted, including65535; no blanket descriptor/header initialization or separation is imposed. Readonly and partial-local inputs remain distinct model cases.

KnownAn first offset is12. Actual dnsParseName checks depth then casts the base only and tests pos>=12 && pos<length. For length<=12 it returns0 without packet-byte or header reads; the caller checks n==0 before DNS_GET_RESOURCE_RECORD and both record-length additions. The one scoped loop invariant states i0/offset12/guarded short extent with local assigns and variant1-i. Termination, returned-local initialization and the helper cut must still be independently established; no general loop-progress/wrap/pointer-formation theorem follows from this annotation.

ParseAn NULL attachment returns before response reads; interface itself still needs its readable initialized attachment field. NonNULL attachment with unsupported pseudo-header family needs only reached response.pseudoHeader/family fields; it does not read context state. Valid family12/40 is restricted to selected pending buffer initialized NULL, incoming header pointer/length fields readable and initialized, and offset<12 or offset>=length. The pointed incoming packet may beNULL. A conservative readable whole containing context is required only on this family path, without whole initialization/writability. Hostname address formation is retained; hostname bytes, state, conflict, address flags, other pending descriptor and record are unused in this scope.

Actual CompareName first checks string NULL/depth, then reads domain[0] and may increment its pointer before the offset loop. ParseAn supplies hostname as instance and literal .local as domain. Outside-offset calls do not read hostname/service bytes, but the reached literal-domain read remains an obligation. No successful mismatch/string provider or initialized-return bridge is introduced.

Fresh restricted dnsParseName C/H contract adds outside_offset and replaces the unconditional full-tail byte From with scalar/pointer dependencies. Its original guarded read/init requirements, conditional termination, decreases, exits, both posts and all loop annotations are preserved. Fresh restricted CompareName replaces the original fallback with an outside-offset domain, guarded first-domain-byte requirements, termination/result-2 and two guarded From behaviors. The body and scanning loop are unchanged. These are new restricted specifications, not general parser/comparator closure or equivalent full-domain strengthening.

Exactly four private C/H contracts, one global family predicate and one Known loop annotation change; executable tokens are unchanged. Seventeen original helper/caller C/H specifications, statement contracts and loops are retained, including any C/H differences and no-RTOS malloc/free declaration limitations. Fresh general CompareEncodedName/CompareRecord/Delete/Free/SetLength and endian schedules are diagnostics under their own original contracts. Remaining allocation, freeability, libc, frame, termination and initialization cuts are explicit; no general cleanup chain is assumed from body presence alone.

General Known suppression compares owner name then record class/type/rdata and requires queryTTL>=floor(responseTTL/2). General An uses the full pending TTL threshold. Both perform real memmove, reduce length and host-order ancount, then reread incoming record.rtype before optional sharedRecordCount decrement. An uses unsigned uint_t i--; Known uses size_t i--; for-loop increment revisits the moved entry after wrap at zero. Alias-sensitive live descriptor/header/record rereads and all general arithmetic/extent/progress obligations remain outside the restricted contracts.

An selected pending bufferNULL still reaches hostname conflict processing. With a matching name and IN class (cacheflush ignored), A/AAAA rdlength mismatch sets conflict without reading rdata; matching lengths traverse live valid flags and compare actual address bytes. A match suppresses setting conflict but does not clear an old TRUE flag. After pending records are removed, Delete may free storage before later incoming-name/type reads; native incoming packets are distinct from freed pending storage. No general alias/lifetime or post-free safety claim is made.

Eleven modular/actual contexts include sparse/readonly Known question/empty/short and absent/unsupported/outside-offset An plus two scoped helpers. Saved KnownShort and AnswerStopped4 contexts, when produced, are separate conditional schedules. Actual original ProcessQuery and ProcessResponse WP callers remain broad diagnostics with narrowed helper/target call obligations. ProcessResponse checks source and UDP5353 before count traversal, then rereads incoming rdlength after An. Two constructed ordinary root-name challenges retain real mallocNULL branches and legitimate calls outside the narrow target domains; their precondition rejection is not an actual required-storage defect.

Nineteen planned intended-precondition controls are recorded even when CSV is missing or a label stays Unknown. Efficacy requires exit0, an exact named invalid Eva alarm bound to source/CSV file+line+callee+label, and no earlier alarm obscuring that boundary. Other entry preconditions and earlier cuts remain visible. False-post efficacy additionally requires the exact false-clause line and non-bottom target final state; caller pruning is separate. Named false-post WP, actual-body Eva, false-separation WP and native aborts have separate accounting. The four native false controls use early inputs, not evidence for broad active-path or alias consistency.

Native per view675 explicit primary calls: Known409 (45 restricted early,360 half-TTL/cacheflush/name/data cases,3 duplicate revisit cases,1 live-rtype alias); An266 (34 restricted early,160 full-TTL pending cases,72 no-pending conflict cases). Thus79 primary calls are within restricted early domains and596 broader calls are outside. Forty-eight direct scoped helper calls and four false-post aborts are separate. No dynamic nested count and no native ordinary ProcessQuery/ProcessResponse call are claimed.

Finite pending cases execute actual netBufferAlloc256/At(buffer,0,256)/Delete/Free/SetLength/memPool/noRTOS malloc/free. AllocationNULL exits77 rather than manufacturing success; a successful observed run establishes160 finite allocations with matching real cleanup, not allocator/OOM/ownership certification. Payload reads precede real free and incoming packet storage remains distinct. The memcpy/packed-record fixtures are captured GCC/little-endian ABI observations, not a portable effective-type/provenance theorem or protocol/network reachability.

Known alias witness uses the same query/response descriptor and first incoming record in mutable backing. After moving the next PTR record over an A record, the actual later rtype reread affects the shared counter; a second removal rereads still-initialized bytes beyond the final logical extent. Backing remains live throughout. This is a finite actual-body ordering observation, not a general alias/frame theorem, contiguous-buffer theorem or memory-defect claim.

Seventeen actual definitions across six TUs and twelve strict whole-TU checks are selection/linkage counts, not universal execution. Extraction retains each actual declaration/global prefix once and selected definitions verbatim. Actual conditional pool globals are absent under the measured disabled-pool profile; multicast constant, no-RTOS systemTicks and default-task constants retain their original bindings. Allocation functions do not use the retained clock global. Raw preprocessing hashes/diffs, indentation normalization and token identity are distinct; UBSan only. No replacement providers, observer interposition or executable source edits are used.

Original15-second baselines are diagnostic timeouts. Initial setup1 passed five positive/false annotation parses then rejected native fixture syntax: missing third netBufferAt argument and two incorrect address-entry member paths. Candidate2 copies all candidate1 bytes, correcting exactly those three native expressions; generator, target/helper contracts, loops, features and oracles are unchanged. Setup2 completes33 diagnostic checks. Both histories and their frozen inputs remain available. No substantive refinement/retry or inherited helper closure is claimed.

Every substantive and auxiliary phase captures source/transitive headers/configurations, resolved tools, all751 installed share files including driver/gen files, and27856 native header files. This is not a full OS/runtime-image freeze. Wrapper stdout/status is outside captured task roots and sealed separately. Generated config relocation is permitted only for the exact three-line include-root pattern with included-file hash bound. Literal seven-field CSV rows, continuations, statuses and duplicate multiplicities remain intact; no builtin-directory exception is introduced in this reader. Genuine solver/property-status variance is recorded separately from semantic key equality.

|Finite context|Selected property statuses|From statuses|
|---|---|---|
|evidence/combined-known-short|{'Dead': 1176, 'Valid': 85}|{'Valid': 1}|
|evidence/eva-proofAnswerAbsent|{'Dead': 1201, 'Valid': 51}|{}|
|evidence/eva-proofAnswerReadonly|{'Dead': 1174, 'Valid': 81}|{'Valid': 1}|
|evidence/eva-proofAnswerStopped4|{'Dead': 1173, 'Valid': 82}|{'Valid': 1}|
|evidence/eva-proofAnswerStopped6|{'Dead': 1167, 'Valid': 88}|{'Valid': 1}|
|evidence/eva-proofAnswerUnsupported|{'Dead': 1189, 'Valid': 63}|{}|
|evidence/eva-proofCompareOutside|{'Dead': 1210, 'Valid': 43}|{'Valid': 1}|
|evidence/eva-proofKnownEmpty|{'Dead': 1193, 'Valid': 60}|{}|
|evidence/eva-proofKnownQuestions|{'Valid': 50, 'Dead': 1204}|{}|
|evidence/eva-proofKnownReadonly|{'Dead': 1177, 'Valid': 79}|{'Valid': 1}|
|evidence/eva-proofKnownShort|{'Dead': 1176, 'Valid': 80}|{'Valid': 1}|
|evidence/eva-proofParserOutside|{'Dead': 1207, 'Valid': 46}|{'Valid': 1}|
|evidence/ordinary-proofOrdinaryAnswer|{'Dead': 1210, 'Valid': 47, 'Invalid or unreachable': 2}|{}|
|evidence/ordinary-proofOrdinaryKnown|{'Dead': 1216, 'Valid': 48, 'Invalid or unreachable': 2}|{}|

19 effective intended precondition controls; 0 ineffective/missing. Named false-post WP, exit0/reached Eva and native aborts remain separate. Completed nonempty schedules use strict boolean passed iff Valid and unique two/four-field identities. All seven CSV fields and multiplicities are retained; genuine solver/status/missing-report variance remains explicit.

Previous1,379-file Query/Question seal rehashed unchanged.31 policy and15 feature tests passed under a separate contemporaneous capture. Replay uses explicit fresh baseline and phase paths through run_frozen.py and candidate-2/replay.py, evidence.py, native_replay.py. Read-only replay_validator.py --baseline BASE --primary PRIMARY --evidence EVIDENCE --native NATIVE --reference TASK/replay-expectations.json has no central-queue/history/test dependency. No later lease started.
