# DNS DEBUG Question/Name investigation

Review status: reviewed=false, accepted=false, certified=false. Neither general nor restricted primary APIs are fully proved.

The one distinct early-only refinement admits no active scanning/logging: Question requires pos<12 or pos>=length; Name and the fresh actual ParseName helper also permit level>=4. Pointers may be unused/NULL on these actual source branches. This replaces three matched private C/H contracts; it is a different theorem from the original guarded general candidate. No candidate2 native run is claimed.

|Phase/function|Valid/scheduled|RTE valid/scheduled|
|---|---:|---:|
|primary/dnsParseName|93/106|24/30|
|primary/osResumeAllTasks|1/1|0/0|
|primary/osSuspendAllTasks|1/1|0/0|
|primary/swapInt16|2/2|0/0|
|evidence/combined-early|20/25|0/0|
|evidence/false-dnsDumpName|2/9|0/0|
|evidence/false-dnsDumpQuestion|0/6|0/0|
|evidence/modular-proofEarly|22/22|0/0|
|evidence/modular-proofQuestion|9/23|6/10|
|evidence/modular-proofRoot|7/15|4/6|
|evidence/ordinary-false-separation|0/1|0/0|
|followup/combined-early|22/25|0/0|
|followup/dnsDumpQuestion|122/123|22/23|
|followup/dnsParseName|95/95|30/30|
|followup/false-dnsDumpName|2/9|0/0|
|followup/false-dnsDumpQuestion|5/6|0/0|
|followup/false-dnsParseName|6/9|0/0|
|followup/modular-proofEarly|8/8|0/0|
|followup/modular-proofFalseSeparation|0/1|0/0|

Missing schedules are not certificates or complete inventories:
- primary/dnsDumpName: exit=wall_timeout, announced=141, JSON=False
- primary/dnsDumpQuestion: exit=wall_timeout, announced=135, JSON=False
- primary/nbnsParseName: exit=wall_timeout, announced=725, JSON=False
- evidence/ordinary-dnsDumpMessage: exit=wall_timeout, announced=75, JSON=False
- followup/dnsDumpName: exit=wall_timeout, announced=128, JSON=False

Original helper ParseName93/106 and new restricted helper95/95 are separate scopes. Restricted Question122/123 retains the actual-helper returned-local initialization obligation. Restricted Name128 announced obligations time out without JSON. Original Name loop annotations remain unchanged, including lack of a logger-preserving loop frame; no additional refinement, initialization bridge or retry.

Initial Question requires every potential typed question offset readable with initialized qtype/qclass, in addition to the initialized byte tail. This is deliberately stronger than actual selected-offset reads and malformed/NBNS early returns. The actual17-byte proofQuestion caller has three typed preconditions Unknown even though its final numeric result assertion is Valid. Full-tail bytes do not establish the typed initialization/alias domain, and early false-post controls do not establish its consistency or satisfiability.

Name actual compression/label recursion and logger rereads remain visible. Question calls actual ParseName first, then guards question extent; NB32 uses actual NBNS at the original position, other types log Name. It rereads qtype/qclass after logging. General NBNS725 has no report; logging/libc effects and helper cuts are not assumed closed.

|Finite context|Selected properties (including Dead/conditional)|From statuses|
|---|---|---|
|evidence/combined-early|{'Valid': 65, 'Dead': 356, 'Unknown': 2}|{'Valid': 3}|
|evidence/eva-proofEarly|{'Valid': 59, 'Dead': 356}|{'Valid': 3}|
|evidence/eva-proofOrdinary|{'Valid': 167, 'Dead': 257, 'Unknown': 6}|{'Valid': 2}|
|evidence/eva-proofQuestion|{'Valid': 90, 'Dead': 331, 'Unknown': 6}|{'Valid': 2}|
|evidence/eva-proofRoot|{'Dead': 374, 'Valid': 39}|{}|
|followup/combined-early|{'Valid': 39, 'Dead': 339, 'Partially proven': 1}|{'Valid': 3}|
|followup/eva-early|{'Valid': 33, 'Dead': 339}|{'Valid': 3}|
|followup/ordinary-Name-rejected|{'Dead': 359, 'Valid': 13, 'Invalid or unreachable': 2}|{'Dead': 1}|
|followup/ordinary-Question-rejected|{'Valid': 84, 'Dead': 300, 'Invalid or unreachable': 2}|{'Valid': 1, 'Dead': 1}|

Modular caller, actual-body Eva/From and combined checks are distinct from independent primary/helper proof. The actual Message->Question17-byte challenge rejects early_input at a production call site within a constructed fixture. The root->Name13-byte challenge is a constructed caller only. Both retain real malloc failure paths. These are narrow-contract incompatibilities, not production defects.

Controls: 10 effective intended precondition rejections and 0 unresolved. Each has actual exit/status and named property in result. All false-post controls use actual early-return witnesses; named WP false goals and Eva rejection are checked separately. Neither initial/native controls nor helper success transfer automatically to restricted primaries. Initial negative6 rejects the stronger unused-qclass requirement; the native actual NBNS early return with uninitialized qclass is outside that candidate scope.

Native original/candidate1 each execute66 explicit primary calls:16 early,4 partial,28 Name,16 Question and2 real /dev/full error cases. Each directly checks ParseName29 times (28 Name cases plus1 error case), NBNS5 times, and has2 reachable early false-post aborts. Total132 explicit primary calls,58 direct ParseName,10 direct NBNS and4 aborts. Original28-parser-check plan remains sealed with a separate corrected accounting note. Nested calls are distinct.

All10 whole-TU native syntax checks succeed. Full original/candidate1 preprocessing is byte-identical and independently token-identical. Seven selected definitions are selection/linkage counts, not universal execution. Grouped units retain one actual declaration/global prefix per source, including unused noRTOS globals; no clock theorem. Native Message and NBNS receive are not executed.

Real fprintf, parsers and noRTOS bodies are used without logger interposition/substitution. Captured GCC/ABI packed/byte-array overlays and UBSan are finite observations, not portable effective-type/provenance or generic logger/alias proofs. Partial and wrapped-skipped NBNS cases preserve actual unsigned guard ordering. No candidate2 native transfer.

DEBUG5 enabled bodies/profile and DEBUG0 absent-body diagnostic are explicit. All751 share files,27856 native system/compiler headers, source/config/actual argv and six executables are frozen per substantive phase; not a full OS/runtime-image capture. Typed model warnings and every raw diagnostic remain. No production executable/model change, successful provider, initialization bridge or cryptographic analysis.

Initial root66269->104560 and follow-up root66356->3b7e8c exact-map authorizations preceded their respective execution. All captures closed unchanged. Previous1656-file DebugReportGroup bundle rehashed unchanged.31 policy and15 feature tests pass.

The read-only validator uses explicit fresh --baseline/--primary/--evidence/--followup/--native/--reference paths and has no central queue/history/test dependencies. It enforces successful nonempty schedules, strict boolean passed iff Valid, unique(goal,behavior), four-field identity, actual commands, all seven literal CSV fields and multiplicity. No generated builtin-directory rows occur; no path equivalence is applied beyond task/baseline/output roots. Genuine solver/status/missing-report variance remains explicit. No synthetic report or partition union.

Portable replay from snapshot/CycloneTCP: TASK/full_share_freeze.py around TASK/baseline.py creates BASE_PARENT/run. Then TASK/run_frozen.py --baseline BASE --out OUT -- python3 TASK/DRIVER --run BASE --out OUT. Fixed drivers: candidate-1/replay.py, candidate-1/evidence.py, candidate-2/replay.py, candidate-1/native_replay.py. Exact patches, contracts, domain map, four-field goals, seven-column rows, source/header/model/tool/native hashes, controls and raw commands are sealed with result-dns-debug-question-name.json. No next lease started.
