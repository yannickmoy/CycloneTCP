# mDNS Query and Question investigation

Restricted early-return attempt; no general API, helper or public-caller certificate. reviewed=false; accepted=false; certified=false.

|Schedule|Valid/total|RTE valid/total|
|---|---:|---:|
|primary/dnsEncodeName|188/191|51/51|
|primary/dnsParseName|93/106|24/30|
|primary/ipv4IsOnLink|42/42|19/19|
|primary/ipv6CompPrefix|97/101|34/34|
|primary/ipv6IsOnLink|79/79|28/28|
|primary/mdnsCheckSourceAddr|66/66|23/23|
|primary/swapInt16|2/2|0/0|
|primary/swapInt32|2/2|0/0|
|evidence/false-mdnsCheckSourceAddr|8/9|0/0|
|evidence/modular-proofQueryAbsent|7/7|0/0|
|evidence/modular-proofQueryReadonly|2/6|0/0|
|evidence/modular-proofQueryUnsupported|7/7|0/0|
|evidence/modular-proofQueryUnsupportedReadonly|2/6|0/0|
|evidence/modular-proofQuestionInactive|9/9|0/0|
|evidence/modular-proofQuestionInactiveReadonly|3/9|0/0|
|evidence/modular-proofQuestionRejectedReadonly|3/9|0/0|
|evidence/modular-proofSourceUnsupported|5/5|0/0|
|evidence/ordinary-false-separation|0/1|0/0|
|evidence/ordinary-mdnsProcessMessage|12/30|7/14|

Missing schedules, not certificates:
- primary/mdnsCompareName: exit=wall_timeout, announced=306, JSON=False
- primary/mdnsEncodeName: exit=wall_timeout, announced=1073, JSON=False
- primary/mdnsResponderParseQuestion: exit=wall_timeout, announced=4558, JSON=False
- primary/mdnsResponderProcessQuery: exit=wall_timeout, announced=3015, JSON=False
- evidence/combined-query-absent: exit=wall_timeout, announced=2031, JSON=False
- evidence/combined-question-inactive: exit=wall_timeout, announced=3033, JSON=False
- evidence/false-mdnsResponderParseQuestion: exit=wall_timeout, announced=907, JSON=False
- evidence/false-mdnsResponderProcessQuery: exit=wall_timeout, announced=1452, JSON=False
- evidence/modular-proofQuestionRejected: exit=1, announced=None, JSON=False

Domains and limitations:

Restricted early-return functional memory/frame/dependency/termination investigation only. Neither broad query processing nor accepted-question formatting is certified. Independent target/helper schedules, modular callers, actual Eva/From, saved contexts and finite native observations remain separate. Missing/interrupted exports are not proof, and no partition or historical-helper union is claimed.

Captured enabled dual-family mDNS profile: IPv4 slots1, IPv6 slots3, prefix slots2, hostname32 characters/storage33, size_t64, uint_t/int_t32, packed DNS header12/question4/resource10, pseudo-header family sizes12/40, little endian, noRTOS, logical message limit1232. DNS-SD disabled; AdditionalRecords enabled. MDNS/DNS trace macros are not forced; actual TRACE_INFO expands empty in the measured profile. No logging or disabled-family theorem is transferred.

ProcessQuery requires only readable initialized interface.mdnsResponderContext when NULL; NULL interface is excluded. NonNULL attachment is merely copied, without a context-field validity requirement, but query.pseudoHeader and pseudoHeader.length must be readable/initialized, and family length must be neither12 nor40. This is a conservative early domain. The actual SourceCheck is called BEFORE the caller family switch; its fresh unsupported-family C/H contract is independently scheduled, not a FALSE provider.

ParseQuestion has no NULL-context return: attachment and context.state must be readable/initialized. State outside ANNOUNCING/IDLE permits NULL unused query/question/response and arbitrary offset. Active-state unsupported-class behavior still requires qclass/qtype, context.ttl, query.udpHeader and UDPsrcPort because all are read before class rejection. Excluded raw classes are exactly network-order IN/ANY with/without QU under the captured endian profile. No blanket context/packet initialization or separation is imposed; Typed pointer/union/field modeling limits remain.

Both primary contracts claim termination, no exits and no caller-owned writes in their restricted domains; Question also claims NO_ERROR. Those claims require actual nonempty independent schedules and are not inferred from caller success, native execution or helper annotations. Guarded From clauses name only reached fields. Readonly callers and partial-local callers are distinct: a readonly initializer result does not repair or imply a partial-field model theorem.

General ProcessQuery first executes source checks, then family and UDP selection, and copies family source address on legacy paths before count rejection. Valid legacy queries require network qdcount1/ancount0/nscount0; arcount is unchecked. It zeros a local response, calls actual Create when buffer is absent, and copies query.id into response.header.id before parsing. Allocation/ownership/error effects are outside the primary scope; no rollback is assumed.

Question-loop failure breaks parsing but still reaches response handling. Known-answer forms a record pointer before fixed extent checking and rereads rdlength after a helper. Live counts, context and pointer aliases can change across helpers. ParseNsRecords runs after successful question/answer loops. Persistent zero-answer responses are deleted; nonzero answers may append/send/delete or sample RNG and clock. Actual source branches400..500/20..120 are only functional argument observations; no RNG, timing or security theorem is claimed.

Accepted ParseQuestion classes compare the encoded name. Legacy matching copies owner bytes to header.questions at fixed offset12, adds encoding length to existing response.length, writes question type/class at that computed length, then increments length and qdcount without a local capacity guard. Generators and NSEC follow; an error returns with earlier writes retained. PTR/ANY independently traverse live IPv4/IPv6 flags and reverse names, so host/reverse matches can both occur. General capacity, zero encoding, alias/mutation, progress, wrap and public caller behavior remain open.

Exactly three matched private C/H contracts and one global predicate are added, with no new loops or body changes. All26 original helper/caller C/H specifications, statement contracts and loops are retained, including any mismatches and unresolved fallback clauses. Actual OnLink, prefix, parser/comparator/encoder and endian helpers have fresh selected schedules. A completed OnLink schedule remains conditional on unresolved prefix call obligations. No initialized-return, successful allocation, string, backend or callback bridge is supplied.

Nine modular/actual contexts include sparse and readonly absent/unsupported Query, sparse and readonly inactive/rejected Question, and unsupported SourceCheck. Saved QueryAbsent and QuestionInactive contexts, when produced, are separate conditional schedules. The original mdnsProcessMessage WP caller is a broad diagnostic. Two constructed ordinary challenges deliberately use accepted family/class inputs outside the narrow contracts and retain actual source order; their candidate-precondition rejection is not an actual required-storage defect.

Nineteen planned intended-precondition controls are recorded even when CSV is missing or a label stays Unknown. Efficacy requires Eva exit0, the named intended row bound by file/line/function/label to an explicit invalid call-site alarm, and no earlier Eva alarm obscuring that boundary. All other entry preconditions and earlier alarms are retained. False-post efficacy additionally requires the exact false-clause source line and a non-bottom final state for the actual target; caller NON TERMINATING after false-post pruning is not confused with an unreachable target exit. CSV Invalid-or-unreachable alone is insufficient. Named false-post WP goals, actual-body Eva rejections, false-separation WP and native aborts have separate accounting. The three native false-post witnesses use early inputs; they do not establish all alias/partial-field domains or general accepted-path consistency.

Native per view1046 explicit primary calls: Query39 (19 candidate early,2 real off-link,18 malformed legacy count paths); Question38 inactive,865 unsupported class,64 accepted-class compare rejection,32 matching echo/generator/NSEC,8 first-capacity-error cases. Thus19 Query and903 Question calls lie in the stated native early-domain classification, while124 broader primary calls remain outside it. Three actual Message/GetLength/At calls and30 direct helpers are separate. Dynamic nested calls are not counted.

Native helper checks use actual source/OnLink/prefix/name bodies. IPv6 inactive-prefix partial-storage cases intentionally omit unused fields required by the original stronger helper specification; these are outside-domain observations, not satisfiability witnesses. Partial/readonly contexts assert only initialized reached fields. All accepted/helper/general observations remain finite captured-profile results, not general source-origin authentication or network reachability claims.

Native legacy echo uses independent finite byte oracles, actual endian/encoder/generator/NSEC bodies, TTL cap10 and cacheflush choices. Capacity cases start with logical length1233 and1400 initialized backing bytes: legacy writes owner at12 and question at computed1242, then formatter failure preserves length1246 and partial bytes; compliant cases retain length1233. These are initialized byte/error-order observations, not correctly laid out complete protocol packets or a general contiguous-buffer theorem. No native unsigned-wrap or invalid-pointer execution is claimed.

Eight excluded native services abort without returning: Create/Delete/Send, KnownAnswer/Ns parsing, RNG, clock and response dispatch. Eight direct aborts validate the exclusions, seven reached-prefix aborts observe actual call order and initialized id-copy/counter arguments, and three false-post aborts are separate, per view. Reached persistent descriptors use a real allocated descriptor and borrowed live backing, stopping before owned-service actions; process exit releases abort-mode allocation. There is no completed allocation, send, cleanup, rollback, timer or callback result. The reached-prefix observer is fixture instrumentation and is separate from uninstrumented positive selected bodies.

Twenty-four selected actual definitions across seven original TUs and fourteen whole-TU strict checks are selection/linkage counts, not universal execution. Extraction keeps each original declaration/global prefix once and each selected definition verbatim. Actual conditional pool globals are absent under the measured disabled-pool profile; the multicast constant remains bound once. Raw full preprocessing hashes/diffs, indentation normalization and string/comment-aware token identity are distinct. UBSan only; packed/cast storage and enum probes are captured GCC/little-endian ABI observations, not a portable effective-type/provenance theorem.

Original15-second baselines and34 zero-goal/profile/preprocess/strict setup checks are diagnostic preparation, not certificates. There is one unchanged candidate and one fixed primary/evidence/native sequence, with no refinement, retry, production executable/config/model change or extra lease. All wrapper stdout/status files lie outside active task captures and are sealed separately; no historical metadata version is reconstructed.

Every substantive and auxiliary phase captures source/transitive headers/configurations, resolved tools, all751 installed share files including driver/gen files, and27856 native header files. This is not a full OS/runtime-image freeze. Generated config relocation is permitted only for the exact three-line include-root pattern with the included-file hash bound. Literal seven-field CSV rows, continuations, statuses and duplicate multiplicities remain intact; no builtin-directory exception is introduced for this profile. Solver/property-status variance is recorded separately from semantic key equality.

|Finite context|Selected property statuses|From statuses|
|---|---|---|
|evidence/eva-proofQueryAbsent|{'Valid': 51, 'Dead': 1471}|{}|
|evidence/eva-proofQueryReadonly|{'Dead': 1472, 'Valid': 50}|{}|
|evidence/eva-proofQueryUnsupported|{'Dead': 1460, 'Valid': 65}|{'Valid': 1}|
|evidence/eva-proofQueryUnsupportedReadonly|{'Dead': 1461, 'Valid': 64}|{'Valid': 1}|
|evidence/eva-proofQuestionInactive|{'Dead': 1464, 'Valid': 59}|{'Valid': 1}|
|evidence/eva-proofQuestionInactiveReadonly|{'Dead': 1464, 'Valid': 59}|{'Valid': 1}|
|evidence/eva-proofQuestionRejected|{'Valid': 79, 'Dead': 1448}|{'Valid': 2}|
|evidence/eva-proofQuestionRejectedReadonly|{'Valid': 75, 'Dead': 1451}|{'Valid': 2}|
|evidence/eva-proofSourceUnsupported|{'Dead': 1473, 'Valid': 50}|{'Valid': 1}|
|evidence/ordinary-proofOrdinaryQuery|{'Dead': 1479, 'Invalid or unreachable': 2, 'Valid': 41}|{}|
|evidence/ordinary-proofOrdinaryQuestion|{'Dead': 1479, 'Invalid or unreachable': 2, 'Valid': 43}|{'Dead': 2}|

19 effective intended precondition controls; 0 ineffective/missing. Named false-post WP, exit0 Eva and native aborts remain separate. Completed nonempty schedules use strict boolean passed iff Valid and unique two/four-field identities. All seven CSV fields and multiplicities are retained; genuine solver/status/missing-report variance remains explicit.

Previous1,141-file Additional/NSEC seal rehashed unchanged.31 policy and15 feature tests passed under a separate contemporaneous capture. Replay uses explicit fresh baseline and phase paths through run_frozen.py and candidate-1/replay.py, evidence.py, native_replay.py. Read-only replay_validator.py --baseline BASE --primary PRIMARY --evidence EVIDENCE --native NATIVE --reference TASK/replay-expectations.json has no central-queue/history/test dependency. No later lease started.
