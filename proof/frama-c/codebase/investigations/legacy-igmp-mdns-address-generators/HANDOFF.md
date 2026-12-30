# mDNS IPv4/IPv6 address-record generator investigation

Bounded inactive/first-capacity-error generation attempt; no general API, active duplicate or public-caller certificate. reviewed=false; accepted=false; certified=false.

|Schedule|Valid/total|RTE valid/total|
|---|---:|---:|
|primary/dnsEncodeName|188/191|51/51|
|primary/dnsParseName|93/106|24/30|
|primary/mdnsCheckDuplicateRecord|884/890|213/218|
|primary/mdnsResponderGenerateIpv4AddrRecords|67/67|11/11|
|primary/mdnsResponderGenerateIpv6AddrRecords|87/87|11/11|
|primary/swapInt16|2/2|0/0|
|primary/swapInt32|2/2|0/0|
|evidence/combined-inactive6|39/39|0/0|
|evidence/false-mdnsCheckDuplicateRecord|20/21|0/0|
|evidence/false-mdnsEncodeName|184/189|0/0|
|evidence/false-mdnsResponderFormatIpv4AddrRecord|4/5|0/0|
|evidence/false-mdnsResponderFormatIpv6AddrRecord|4/5|0/0|
|evidence/false-mdnsResponderGenerateIpv4AddrRecords|1/2|0/0|
|evidence/false-mdnsResponderGenerateIpv6AddrRecords|0/2|0/0|
|evidence/modular-proofInactive4|4/4|0/0|
|evidence/modular-proofInactive6|6/6|2/2|
|evidence/modular-proofMeasure|8/18|0/0|
|evidence/modular-proofReadonlyInactive|3/5|0/0|
|evidence/ordinary-false-separation|0/1|0/0|
|evidence/ordinary-mdnsResponderSendAnnouncement|8/18|6/14|
|evidence/ordinary-mdnsResponderSendGoodbye|8/18|6/14|

Missing schedules, not certificates:
- primary/mdnsCompareName: exit=wall_timeout, announced=306, JSON=False
- primary/mdnsEncodeName: exit=wall_timeout, announced=1238, JSON=False
- primary/mdnsResponderFormatIpv4AddrRecord: exit=wall_timeout, announced=173, JSON=False
- primary/mdnsResponderFormatIpv6AddrRecord: exit=wall_timeout, announced=173, JSON=False
- evidence/modular-proofDuplicateUnused: exit=1, announced=None, JSON=False
- evidence/modular-proofEarly4: exit=1, announced=None, JSON=False
- evidence/modular-proofEarly6At0: exit=1, announced=None, JSON=False
- evidence/modular-proofEarly6At1: exit=1, announced=None, JSON=False
- evidence/modular-proofEarly6At2: exit=1, announced=None, JSON=False
- evidence/ordinary-mdnsResponderGenerateAdditionalRecords: exit=wall_timeout, announced=641, JSON=False

Domains and limitations:

Bounded source-bound candidates only: all reached flags inactive, or a first active row whose actual formatter must return a first-capacity error. No general generator, active duplicate, successful append, ordinary caller or network certificate. Independent/helper/modular/actual-Eva/From/combined results are distinct; missing or interrupted JSON is never closure and no portfolio or historical-helper sum is used.

Both families are enabled in the exact captured profile: IPv4 list size1, IPv6 size3, hostname bound32 characters in33-byte storage, message capacity1232. Literal predicate bounds are checked against that profile. Disabled-family returns are not transferred into enabled-family proofs.

Inactive domain requires only readable initialized valid flags, each equal FALSE. It admits readonly partial context, NULL message and unused hostname/payload/count fields. No whole-context or padding initialization is implied. First-active behaviors require a false prefix, initialized nonzero active flag and conservatively readable whole active row for embedded payload pointer formation; payload and later flags need no initialization.

Active first-error domain additionally requires initialized hostname of at most32 characters, readable initialized message length/header fields and all four initialized header counters zero. Length is greater than1232 and no greater than SIZE_MAX-strlen(hostname)-8. Readonly context/message/header are admitted and no separation is imposed: no-write/helper preservation remains an actual proof obligation. Conservative whole-row spatial validity excludes some legitimate smaller readable slices.

Actual order is error=NO_ERROR, bounded loop guard, current live valid read, actual family formatter with embedded rdata pointer, increment, then next guard. A nonzero helper result stops before later valid reads. This later-flag avoidance is conditional on independently established helper return/frame and returned-local initialization obligations, not on the new annotation alone. Exact prestate predicates determine behavior selectors and From guards.

Six fresh matched C/H contracts are investigated independently: two generators, two first-capacity-error formatters, all-zero-count Duplicate, and NULL-destination measurement encoder. Formatter contracts do not require initialized payload. Duplicate ignores message.length/name/data only because all counters are zero; actual loops and original general parser/comparator boundaries remain. Original general DNS encoder/parser/name comparator/endian and three broader caller contracts are retained, with any original C/H differences explicit.

The measurement contract admits initialized bounded instance, empty service, exact .local domain and NULL destination. It promises only a bounded zero-or-length formula. Original dnsEncodeName bodies/contracts remain; no deterministic result, initialized-string, successful-helper or returned-local bridge is added. Independent missing/Unknown helper obligations keep dependent formatter and generator conclusions qualified.

General actual formatters perform duplicate detection first, then measurement, first capacity check, second real encoding and another capacity check before header/data/count/length updates. Zero encoding is not an error and capacity errors can leave partial bytes in broader paths. Successful appends, existing records, aliases that mutate later flags/source/metadata and second IPv6 append scans are excluded from the scoped generator/helper contracts; finite native observations do not extend that scope.

Native per view has242 direct positive generator calls:160 matrix,4 inactive,64 partial first-error and14 active-duplicate calls. Matrix observes84 success,48 first-capacity and28 second-capacity results;88 is an oracle count of appended records, not measured dynamic formatter calls. Nine direct helper checks and six actual-body false-post aborts are separate. No nested formatter invocation count is claimed.

Matrix and duplicate fixtures use initialized context/owned1400-byte backing and exact byte/frame oracles. Successful and duplicate paths are outside both primary and fresh helper domains. Partial fixtures initialize only reached flags/hostname/descriptor/counters, inspect only those initialized fields and permit uninitialized later flags/payload. Readonly inactive globals are separate from stack partial cases. UBSan is not a general uninitialized-read detector or proof of candidate consistency.

Native original/candidate bodies are verbatim selected definitions grouped by original TU, with declaration/global prefix retained once. Eleven definitions are linkage selections rather than universal execution coverage. Raw PP hashes/diffs, indentation normalization and string/comment-aware tokens are checked independently. Actual MDNS IPv6 multicast constant/global binding is retained once; no mutable static definition is duplicated. Captured GCC little-endian packed-buffer casts are finite ABI observations, not a portable effective-type/provenance theorem. No interposition, backend, libc or logger replacement.

Actual SendAnnouncement, SendGoodbye and GenerateAdditionalRecords are source-bound broad caller diagnostics, with original allocation/send/other helper boundaries. Constructed proofOrdinarySuccess retains real calloc NULL and two valid IPv6 rows but intentionally violates the first-error generator domain. Saved-Eva inactive6 context is distinct from independent primary/helper proof and is not summed into it.

Candidate1 was rejected during diagnostic parsing for literal unbound logic variable j in From lists. Candidate2 changes only two generator list-formatting strings and the ten resulting C/H/false-view files to literal profile-bound indices. Requirements, posts, labeled predicates, loops, helper contracts, bodies, fixtures and native oracles are unchanged. Rejected setup and exact correction maps/diffs remain; candidate1 received no substantive run.

Each planned negative control is retained even when intended CSV/property is absent. Effective Eva controls require exit0 and the named rejected property; other rejection or Unknown is ineffective for the intended label. Six named false-post WP goals, actual-body Eva rejections, false-separation WP and native aborts have separate accounting. Early witnesses establish reachability there, not satisfiability of all stronger active Typed requirements. Rejecting a stronger candidate precondition alone is not an actual required-storage defect.

All751 installed Frama-C/Why3 shares, compiler/system header roots, six resolved tools, source/config/private assets and actual argv are captured before/after each phase. This is not a full OS/runtime-image freeze. Typed only; model warnings, unsupported checks, frame/termination/initialization and helper cuts remain explicit. Full seven-column CSV rows/statuses/continuations/multiplicities are preserved; any narrowly qualified path normalization is distinct from genuine solver/status variance. Functional formatting/memory/dependencies only; no cryptographic analysis.

|Finite context|Selected property statuses|From statuses|
|---|---|---|
|evidence/combined-inactive6|{'Dead': 579, 'Valid': 46}|{'Valid': 1}|
|evidence/eva-proofDuplicateUnused|{'Dead': 550, 'Valid': 68}|{'Valid': 1}|
|evidence/eva-proofEarly4|{'Dead': 459, 'Valid': 169, 'Unknown': 4}|{'Valid': 2, 'Unknown': 3}|
|evidence/eva-proofEarly6At0|{'Dead': 459, 'Valid': 169, 'Unknown': 4}|{'Valid': 2, 'Unknown': 3}|
|evidence/eva-proofEarly6At1|{'Dead': 459, 'Valid': 169, 'Unknown': 4}|{'Valid': 2, 'Unknown': 3}|
|evidence/eva-proofEarly6At2|{'Dead': 459, 'Valid': 170, 'Unknown': 4}|{'Valid': 2, 'Unknown': 3}|
|evidence/eva-proofInactive4|{'Valid': 39, 'Dead': 579}|{'Valid': 1}|
|evidence/eva-proofInactive6|{'Dead': 579, 'Valid': 41}|{'Valid': 1}|
|evidence/eva-proofMeasure|{'Dead': 518, 'Valid': 101, 'Unknown': 2}|{'Valid': 1, 'Unknown': 1}|
|evidence/eva-proofReadonlyInactive|{'Dead': 565, 'Valid': 57}|{'Valid': 2}|
|evidence/ordinary-proofOrdinarySuccess|{'Dead': 599, 'Valid': 26, 'Invalid or unreachable': 2}|{'Dead': 4}|

13 effective intended precondition controls; 0 ineffective/missing. Named false-post WP, exit0 Eva and native aborts remain separate. Actual nonempty successful schedules have strict passed iff Valid booleans and unique two/four-field identities. All seven CSV fields, continuations, statuses and multiplicities are retained; genuine solver/status/missing-report variance remains explicit.

Previous889-file PTR-record seal rehashed unchanged.31 policy and15 feature tests passed under a separate contemporaneous capture. Replay uses explicit fresh baseline and phase paths through run_frozen.py and candidate-2/replay.py, evidence.py, native_replay.py. Read-only replay_validator.py --baseline BASE --primary PRIMARY --evidence EVIDENCE --native NATIVE --reference TASK/replay-expectations.json has no central-queue/history/test dependency. The generated three-line config relocation is bound to the exact included config; other headers remain exact. No later lease started.
