# mDNS IPv4/IPv6 PTR record generator investigation

Bounded inactive/first-capacity-error generation attempt; no general API, active duplicate or public-caller certificate. reviewed=false; accepted=false; certified=false.

|Schedule|Valid/total|RTE valid/total|
|---|---:|---:|
|primary/dnsEncodeName|188/191|51/51|
|primary/dnsParseName|93/106|24/30|
|primary/mdnsCheckDuplicateRecord|884/890|213/218|
|primary/mdnsResponderGenerateIpv4PtrRecords|67/67|11/11|
|primary/mdnsResponderGenerateIpv6PtrRecords|87/87|11/11|
|primary/swapInt16|2/2|0/0|
|primary/swapInt32|2/2|0/0|
|evidence/combined-inactive6|39/39|0/0|
|evidence/false-mdnsCheckDuplicateRecord|20/21|0/0|
|evidence/false-mdnsEncodeName|182/189|0/0|
|evidence/false-mdnsResponderFormatIpv4PtrRecord|6/7|0/0|
|evidence/false-mdnsResponderFormatIpv6PtrRecord|4/7|0/0|
|evidence/false-mdnsResponderGenerateIpv4PtrRecords|1/2|0/0|
|evidence/false-mdnsResponderGenerateIpv6PtrRecords|0/2|0/0|
|evidence/modular-proofInactive4|4/4|0/0|
|evidence/modular-proofInactive6|6/6|2/2|
|evidence/modular-proofMeasure|9/33|0/0|
|evidence/modular-proofReadonlyInactive|3/5|0/0|
|evidence/ordinary-false-separation|0/1|0/0|
|evidence/ordinary-mdnsResponderSendAnnouncement|9/18|7/14|
|evidence/ordinary-mdnsResponderSendGoodbye|9/18|7/14|

Missing schedules, not certificates:
- primary/mdnsCompareName: exit=wall_timeout, announced=306, JSON=False
- primary/mdnsEncodeName: exit=wall_timeout, announced=1238, JSON=False
- primary/mdnsResponderFormatIpv4PtrRecord: exit=wall_timeout, announced=257, JSON=False
- primary/mdnsResponderFormatIpv6PtrRecord: exit=wall_timeout, announced=257, JSON=False
- evidence/modular-proofDuplicateUnused: exit=1, announced=None, JSON=False
- evidence/modular-proofEarly4: exit=1, announced=None, JSON=False
- evidence/modular-proofEarly6At0: exit=1, announced=None, JSON=False
- evidence/modular-proofEarly6At1: exit=1, announced=None, JSON=False
- evidence/modular-proofEarly6At2: exit=1, announced=None, JSON=False

Domains and limitations:

Bounded source-bound candidates only: all reached flags inactive, or a first active row whose actual PTR formatter must return a first-capacity error. No general generator/PTR formatter/duplicate scanner/encoder, successful append, ordinary caller or network certificate. Independent/helper/modular/actual-Eva/From/combined results are distinct. Missing or interrupted JSON is never closure; no partition or historical-helper aggregate.

Captured enabled profile has IPv4 one slot, IPv6 three slots, reverse-name storage16/64 bytes with string bounds15/63, hostname32 characters in33-byte storage and message capacity1232. Literal bounds are checked by fresh preprocessing/static assertions. Disabled-family no-read returns are not transferred into these enabled-family results.

Inactive domain requires only readable initialized valid flags equal FALSE. Readonly partial context and NULL message are admitted; reverse names, hostname, addresses, counts and descriptor are unused. First-active behaviors require initialized false prefix/nonzero flag, conservatively readable whole active row for embedded pointer formation, and initialized active reverseName through NUL. Later flags, hostname and address bytes are not required. This is not whole-object or padding initialization.

Active first-error domain requires readable initialized descriptor length/header fields and all four initialized header counters zero. Length exceeds1232 and does not exceed SIZE_MAX-strlen(reverseName)-15 for IPv4 or minus11 for IPv6. No separation or writable storage is required: readonly inputs are admitted, and helper no-write/return/termination obligations must be independently justified. Whole active-row spatial validity is deliberately stronger than just reached field/string slices.

Generator order remains error=NO_ERROR, bounded guard, live valid read, actual PTR formatter with the embedded reverseName pointer, increment and next guard. A nonzero helper result prevents later flag reads; that conclusion remains conditional on independently established helper return/frame/initialization and termination cuts. Prestate predicates determine behavior selectors and per-prefix From lists; no arbitrary alias/callback preservation is inferred.

Six fresh matched C/H contracts are investigated independently: two PTR generators, two first-capacity-error PTR formatters, all-zero-count Duplicate and NULL-destination reverse-name measurement. Formatter context/hostname are unused on the scoped first error and may beNULL. Duplicate admits unused message.length and NULL name/data because all counters are zero. Seven original DNS encode/parse, Compare, endian and Announcement/Goodbye contracts remain, including any original C/H mismatch; no earlier address/PTR proof is imported.

The measurement contract admits initialized reverse instance length<=63, initialized exact service in-addr orip6, initialized .arpa and NULL destination. It promises only bounded zero-or-length cases, with bound strlen(instance)+strlen(service)+8. Zero encoding is not an error. It is not a general output-initialization/determinism theorem, nor does it cover the second write pass or hostname/.local RDATA pass. Actual original DNS helper bodies/contracts remain; no initialized-result or successful-provider bridge.

Actual PTR formatting checks duplicates before every capacity check. Owner measurement precedes the second actual encoding/write. BOTH families use a14-byte second check (resource header10 plus sizeof Ipv4Addr4). Type/class/TTL and optional cache-flush are written before the third hostname/RDATA capacity check. Broader failures may leave owner/header bytes changed while length/count retain their last completed values. Success writes RDATA/rdlength, increments host-order ancount, then length. These broader paths are excluded from the first-error theorem and remain finite native/source observations.

Native per view has284 direct positive generator calls:200 matrix,4inactive,66partial and14duplicate. Matrix observes100success/48first-capacity/48second-capacity/4third-capacity results;112 is an appended-record byte-oracle count, not measured dynamic formatter calls. Fourteen direct helper checks and six actual-body false-post aborts are separate. No nested dynamic invocation count is claimed.

Matrix uses fully initialized contexts and owned1400-byte backing; non12 initial offsets are initialized byte/capacity cases rather than structurally valid record layouts. Exact byte oracles retain owner writes and header writes before later errors. Successful and duplicate paths are outside both primary and fresh helper domains. Sixty-four sparse first-error contexts initialize only prefix/active flags, active reverse name, descriptor fields and four counters; frame assertions read only those initialized fields. Two additional active cases use readonly fully initialized context/descriptor/header. Four inactive calls include two sparse and two readonly cases.

Fourteen native duplicate calls use seven IPv6 masks with repeated owner names: after the first actual append, hostname changes before the second generator call. Actual PTR Duplicate supplies NULL rdata and therefore ignores differing data, TTL and cache-flush when matching type/class/name. Packet/descriptor preservation is observed finitely; this is outside the zero-count helper domain and is not a general duplicate, protocol-validity or public-reachability theorem.

Native original/candidate bodies are verbatim selected definitions grouped by original TU, preserving actual declaration/global prefix once. Eleven definitions are linkage selections, not universal execution. Raw PP hashes/diffs, indentation normalization and string/comment-aware tokens are checked independently; actual MDNS IPv6 multicast constant is retained once and no mutable static is duplicated. UBSan only, captured little-endian GCC packed-buffer/cast ABI; no portable effective-type/provenance or universal uninitialized-read theorem. No interposition, backend, libc or logger substitute.

Actual Announcement/Goodbye first create a message, then generate A before IPv4PTR and AAAA before IPv6PTR, stop on each error, send and free. Allocation failure can avoid context entirely; earlier successful address appends can violate zero-counter PTR assumptions. These are broad unchanged-source caller diagnostics with allocation/send/helper cuts. The constructed two-row IPv6 success challenge retains real callocNULL and deliberately violates the first-error domain. Saved-Eva inactive6 is separate and never added to independent counts.

Preparation history is preserved without substantive runs for candidates1/2/3: candidate1 parser rejected const in an ACSL predicate parameter; candidate2 parser rejected implicit embedded-array decay; candidate3 parsed but a leftover dynamic template name placed the generator loop clauses on Addr functions. Candidate4 is the first substantive view: explicit logic pointer spelling is retained and identical loop clauses are relocated to the intended PTR bodies, restoring original Addr bodies byte-for-byte. The third change is a semantic annotation-location correction, not theorem equivalence. All exact deltas/captures remain; source-checker-specific review chronology is recorded accurately.

Every planned negative control is retained even when intended CSV/property is absent. Effective Eva controls require exit0 and the named rejected property; another failure/Unknown is ineffective for the intended label. Six named false WP targets, actual-body Eva rejections, false-separation WP and native aborts have separate accounting. Early witnesses establish reachability there, not consistency of all stronger active Typed requirements. Rejecting a stronger candidate precondition alone is not an actual required-storage defect.

All751 installed Frama-C/Why3 share files, native compiler/system header roots, six resolved tools, source/config/private assets and actual argv are captured before/after each phase. This is not a complete OS/runtime-image freeze. Typed only; warnings, unsupported alignment/function-pointer checks, frame/termination/initialization and helper cuts remain explicit. All seven CSV fields/statuses/continuations/multiplicities remain; any narrow path qualification is separate from genuine solver/status variance. Functional formatting/memory/dependencies only; no cryptographic analysis.

|Finite context|Selected property statuses|From statuses|
|---|---|---|
|evidence/combined-inactive6|{'Dead': 610, 'Valid': 46}|{'Valid': 1}|
|evidence/eva-proofDuplicateUnused|{'Dead': 581, 'Valid': 68}|{'Valid': 1}|
|evidence/eva-proofEarly4|{'Dead': 483, 'Valid': 176, 'Unknown': 4}|{'Valid': 2, 'Unknown': 3}|
|evidence/eva-proofEarly6At0|{'Dead': 483, 'Valid': 176, 'Unknown': 4}|{'Valid': 2, 'Unknown': 3}|
|evidence/eva-proofEarly6At1|{'Dead': 483, 'Valid': 176, 'Unknown': 4}|{'Valid': 2, 'Unknown': 3}|
|evidence/eva-proofEarly6At2|{'Dead': 483, 'Valid': 177, 'Unknown': 4}|{'Valid': 2, 'Unknown': 3}|
|evidence/eva-proofInactive4|{'Valid': 39, 'Dead': 610}|{'Valid': 1}|
|evidence/eva-proofInactive6|{'Dead': 610, 'Valid': 41}|{'Valid': 1}|
|evidence/eva-proofMeasure|{'Dead': 523, 'Valid': 127, 'Unknown': 2}|{'Valid': 1, 'Unknown': 1}|
|evidence/eva-proofReadonlyInactive|{'Dead': 596, 'Valid': 57}|{'Valid': 2}|
|evidence/ordinary-proofOrdinarySuccess|{'Dead': 624, 'Valid': 34, 'Invalid or unreachable': 2}|{'Dead': 4}|

13 effective intended precondition controls; 0 ineffective/missing. Named false-post WP, exit0 Eva and native aborts remain separate. Actual nonempty successful schedules have strict passed iff Valid booleans and unique two/four-field identities. All seven CSV fields, continuations, statuses and multiplicities are retained; genuine solver/status/missing-report variance remains explicit.

Previous1,135-file address-generator seal rehashed unchanged.31 policy and15 feature tests passed under a separate contemporaneous capture. Replay uses explicit fresh baseline and phase paths through run_frozen.py and candidate-4/replay.py, evidence.py, native_replay.py. Read-only replay_validator.py --baseline BASE --primary PRIMARY --evidence EVIDENCE --native NATIVE --reference TASK/replay-expectations.json has no central-queue/history/test dependency. The generated three-line config relocation is bound to the exact included config; other headers remain exact. No later lease started.
