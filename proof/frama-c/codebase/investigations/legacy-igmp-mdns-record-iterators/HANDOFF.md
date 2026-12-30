# mDNS host/tiebreaker record iterator investigation

Bounded inactive/one-member and empty/invalid-offset iterator attempt; no general API, comparator or public-caller certificate. reviewed=false; accepted=false; certified=false.

|Schedule|Valid/total|RTE valid/total|
|---|---:|---:|
|primary/dnsParseName|93/106|24/30|
|primary/mdnsResponderGetNextHostRecord|390/398|59/59|
|primary/mdnsResponderGetNextTiebreakerRecord|570/576|89/94|
|primary/swapInt16|2/2|0/0|
|evidence/combined-host-inactive|231/231|0/0|
|evidence/false-mdnsResponderGetNextHostRecord|0/1|0/0|
|evidence/false-mdnsResponderGetNextTiebreakerRecord|2/4|0/0|
|evidence/modular-proofHostInactive|11/11|2/2|
|evidence/modular-proofHostOne4|10/11|2/2|
|evidence/modular-proofHostOne6|9/10|1/1|
|evidence/modular-proofReadonly|6/9|0/0|
|evidence/ordinary-false-separation|0/1|0/0|

Missing schedules, not certificates:
- primary/dnsCompareEncodedName: exit=wall_timeout, announced=266, JSON=False
- primary/mdnsCompareName: exit=wall_timeout, announced=306, JSON=False
- primary/mdnsCompareRecord: exit=wall_timeout, announced=148, JSON=False
- evidence/modular-proofCallerEmpty: exit=1, announced=None, JSON=False
- evidence/modular-proofTieEmpty: exit=1, announced=None, JSON=False
- evidence/modular-proofTieLow: exit=1, announced=None, JSON=False
- evidence/modular-proofTiePast: exit=1, announced=None, JSON=False
- evidence/ordinary-mdnsResponderParseNsRecords: exit=wall_timeout, announced=164, JSON=False

Domains and limitations:

Initial restricted iterator candidates only, not general record ordering, comparator, parser, ordinary receive or network certificates. Independent target/helper schedules, modular callers, actual Eva/From, saved contexts and finite native tests remain separate. Missing/interrupted exports are not proof; no partition or historical-helper aggregate.

Captured enabled profile: one IPv4 and three IPv6 slots, size_t64, packed DNS header12/resource header10, little-endian HTONS, no-RTOS and current enabled features. Disabled-family no-read cases are not transferred into this profile.

Host requires only readable initialized valid flags for all enabled rows. All inactive permits unused current-record and uninitialized hostname/payload/record contents. Exactly one nonzero flag additionally requires current NULL and conservatively readable whole active row for embedded pointer formation. The result is that member pointer; no writable-pointer, initialized-record, valid-record or ordering theorem follows. Readonly context is admitted. No blanket separation or whole-object/padding initialization.

Host scans live IPv4 flags then IPv6 flags. Current nonNULL and multiple active records can reach the real comparator, and are excluded from the primary domain. Numeric nonzero valid values include negative and noncanonical true values. Actual comparator masks cache-flush, compares class/type, then either encoded names or raw rdata. Equal NS/SOA/CNAME/PTR requires both descriptors; Host supplies NULL descriptors. Those arbitrary record cases are not claimed safe.

Tiebreaker always reads query.header then network-order nscount through actual swapInt16. Zero permits unused query.length, context, hostname, current and offset, with only pointer/count fields initialized. Nonzero additionally requires initialized readable length and offset<12 or offset>=length. Original dnsParseName is called with level0 and its original guarded read, termination, result and unconditional From clauses. Helper/frame/local-initialization/model cuts remain; no initialization bridge or empty-physical-backing inference from logical size.

Accepted tiebreaker names are excluded from the primary theorem. Actual source parses name, forms a resource pointer before adding/checking the10-byte header, checks rdata extent, compares hostname, compares records, then rereads rdlength and updates offset; network nscount is reread each iteration. Unsigned-addition, compressed-name, pointer-formation, alias/re-read and progress obligations remain outside the bounded early domain.

Two primary C/H contracts and three loop blocks are private annotation changes. All six original helper/caller C/H specifications are retained: ParseName, CompareEncodedName, CompareName, CompareRecord, swapInt16 and ParseNsRecords, including original mismatches and unresolved fallbacks. Fresh independently selected helper schedules are diagnostics; no earlier restricted parser/helper success is imported.

Ordinary ParseNsRecords fetches tiebreaker first then host, compares nonempty pairs, may set tieBreakLost and advances both iterators. Both-empty and one-host/empty-query finite paths are distinct from general accepted records/progress/caller closure. Formal broad original caller diagnostics and constructed two-active/accepted-name challenges remain outside primary preconditions. The accepted-name challenge retains actual callocNULL; the Host challenge does not allocate.

Native per view242 direct iterator calls:4inactive,14one-active,160Host-comparison matrix,55early-tiebreaker and9accepted/malformed/compressed tiebreaker calls. Six direct actual ParseNsRecords calls and eight direct helper calls are separate; two reached false-post aborts. No dynamic nested invocation count. Source selection contains eight definitions, not universal execution coverage.

Finite broad Host fixtures cover16active masks,5current choices and2cache-flush choices using bounded A/AAAA data and duplicates; sparse/readonly cases only inspect initialized flags and returned pointers. Tiebreaker early matrix covers zero/nonzero network counts and invalid offsets, leaving query.length uninitialized only when unused. Active buffers are owned/initialized; actual name parsing/compression and extent rejection are observed separately. No arbitrary name-type NULL-descriptor comparison, invalid-pointer execution or network reachability claim.

Native extraction retains each original TU declaration/global prefix once and verbatim selected bodies; actual libc memcmp/strncasecmp, no interposition or successful provider. Whole preprocessing raw hashes/diffs, indentation normalization and string/comment-aware tokens remain distinct. Fixture and actual embedded record casts are captured GCC/little-endian/packed ABI observations, not portable C effective-type/provenance theorems. UBSan only, not a universal uninitialized-read detector. Partial frame checks avoid unread bytes.

Preparation history is immutable: candidate1 rejected typed-pointer versus void-pointer NULL arms in loop conditionals; candidate2 adds only explicit typed NULL casts and passes all annotation parses, then strict native syntax rejects a conditional inside HTONS. Candidate3 copies generated2 and moves that fixture conditional outside two constant HTONS expressions, preserving byte outcomes without suppression. No production/helper/contract/domain change or substantive retry follows these corrections.

Rejected review-map1 captured its own output log while still empty before final stdout filled it. That draft was not consumed by proof/native execution; its map and final log are retained without reconstructing the earlier narrative bytes. Corrected reviewed map2 redirects map-generation output outside the task input root and rehashes closed assets. This metadata qualification is separate from unchanged full captures and semantic source availability.

Every planned negative control remains present even when intended status is Unknown/missing. Effectiveness requires exit0 plus rejection of the intended named requirement, or the actual named false-post target; missing JSON and unrelated failures do not count. Candidate rejection alone does not establish an actual required-storage defect. Empty/inactive false witnesses do not establish all active Typed domains are satisfiable.

All751 installed Frama-C/Why3 share files, native compiler/system header roots, six resolved tools, source/config/private inputs and actual argv are captured before/after phases. This is not a full OS/runtime-image freeze. Typed only; warnings and unsupported checks remain explicit. All seven CSV fields/statuses/continuations/multiplicities and genuine solver variance remain; no broad path normalization. Functional memory/frame/return/dependency work only.

|Finite context|Selected property statuses|From statuses|
|---|---|---|
|evidence/combined-host-inactive|{'Valid': 51, 'Dead': 447}|{'Valid': 1}|
|evidence/eva-proofCallerEmpty|{'Valid': 68, 'Dead': 429}|{'Valid': 3}|
|evidence/eva-proofHostInactive|{'Valid': 45, 'Dead': 447}|{'Valid': 1}|
|evidence/eva-proofHostOne4|{'Dead': 441, 'Valid': 50, 'Unknown': 1}|{'Unknown': 1}|
|evidence/eva-proofHostOne6|{'Dead': 441, 'Valid': 49, 'Unknown': 1}|{'Unknown': 1}|
|evidence/eva-proofReadonly|{'Dead': 447, 'Valid': 43}|{'Valid': 1}|
|evidence/eva-proofTieEmpty|{'Valid': 34, 'Dead': 456}|{'Valid': 2}|
|evidence/eva-proofTieLow|{'Valid': 52, 'Dead': 441}|{'Valid': 3}|
|evidence/eva-proofTiePast|{'Valid': 52, 'Dead': 441}|{'Valid': 3}|
|evidence/ordinary-proofOrdinaryHost|{'Dead': 478, 'Valid': 17, 'Invalid or unreachable': 2}|{'Dead': 5}|
|evidence/ordinary-proofOrdinaryTie|{'Dead': 471, 'Valid': 49, 'Invalid or unreachable': 2}|{'Dead': 2}|

10 effective intended precondition controls; 0 ineffective/missing. Named false-post WP, exit0 Eva and native aborts remain separate. Actual nonempty successful schedules have strict passed iff Valid booleans and unique two/four-field identities. All seven CSV fields, continuations, statuses and multiplicities are retained; genuine solver/status/missing-report variance remains explicit.

Previous1,413-file PTR-generator seal rehashed unchanged.31 policy and15 feature tests passed under a separate contemporaneous capture. Replay uses explicit fresh baseline and phase paths through run_frozen.py and candidate-3/replay.py, evidence.py, native_replay.py. Read-only replay_validator.py --baseline BASE --primary PRIMARY --evidence EVIDENCE --native NATIVE --reference TASK/replay-expectations.json has no central-queue/history/test dependency. The generated three-line config relocation is bound to the exact included config; other headers remain exact. No later lease started.
