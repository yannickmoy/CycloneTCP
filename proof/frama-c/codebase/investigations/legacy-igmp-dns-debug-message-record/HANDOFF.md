# DNS DEBUG Message/ResourceRecord investigation

Review status: reviewed=false, accepted=false, certified=false. Neither general API is proved.

The distinct Message short-only theorem requires length<12 and returns before all reads/logging;173/173 obligations close under the captured models. Record remains unproved: its distinct pos<12 or pos>=length scope announces1859 then times out without JSON. Fresh restricted actual ParseName95/95 and weaker IPv4formatter14/34 are separate helper results. No native2 run or evidence transfer.

|Phase/function|Valid/scheduled|RTE valid/scheduled|
|---|---:|---:|
|primary/debugDisplayArray|21/36|13/20|
|primary/dnsDumpName|25/43|23/39|
|primary/dnsDumpQuestion|16/40|12/23|
|primary/dnsParseName|93/106|24/30|
|primary/ipv4AddrToString|16/36|8/26|
|primary/netBufferAt|43/59|15/21|
|primary/netBufferGetLength|24/24|9/9|
|primary/osResumeAllTasks|1/1|0/0|
|primary/osSuspendAllTasks|1/1|0/0|
|primary/swapInt16|2/2|0/0|
|primary/swapInt32|2/2|0/0|
|evidence/modular-proofTruncated|8/14|3/5|
|evidence/ordinary-false-separation|0/1|0/0|
|followup/combined-early|118/118|0/0|
|followup/dnsDumpMessage|173/173|50/50|
|followup/dnsParseName|95/95|30/30|
|followup/false-dnsDumpMessage|5/6|0/0|
|followup/false-dnsDumpResourceRecord|50/51|0/0|
|followup/false-dnsParseName|6/9|0/0|
|followup/ipv4AddrToString|14/34|8/26|
|followup/modular-proofEarly|7/7|0/0|
|followup/modular-proofFalseSeparation|0/1|0/0|

Missing schedules are not certificates or complete inventories:
- primary/dnsDumpMessage: exit=4, announced=None, JSON=False
- primary/dnsDumpResourceRecord: exit=1, announced=None, JSON=False
- primary/ipv6AddrToString: exit=wall_timeout, announced=194, JSON=False
- primary/nbnsParseName: exit=wall_timeout, announced=725, JSON=False
- evidence/combined-early: exit=4, announced=None, JSON=False
- evidence/false-dnsDumpMessage: exit=4, announced=None, JSON=False
- evidence/false-dnsDumpResourceRecord: exit=1, announced=None, JSON=False
- evidence/modular-proofEarly: exit=4, announced=None, JSON=False
- evidence/modular-proofHeader: exit=4, announced=None, JSON=False
- evidence/ordinary-dnsProcessResponse: exit=4, announced=None, JSON=False
- followup/dnsDumpResourceRecord: exit=wall_timeout, announced=1859, JSON=False

Initial Message scope length<=12 retains arbitrary counts and13 header logging calls before count/helper rereads. Its typed whole-header predicates emit Undefined array-size(uint8[]) for the flexible tail, then WP Duplicate IsInit_S201; they are not a validated12-byte field encoding. Initial Record preserves arbitrary ignored-input early cases plus active length<=22 and a conservative whole-tail requirement. Actual record pointer formation precedes the10-byte check; unsigned arithmetic/returned initialization/frame/termination obligations are retained. Its first WP attempt stops on the original formatter Address-of-logic-value clause.

The sole refinement drops the entire length12 Message logging domain and all active Record scans, including legitimate malformed/root names returning0. New return/frame/termination clauses form different theorems. Actual ParseName gets a freshly checked scalar-only early contract; original93/106 stays separate. Exactly two formatter C/H clauses referring to &ipAddr are removed; the local assertion, static16-byte buffer, real sprintf and all remaining clauses stay. Original16/36 and weaker14/34 remain distinct, with20open goals. No initialization/string/logger/alias bridge.

Actual original general Question/Name/NBNS/IPv6/array/buffer contracts and bodies remain present. Their fresh partial/missing schedules do not provide general caller closure. Source bodies, loops, features, Typed flags and limits remain unchanged. No further refinement or retry.

|Finite context|Selected properties (including Dead/conditional)|From statuses|
|---|---|---|
|evidence/eva-proofEarly|{'Valid': 53, 'Dead': 606, 'Considered valid': 2}|{'Valid': 2}|
|evidence/eva-proofHeader|{'Valid': 112, 'Dead': 554, 'Considered valid': 2}|{'Valid': 2}|
|evidence/eva-proofTruncated|{'Dead': 604, 'Valid': 58, 'Considered valid': 2, 'Unknown': 1}|{'Valid': 1, 'Unknown': 1}|
|evidence/ordinary-proofOrdinaryMessage|{'Dead': 624, 'Valid': 41, 'Invalid or unreachable': 2, 'Considered valid': 2}|{}|
|evidence/ordinary-proofOrdinaryRecord|{'Dead': 628, 'Valid': 37, 'Invalid or unreachable': 2, 'Considered valid': 2}|{'Dead': 2}|
|evidence/ordinary-proofReceiveOutside|{'Dead': 761, 'Valid': 104, 'Unknown': 6, 'Invalid or unreachable': 2}|{'Valid': 1, 'Unknown': 1}|
|followup/combined-early|{'Valid': 44, 'Dead': 589, 'Considered valid': 2}|{'Valid': 2}|
|followup/eva-early|{'Valid': 37, 'Dead': 589, 'Considered valid': 2}|{'Valid': 2}|
|followup/ordinary-header-rejected|{'Dead': 600, 'Valid': 25, 'Invalid or unreachable': 2, 'Considered valid': 2}|{}|
|followup/ordinary-receive-rejected|{'Dead': 733, 'Valid': 96, 'Unknown': 6, 'Invalid or unreachable': 2}|{'Valid': 1, 'Unknown': 1}|
|followup/ordinary-truncated-rejected|{'Dead': 603, 'Valid': 23, 'Invalid or unreachable': 2, 'Considered valid': 2}|{'Dead': 1}|

Independent, modular, actual-body Eva/From and combined checks are distinct. Refined combined118/118 covers only the loaded finite early fixture and cannot replace Record independent proof. Constructed larger Message17/Record23 inputs reject initial bounds; header12/truncated22 reject refined early domains. Actual dnsProcessResponse->Message17 is a production call-site diagnostic inside a constructed one-chunk fixture, with malloc NULL retained. DNS client receive is not native-executed: its size_t/PRIuSIZE variadic source/model boundary prevents an unqualified defined-public-path claim. Candidate-precondition rejection is not automatically a production defect.

Controls: 9 effective intended precondition rejections and 0 unresolved, each with actual exit and named property. Initial false WP stages lack exports; their reached Eva false posts and four initial-native early aborts remain separate. Refined named false goals and Eva status are checked individually. False-separation controls remain ordinary same-object challenges. Early witnesses do not establish active typed/FAM/logging-domain consistency.

Native original and candidate1 each execute95 explicit primary calls:44early,11partial,24Record,14Message and2real/dev/full errors. Each also directly checks4 formatter calls,1zero-array call and2earlyfalseaborts. Total190primary calls,8formatter checks,2zero-array checks and4aborts; nested calls are separate. Larger initialized packets and all data branches are finite captured GCC/ABI observations under UBSan, outside the bounded theorem.

SRV advertised data0..5 uses initialized128-byte backing here, so observed fixed-field reads past logical data remain within live storage. Existing separate-profile DNS-SRV-DUMP-WIDTH ASan/Eva allocation-bound finding is pinned and cross-referenced, with raw category/bounds qualification retained. No reproduction transfer, general network reachability or executable fix is claimed.

All16 whole-TU syntax checks and selected builds pass with recorded -Wno-unused-parameter; fixture syntax additionally suppresses unused variables/set variables. No format-warning suppression. Full original/candidate1 preprocessing is byte-identical and independently token-identical.13 selected definitions indicate selection/linkage, not universal execution. Grouped prefixes retain six actual IPv6 constants, actual noRTOS globals and each formatter static buffer once. Real stdio/parsers/formatters/array/noRTOS bodies are used without interposition or successful/no-op providers.

Actual noRTOS declarations are consumed from original adjacent Common/os_port_none.h without contracts. The private C definitions supply globally merged contracts; matching private H text is not claimed to propagate to consumed/installed public headers. Other C/H boundaries and every unchanged body/loop are audited exactly.

Rootca81b6 initial verification and43848->914bf8/e7897a follow-up verification preceded their executions. Every capture closes unchanged, with all historical versions available. The copied candidate2 initial plan/evidence/native/domain/helper metadata is explicitly inactive; execution-plan-current/contracts/domain-map/replay describe the actual follow-up. Previous1410-file Question/Name seal rehashed unchanged.31policy and15feature tests pass.

The read-only fresh-output validator accepts explicit baseline/primary/evidence/followup/native/reference paths and has no central queue/history/test dependencies. It enforces successful nonempty schedules, strict boolean passed iff Valid, unique(goal,behavior), four-field identity, argv and all seven literal CSV fields/multiplicity. Only observed autoIpChangeState generated builtin directories receive narrow normalization, preserving every other field/status. Only the exact three-line generated config include-root relocation is allowed; raw native dependency hashes and included-file identity remain captured. Genuine solver/status/missing-report variance remains explicit. No synthetic report or partition union.

All751 installed shares,27856 native system/compiler headers, source/config/actual argv and six executables are frozen per substantive phase; this is not a full OS/runtime-image capture. Typed model warnings and raw failures remain. No production executable/model change, provider substitution, initialization bridge or cryptographic analysis.

Portable replay from snapshot/CycloneTCP: TASK/full_share_freeze.py around TASK/baseline.py creates BASE_PARENT/run. Then TASK/run_frozen.py --baseline BASE --out OUT -- python3 TASK/DRIVER --run BASE --out OUT. Fixed drivers: candidate-1/replay.py, candidate-1/evidence.py, candidate-2/replay.py, candidate-1/native_replay.py. Exact patches, contracts, domain map, four-field goals, seven-column rows, source/header/model/tool/native hashes, controls and raw commands are sealed with result-dns-debug-message-record.json. No next lease started.
