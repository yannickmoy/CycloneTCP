# Parallel IGMP router message dispatch and membership query

Reviewed: false. Production/model changes: none. Primary targets are igmpRouterProcessMessage and igmpRouterProcessMembershipQuery. Neither general API is certified.

| Worker evidence | Historical outcome | Qualification |
| --- | --- | --- |
| Partial dispatcher |68/72; RTE8/8| Four frame gaps; conditional on unclosed Query |
| Query monolithic portfolio |1207 announced, wall100 timeout| No JSON |
| Real unfiltered Query inventory |Qed829/1207| Actual JSON with goal/behavior/property identities |
| Complete Query partition subset |398/411; RTE273/286| Six disjoint categories; only411/1207 covered |
| Query frame / post partitions |650 /146 announced, wall100 timeouts| Neither has JSON; no complete portfolio union |
| Query helper requirements / structure |90/90;35/35| Does not erase RTE/frame/post gaps |
| Find / invalid Report / early Leave |68/68;112/112;101/101| Fresh actual bodies, explicitly narrow helper scopes |
| Clock / endian / modular timer |2/2;2/2;15/16| Timer start-time initialization remains open modularly |
| Actual-clock inline timer |13/13| Separate actual volatile body; no assumed initialization bridge |
| Ordinary Query caller |124 announced, wall100 timeout| No JSON; Typed union warning retained |
| Dispatcher / partial callers |90/92;103/120| Conditional caller cuts retained |
| Separation / dispatcher false post |25/26;0/5| Deliberate false goals remain unproved |

ProcessMessage reads initialized message.type even for length0. Unknown types can avoid context/pseudoHeader and all other message fields. This dispatcher candidate is partial: it admits the full new Query candidate, invalid-group Reports, and Leaves returning before multicast lookup. The fresh Report112/112 and Leave101/101 results are helper subscopes; they do not replace the preceding Report175/197 and Leave99/101 primary records.

Query ignores length, message.type, pseudoHeader.destAddr, context.version and callbacks. It always reads groupAddr, but invalid nonzero nonmulticast can return before context/pseudoHeader. Accepted groups first copy context.interface, then read maxRespTime, then source address. Source0 skips interface dereference but still requires the preceding pointer copy. Nonzero source reads only the first interface IPv4 address and compares actual network byte order. No address-state/subnet test is invented. Initialized interface alone has not proved its NULL-or-object-pointer RTE guard; native fixtures use live or NULL pointers.

A lower source starts the real router timer and writes NON_QUERIER before the message group and table/state are read again. Write paths therefore declare ordinary context/message/pseudoHeader/clock separation, and specific write paths also separate the dynamic table. This is not an arbitrary-alias theorem. Table states and active addresses must be initialized; empty/no-match can avoid context.state. Election may initialize state before lookup, so the prior state need not be initialized on that path. Only an applicable first MEMBERS_PRESENT group needs writable extent; it gets count0, the response-derived membership timer and CHECKING_MEMBERSHIP. Other states retain the original empty branch. Each timer samples volatile time separately.

The strong Query candidate retains five behavior frames and election/membership posts. One bounded follow-up obtained the real1207-goal Qed inventory, then attempted eight portfolio categories under unchanged limits. Requirements90/90, initialization146/156, memory107/108, pointer16/18, arithmetic4/4 and structure35/35 form an exact disjoint411-entry subset. Frame650 and post146 lack JSON. Qed results are not substituted into those missing portfolios, and no synthetic prover report is created.

The13 remaining RTE subgoals concern initialized(group), initialized(context.state) after lookup, valid(&group->lastMemberQueryCount), and the interface-copy NULL/object-pointer guard. Successful subgoals and helper proofs do not imply primary closure. Actual StartTimer is15/16 modularly; independently inlining the original uncontracted clock proves the same timer contract13/13. The audit checks consumed clock C/H/private declaration, actual volatile load and only RTE assertions in the inlined body.

Actual-body Eva selects both primaries, the documented helpers and each entry: Query181Valid/1Unknown/142Dead; dispatcher214Valid/120Dead; partial264Valid/153Dead. Query membership remains Unknown. From6/6,5/5,2/2 applies to the actual selected helper clauses; no finite primary From theorem is silently filled in. The ordinary Query caller's NetInterface aggregate initializer triggers a Typed union warning, and its124-goal run has no JSON. Dead/contextual statuses are not general proof certificates.

All13 intended precondition controls reject their reached missing field/context/interface/table/state or excluded dispatcher domain. Query false-post WP73 times out without JSON, but actual-body Eva rejects the false post on a reachable invalid-group return. Dispatcher false-post WP0/5 and actual-body Eva rejection are effective. The ordinary self-separation control is the only failed goal in25/26.

Native GCC/UBSan checks execute nine verbatim original/candidate definitions from full native preprocessing: dispatcher, Query/Report/Leave, Find/Create, StartTimer, clock and endian swap. Full preprocessing is byte-identical and string/comment-aware-token-identical; exact hashes and strict builds are retained. Each variant passes147456 full Query frames(73728 direct and73728 through dispatcher),16 partial-field cases,2 static-readonly cases and4 additional dispatch cases. Source comparison cases include host-byte-order reversal traps. Complete initialized context/group/message/pseudoHeader/interface frames match expected writes; partial cases are separate bounded observations, not whole-object/padding initialization proofs.

Query itself calls no send/backend. Active Report controls execute actual Create then abort in the add callback. Active Leave controls abort at the explicitly excluded GroupSpecificQuery boundary. Twelve direct/reached abort controls across both variants never return success. No allocation, send success or Host continuation is claimed in this batch.

Every substantive phase captures all751 installed-share files(including158drv and30gen), source/header/config/runner/tool inputs, generated net_config.h, Why3 config and actual commands before/after. Prior625-file Report/Leave seal remains unchanged, including the earlier recovered-unused-control qualification. Typed unsupported alignment/function-pointer checks and all warnings remain visible. Private annotation-only C/H patch is against the captured dirty baseline and is not installed globally.31 policy and15 feature tests pass.

A separate read-only replay validator accepts explicit fresh phase paths, enforces normalized argv and exact goal/behavior/property/function identities, retains incomplete partitions, classifies native/From/control results and reports genuine verdict variance. It writes only stdout and performs no queue/history/test/seal action. Full installed/source freezes and historical checks remain in audit.py. If a historical caller/control report is absent, any fresh completed report is explicitly marked as lacking historical key comparison. Reader controls use only disposable in-memory expectations and never alter raw reports.


Fresh coordinator schedules and any solver differences are appended below. The private candidates remain reviewed=false, accepted=false and certified=false; no production C/H change is applied. All31 policy and15 feature tests are required before recording. See [worker handoff](parallel-igmp-router-message/WORKER_HANDOFF.md), [coordinator audit](parallel-igmp-router-message/coordinator-review.json) and [machine record](parallel-igmp-router-message-results.json). The maintained run_coordinator.py captures four fresh phases; replay_validator.py takes explicit baseline/phase paths and a sealed reference. audit_coordinator.py additionally checks full inputs, seven-field properties, warnings, C/H contracts and actual clock inlining.

The fresh coordinator replay matches every goal verdict, stage status and warning classification. 34 complete property reports contain 408 paired differences solely in generated temporary directory labels for unrelated autoIpChangeState properties marked Considered valid. A separate audit binds the raw review hash and verifies that the other six fields match exactly. Raw seven-column differences remain preserved; these imported properties are not positive proof or From evidence.

| Schedule | Coordinator result | Runtime checks Valid/total |
|---|---:|---:|
| independent/igmpRouterFindGroup | 68/68 | 26/26 |
| independent/igmpRouterProcessLeaveGroup | 101/101 | 52/52 |
| independent/igmpRouterProcessMembershipQuery | No JSON; announced 1207 | Unavailable |
| independent/igmpRouterProcessMembershipReport | 112/112 | 57/57 |
| independent/igmpRouterProcessMessage | 68/72 | 8/8 |
| independent/netStartTimer | 15/16 | 3/3 |
| independent/osGetSystemTime | 2/2 | 1/1 |
| independent/swapInt32 | 2/2 | 0/0 |
| split/frames | No JSON; announced 650 | Unavailable |
| split/inventory | 829/1207 | 188/286 |
| split/posts | No JSON; announced 146 | Unavailable |
| split/requirements | 90/90 | 0/0 |
| split/rte-initialization | 146/156 | 146/156 |
| split/rte-mem_access | 107/108 | 107/108 |
| split/rte-pointer_value | 16/18 | 16/18 |
| split/rte-signed_overflow | 4/4 | 4/4 |
| split/structure | 35/35 | 0/0 |
| evidence/false-igmpRouterProcessMembershipQuery | No JSON; announced 73 | Unavailable |
| evidence/false-igmpRouterProcessMessage | 0/5 | 0/0 |
| evidence/proofDispatcherCaller | 90/92 | 1/1 |
| evidence/proofPartial | 103/120 | 0/0 |
| evidence/proofQueryCaller | No JSON; announced 124 | Unavailable |
| evidence/proofSeparation | 25/26 | 0/0 |
| evidence/timer-inline | 13/13 | 4/4 |

Query partition schedules are checked as an exact disjoint subset against a real diagnostic inventory; incomplete coverage remains explicit and inventory is not additional portfolio evidence. Partial dispatcher, modular timer and actual-clock inline remain separate. No whole API or caller closure is claimed.

Goal outcome differences: {}

Stage status differences: {}

Warning differences: {}
