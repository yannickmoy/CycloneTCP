# Parallel IGMP debug ReportV3 and GroupRecord investigation

The following source-bound results and history are from the sealed worker. Fresh coordinator outcomes and variances are appended after this account. Main production C/H remains unchanged.

Review status: reviewed=false, accepted=false, certified=false. General logging APIs remain unproved.

Fresh coordinator replay: the short-only Report75/75 and Group66/66 schedules completed. Group false-post WP/Eva, combined-short, and the actual dispatcher rejection challenge reached their wall limits without JSON/CSV. Their worker results below are historical only. Fresh Report false-post WP/Eva and13 intended precondition controls completed; exact named alarms, source sites and target final states are independently bound. No retry or general API claim.

The distinct source-bound short theorem requires length<8 for both functions. It checks termination, no exit and assigns nothing with no pointer-field requirements. Actual bodies return before reads or logging. Every full-header/logging/record/source traversal call is excluded; this is a narrower theorem, not an equivalent replacement for the initial candidate.

|Phase/function|Valid/scheduled|RTE valid/scheduled|
|---|---:|---:|
|primary/igmpDecodeFloatingPointValue|7/11|4/6|
|primary/igmpDumpGroupRecord|47/68|8/20|
|primary/igmpGetParamName|30/32|11/11|
|primary/ipv4AddrToString|14/34|8/26|
|primary/osResumeAllTasks|1/1|0/0|
|primary/osSuspendAllTasks|1/1|0/0|
|primary/swapInt16|2/2|0/0|
|followup/combined-short|8/8|0/0|
|followup/false-igmpDumpGroupRecord|2/3|0/0|
|followup/false-igmpDumpMessageMembershipReportV3|4/5|0/0|
|followup/igmpDumpGroupRecord|66/66|20/20|
|followup/igmpDumpMessageMembershipReportV3|75/75|27/27|
|followup/ipv4AddrToString|14/34|8/26|
|followup/modular-proofFalseSeparation|0/1|0/0|
|followup/modular-proofShort|8/8|0/0|

Missing schedules are not certificates or complete inventories:
- primary/igmpDumpMessageMembershipReportV3: exit=wall_timeout, announced=85, JSON=False
- evidence/ordinary-igmpDumpMessage: exit=wall_timeout, announced=92, JSON=False

Initial Report guard domain: length8..15 requires only consumed header fields even with nonzero count. Length>=16 with PRESTATE count>0 requires every advertised tail byte readable/initialized, stronger than actual prefix/aux/ignored-suffix reads. PRESTATE count0 permits unused tail even with SIZE_MAX, but actual logger calls precede count reread and alias preservation is not established. Group logs type/name and aux before rejecting source extent; its check is8+4*htons(numSources), with no auxiliary-byte extent. Multicast/source initialization is conditional on the prestate extent guard.

Report caches each record size before calling Group; its loop increments by the cached size. Bound263168 per record and16-bit record count fit x86_64 size_t, not a portable32-bit theorem. Four configured host sources do not constrain externally advertised16-bit counts.

The private formatter removes exactly two public C/H clauses referring to &ipAddr; all other clauses, its original local separation assertion, static16-byte buffer and real sprintf remain. Both worker14/34 schedules retain20 gaps. GetParamName30/32 and decoder7/11 remain open; no formatted-string, initialized-value, logger or alias bridge was introduced. Actual noRTOS empty bodies and swap16 have separate fresh checks.

|Finite context|Selected properties (including Dead/conditional)|From statuses|
|---|---|---|
|evidence/combined-short|{'Valid': 56, 'Dead': 262}|{}|
|evidence/eva-proofGroupRejectedSources|{'Valid': 65, 'Dead': 253}|{'Valid': 2}|
|evidence/eva-proofOneRecord|{'Valid': 159, 'Dead': 170, 'Unknown': 1}|{'Valid': 2}|
|evidence/eva-proofReportHeader|{'Valid': 50, 'Dead': 263}|{'Valid': 1}|
|evidence/eva-proofShort|{'Valid': 48, 'Dead': 262}|{}|
|followup/combined-short|{'Valid': 19, 'Dead': 121}|{}|
|followup/eva-short|{'Valid': 15, 'Dead': 121}|{}|
|followup/ordinary-dispatch-rejected|{'Valid': 41, 'Dead': 96, 'Invalid or unreachable': 2}|{'Valid': 1}|

All modular/combined contexts remain separate from independent targets and ordinary callers. Initial ordinary Message WP times out. The worker actual malloc→Message→Report length8 challenge retains malloc NULL return and rejects short_input at the reached Report call; it does not establish a general public-caller theorem.

Worker controls: 13 effective intended precondition rejections and 0 unresolved, individually listed in result. Both candidate2 false-post controls parse, export nonempty schedules with false obligations unproved, and reach Eva rejection. Initial false controls are separate. Both ordinary false-separation schedules retain their false assertion unproved. Candidate precondition rejection is about the stated domain, not automatically an actual storage defect.

Native original and candidate1 each execute148 explicit primary fixture calls:64 short,12 partial,9 type,54 source extent,8 Report and1 actual /dev/full stdio-error case. Six additional nested Report→Group calls per variant are separate. Each also checks4 lookup cases,2 formatter calls and2 reachable false-post aborts. Total296 explicit calls,12 nested calls and4 aborts. All logging uses real fprintf/sprintf and actual noRTOS bodies; no interposition or no-op/successful logger. Candidate2 has exact annotation/token audit only, no native run.

Native partial fields, zero-count SIZE_MAX, malformed prefix, source/aux extent and static-buffer overwrites are finite constructed GCC/ABI observations under UBSan. They are not universal provenance/alias/logger proofs. Eight definitions are selected/linkable, not universal execution; decoder is selected without an explicit decoder fixture. Units retain one actual declaration/global prefix per original TU and actual function-local formatter buffer.

Whole-TU common.c strict builds retain size_t/PRIuSIZE="u" format failures; actual Receive/Send are not selected or executed. Selected definitions compile strictly without exceptions. Full original/candidate1 preprocessing is byte-identical and independently token-identical; exact hashes and raw files remain sealed.

DEBUG5 enabled bodies and actual trace macro are checked. DEBUG0 absence is diagnostic only. Typed models, unsupported checks and every raw warning remain qualified. No executable/model/policy change, provider substitution, initialization bridge or cryptographic analysis.

Initial coordinator44d451 asset verification preceded fixed primary/evidence/native runs. Final80484→67002f verification preceded the sole mapped candidate2 follow-up. Every capture closed unchanged. No additional refinement or native/proof retry.

Read-only validation enforces successful nonempty schedules, strict boolean passed iff Valid, unique(goal,behavior), exact four-field identities, commands and all seven literal CSV fields with multiplicity. There is no partition union or synthetic report. Only known generated builtin-directory fields for four named functions receive narrow semantic normalization; raw rows/hashes remain intact. Fresh solver/status variance is reported separately from identity.

All751 installed shares,27856 native system/compiler headers, source/config/argv and six executables are frozen per substantive phase; not a full OS/runtime image. Previous3928-file DebugMessageQuery seal rehashed unchanged.31 policy and15 feature tests pass.

Portable replay from snapshot/CycloneTCP: use TASK/full_share_freeze.py around TASK/baseline.py, then TASK/run_frozen.py --baseline BASE --out OUT -- python3 TASK/DRIVER --run BASE --out OUT. Fixed drivers are candidate-1/replay.py, candidate-1/evidence.py, candidate-2/replay.py, candidate-1/native_replay.py. The read-only TASK/replay_validator.py accepts explicit --baseline/--primary/--evidence/--followup/--native/--reference paths and has no central queue/history/test dependencies.

Exact source/header/private contracts, annotation patches against captured dirty baseline, resolved command/config/model hashes, raw CSV and From/Dead statuses, native frames, all limitations and replay paths are in result-debug-report-group.json and sealed assets. No next target started; await verified lease.

| Schedule | Coordinator result | Runtime checks Valid/total |
|---|---:|---:|
| primary/igmpDecodeFloatingPointValue | 7/11 | 4/6 |
| primary/igmpDumpGroupRecord | 47/68 | 8/20 |
| primary/igmpDumpMessageMembershipReportV3 | No JSON; announced 85 | Unavailable |
| primary/igmpGetParamName | 30/32 | 11/11 |
| primary/ipv4AddrToString | 14/34 | 8/26 |
| primary/osResumeAllTasks | 1/1 | 0/0 |
| primary/osSuspendAllTasks | 1/1 | 0/0 |
| primary/swapInt16 | 2/2 | 0/0 |
| followup/combined-short | No JSON; announced  | Unavailable |
| followup/false-igmpDumpGroupRecord | No JSON; announced  | Unavailable |
| followup/false-igmpDumpMessageMembershipReportV3 | 4/5 | 0/0 |
| followup/igmpDumpGroupRecord | 66/66 | 20/20 |
| followup/igmpDumpMessageMembershipReportV3 | 75/75 | 27/27 |
| followup/ipv4AddrToString | 14/34 | 8/26 |
| followup/modular-proofFalseSeparation | 0/1 | 0/0 |
| followup/modular-proofShort | 8/8 | 0/0 |
| evidence/combined-short | 13/13 | 0/0 |
| evidence/false-igmpDumpGroupRecord | 0/3 | 0/0 |
| evidence/false-igmpDumpMessageMembershipReportV3 | 0/5 | 0/0 |
| evidence/modular-proofGroupRejectedSources | 8/10 | 0/0 |
| evidence/modular-proofOneRecord | 10/22 | 7/10 |
| evidence/modular-proofReportHeader | 7/9 | 0/0 |
| evidence/modular-proofShort | 30/30 | 0/0 |
| evidence/ordinary-false-separation | 0/1 | 0/0 |
| evidence/ordinary-igmpDumpMessage | No JSON; announced 92 | Unavailable |

Initial general logging diagnostics and short-only schedules remain distinct. Fresh Report false-post WP/Eva completed with named rejection. Fresh Group false-post WP/Eva, combined-short and actual dispatcher challenge timed out without exports; worker successes are not transferred. No general logger/alias/helper/caller closure or partition union is claimed.

Goal outcome differences: {}

Stage status differences: {"followup/combined-short": {"coordinator": {"exit": "wall_timeout"}, "worker": {"exit": 0}}, "followup/eva-false-igmpDumpGroupRecord": {"coordinator": {"exit": "wall_timeout"}, "worker": {"exit": 0}}, "followup/false-igmpDumpGroupRecord": {"coordinator": {"exit": "wall_timeout"}, "worker": {"exit": 0}}, "followup/ordinary-dispatch-rejected": {"coordinator": {"exit": "wall_timeout"}, "worker": {"exit": 0}}}

Warning differences: {"followup/combined-short": {"coordinator": {"Cast with incompatible pointers types": 0, "Degenerated": 0, "Unknown callee": 0, "\\aligned not supported": 0, "\\valid_function not supported": 0, "might be unsound": 0, "unbound variable in of_term": 0, "valid_function not yet implemented": 0}, "worker": {"Cast with incompatible pointers types": 1, "Degenerated": 0, "Unknown callee": 0, "\\aligned not supported": 0, "\\valid_function not supported": 0, "might be unsound": 0, "unbound variable in of_term": 0, "valid_function not yet implemented": 0}}, "followup/false-igmpDumpGroupRecord": {"coordinator": {"Cast with incompatible pointers types": 0, "Degenerated": 0, "Unknown callee": 0, "\\aligned not supported": 0, "\\valid_function not supported": 0, "might be unsound": 0, "unbound variable in of_term": 0, "valid_function not yet implemented": 0}, "worker": {"Cast with incompatible pointers types": 0, "Degenerated": 0, "Unknown callee": 0, "\\aligned not supported": 1, "\\valid_function not supported": 1, "might be unsound": 0, "unbound variable in of_term": 0, "valid_function not yet implemented": 0}}}
