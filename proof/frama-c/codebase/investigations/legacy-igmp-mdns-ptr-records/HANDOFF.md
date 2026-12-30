# mDNS IPv4/IPv6 PTR record investigation

Bounded partial-input formatting attempt; no general API, active duplicate or public-caller certificate. reviewed=false; accepted=false; certified=false.

|Schedule|Valid/total|RTE valid/total|
|---|---:|---:|
|primary/dnsEncodeName|188/191|51/51|
|primary/dnsParseName|93/106|24/30|
|primary/swapInt16|2/2|0/0|
|primary/swapInt32|2/2|0/0|
|evidence/false-mdnsCheckDuplicateRecord|18/21|0/0|
|evidence/false-mdnsResponderFormatIpv4PtrRecord|1/7|0/0|
|evidence/false-mdnsResponderFormatIpv6PtrRecord|1/7|0/0|
|evidence/modular-proofLate|36/54|7/12|
|evidence/modular-proofSuccess|28/52|7/10|
|evidence/modular-proofThird|21/36|7/12|
|evidence/modular-proofZeroEncoding|21/35|7/12|
|evidence/ordinary-false-separation|0/1|0/0|
|evidence/ordinary-mdnsResponderGenerateIpv4PtrRecords|8/32|6/11|
|evidence/ordinary-mdnsResponderGenerateIpv6PtrRecords|8/32|6/11|

Missing schedules, not certificates:
- primary/mdnsCheckDuplicateRecord: exit=wall_timeout, announced=2094, JSON=False
- primary/mdnsCompareName: exit=wall_timeout, announced=306, JSON=False
- primary/mdnsEncodeName: exit=wall_timeout, announced=1238, JSON=False
- primary/mdnsResponderFormatIpv4PtrRecord: exit=wall_timeout, announced=440, JSON=False
- primary/mdnsResponderFormatIpv6PtrRecord: exit=wall_timeout, announced=440, JSON=False
- evidence/combined-early: exit=wall_timeout, announced=242, JSON=False
- evidence/false-mdnsEncodeName: exit=wall_timeout, announced=189, JSON=False
- evidence/modular-proofDuplicateUnused: exit=1, announced=None, JSON=False
- evidence/modular-proofEarly: exit=1, announced=None, JSON=False

Domains and limitations:

Bounded source-bound candidates only. No general PTR formatter, encoder, duplicate-scanner, ordinary-generator or network certificate. Independent/helper/modular/actual-Eva/From/combined results are distinct. Missing JSON, interrupted schedules, selected posts and inventories are never closure; no partition aggregate or inherited helper success.

Primary scan domain: partial initialized descriptor fields dnsHeader/length and reached header counters; length exactly12 with arbitrary qdcount and guarded RR counters, or length>12 with all counts zero. Restricted Duplicate separately admits length<=12, arbitrary qdcount, and unused NULL name/data pointers; its general original parser/comparator cuts remain. Active duplicate native returns are outside primary domain.

Duplicate detection precedes every capacity check. Its actual body traverses questions and the answer+authority+additional count sum, masks cache-flush, compares class/type/name, and skips data/length equality when rdata is NULL. PTR passes NULL rdata. Thus a real matched existing PTR can avoid context entirely; no general duplicate-return theorem is claimed.

Initialized reverseName is bounded15/v4 or63/v6. Context.hostname is required only when initiallength<=1218; it is bounded32 characters in33-byte embedded storage. This conservative guard excludes some legitimate later first/second failures with unused context. First/second-capacity fixtures retain NULLcontext and readonly descriptor/count. Partial domains do not imply whole-object/padding initialization.

The new generic actual mdnsEncodeName contract bounds initialized instance/service/domain to63/32/6 and requires optional padded destination separated from all read strings. It admits the owner and RDATA roles, unlike prior address-only helper domains. The weak zero-or-length formula neither proves repeated measurement/write pass equality nor output initialization. Original general dnsEncodeName/dnsParseName/mdnsCompareName bodies/contracts/assertions remain; no determinism, initialization or successful-provider bridge.

Both families use the actual14-byte second capacity test (sizeof resource record10 plus sizeof Ipv4Addr4), including IPv6. Owner name is measured then written before that test. Type/class/TTL and optional cache-flush are written before the third hostname/RDATA capacity check. Failure can leave name/header bytes changed while length/count remain old. Zero encoding is not an error and may leave partial writes; rdlength is assigned only after final actual encoder call.

Success writes network-order PTR type/class/TTL and RDATA length/name, increments host-order uint16 ancount, then message.length. Explicit separation excludes some defined aliases and preserves subsequent source/metadata rereads. Frames and field posts use their stated prestate; packed byte/typed validity and range/base obligations remain model-qualified. No whole-object or general alias-preservation theorem is inferred.

No unsigned-wrap domain: initial offset plus conservative owner bound, record header and44-byte hostname allowance must not wrap. Writable padding may extend past logical1232 even on rejection. Native1400-byte owned backing is a finite fixture extent, not production allocation or public-call reachability evidence. Native invalid/zero name cases and third-failure headers are defined initialized-byte observations, not protocol-valid reverse-DNS packet claims.

Native926 explicit positive primaries/view comprise896 matrix,6 partial-field/readonly and24 active-duplicate cases; three additional nested calls come from two actual generators.102 direct Duplicate checks and four native false aborts/view are separate. Matrix expected392success/264first/200second/40third. Counter wrap is exercised only in short partial cases. False early witnesses establish reachability there, not consistency of every stronger active Typed precondition.

Native original/candidate bodies are verbatim selected definitions grouped by original TU with actual declaration/global prefix retained once. Eleven definitions are a selection/linkage count, not universal execution. UBSan only; captured GCC little-endian packed-buffer/typed-cast ABI, no portable effective-type/provenance theorem. Raw preprocessing, exact diffs and string/comment-aware token checks are independent. Strict whole-TU outcomes and selected/fixture warning allowances remain explicit. No interposition, backend, logger or libc replacement.

Actual GenerateIpv4/6PtrRecords remain original source-bound caller challenges. Captured address-list sizes are1 and3; finite native uses IPv4one and IPv6two distinct valid rows. The second IPv6append populated packet falls outside no_active_scan. No ordinary caller, higher-level response send or full network theorem follows.

Approved native_replay identity text contains a stale GenerateIpv4/6AddrRecords label. Actual mapped selections, source definitions, compile arguments and calls are PtrRecords; exact approved bytes are preserved. No analysis retry or source/config/model repair is used to correct metadata.

Intended negative controls require actual successful Eva exit and the named rejected property; failed/Unknown or missing intended rows are ineffective, even if another precondition is rejected. Named false WP goals, actual-body Eva rejections, false-separation WP and native aborts have separate accounting. A rejected stronger candidate precondition does not by itself establish an actual storage defect.

All751 installed Frama-C/Why3 share files, native compiler/system header roots, six resolved tools, source/config/private assets and actual argv are frozen before and after each substantive phase. This is not a full OS/runtime-image freeze. Typed only; warnings, unsupported alignment/function-pointer checks and all helper/model cuts remain visible. Functional formatting/memory/dependencies only; no cryptographic analysis.

|Finite context|Selected property statuses|From statuses|
|---|---|---|
|evidence/eva-proofDuplicateUnused|{'Dead': 709, 'Valid': 100}|{'Valid': 2}|
|evidence/eva-proofEarly|{'Valid': 265, 'Dead': 567, 'Unknown': 4}|{'Valid': 3, 'Unknown': 3}|
|evidence/eva-proofLate|{'Dead': 504, 'Valid': 338, 'Unknown': 3}|{'Valid': 4, 'Unknown': 2}|
|evidence/eva-proofSuccess|{'Valid': 443, 'Dead': 408, 'Unknown': 3}|{'Valid': 7, 'Unknown': 2}|
|evidence/eva-proofThird|{'Valid': 280, 'Dead': 557, 'Unknown': 2}|{'Valid': 6, 'Unknown': 1}|
|evidence/eva-proofZeroEncoding|{'Valid': 284, 'Dead': 556, 'Unknown': 2}|{'Valid': 7, 'Unknown': 1}|
|evidence/ordinary-proofOrdinaryGenerate|{'Valid': 337, 'Unknown': 18, 'Dead': 486}|{'Valid': 4, 'Unknown': 5}|

11 effective intended precondition controls; 2 ineffective/missing. Named false-post WP, exit0 Eva and native aborts remain separate. Actual nonempty successful schedules have strict passed iff Valid booleans and unique two/four-field identities. All seven CSV fields, continuations, statuses and multiplicities are retained; genuine solver/status/missing-report variance remains explicit.

Previous1,011-file address-record seal rehashed unchanged.31 policy and15 feature tests passed under a separate contemporaneous capture. Replay uses explicit fresh baseline and phase paths through run_frozen.py and candidate-1/replay.py, evidence.py, native_replay.py. Read-only replay_validator.py --baseline BASE --primary PRIMARY --evidence EVIDENCE --native NATIVE --reference TASK/replay-expectations.json has no central-queue/history/test dependency. The generated three-line config relocation is bound to the exact included config; other headers remain exact. No later lease started.
