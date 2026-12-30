# Parallel IGMP router and group state machines

The coordinator replayed `igmpRouterFsm` and `igmpRouterGroupFsm` with exact private C/H contracts and real unpartitioned schedules. Both remain reviewed=false, accepted=false and certified=false. Exact fresh outcomes follow below. The worker's primary scopes discharged124/124 and186/186 goals, including20/20 and23/23 runtime checks.

The router scope excludes INIT and general-query transmission. QUERIER requires a stopped general timer; NON_QUERIER reads its guarded other-querier timer. Unsupported states reset to INIT without timer reads. State write permission is conditional, retaining const storage for stopped states. The actual volatile clock is read even for stopped timers. NON_QUERIER expiry changes state without initializing the general timer. Second-call native controls show both unsupported-state reset and promotion can reach query sends next time: these are induction/domain boundaries, not runtime-defect claims.

The group scope reads only reached fields. CHECKING with positive count allows UINT_MAX and requires a stopped retransmit flag, leaving context and other timers unused. V1 membership expiry can leave the V1 timer untouched when expiry is guaranteed by running!=0 and interval0. Potential deletion requires initialized NULL callback; other paths can accept NULL context. Only potentially written state needs writable storage. There is no blanket context/group separation or promise to preserve overlapping context fields. Actual RouterTick requires separation for future traversal and retains loop/frame/initialization gaps.

Actual Delete closes22 goals and modular clock2. Modular Timer remains31/32 with returned-local initialization open; separate actual-clock inline closes30/30 under a different goal set. The audit checks the original clock C/H have no attached contract, the inline provider omits exactly the modular clock declaration contract, and the final parsed timer retains an actual volatile load with only RTE assertions. No assumed initialization bridge remains. These results are kept separate from modular helper closure.

The worker actual RouterTick caller was42/52; ordinary modular Fsm26/26, Group34/36, Tick10/12 and partial15/17. Group/Tick call requirements and two partial negative initialization assertions remain open. Actual-body Eva callers complete with top-level requirements Valid; Tick retains one Unknown frame. No primary finite From clauses were proposed; helper From clauses are contextual evidence. The accounting supplement distinguishes uniform audit selection from early narrative selection: Fsm75Valid/110Dead and Group123Valid/84Dead include unreached Tick10Valid/23Dead each. These extra rows are not newly executed coverage. Tick151Valid/1Unknown/50Dead and Partial111Valid/93Dead retain their exact function sets.

Fresh coordinator replay preserves both complete primary scopes and all other schedules except RouterTick:43/52 rather than42/52, with pending_inputs loop-invariant establishment newly Valid. Stage statuses and warning counts match. Raw property differences in29 reports are348 pairs of unrelated autoIpChangeState imported Considered-valid rows differing only in generated temporary directory labels; the other six fields match exactly. A separate hash-bound audit preserves these raw differences and makes no temporary-header byte-identity claim.

Typed adds printed separation hypotheses between context/group/timer blocks and systemTicks. Unsupported alignment/function-pointer checks and excluded-send missing-effect warnings remain. General sends, non-NULL callbacks, other feature/trace/RTOS layouts and arbitrary object representations remain unproved. Sixteen requirement controls reject the intended inputs. False-post controls contain successful split subgoals but leave reachable obligations open; ordinary false self-separation remains unproved. The one-flag initialization-filter comparison is printed generation evidence only.

Each original/candidate native executable uses seven definitions copied verbatim from full preprocessing: both state machines, Tick, Delete, TimerExpired, StartTimer and the actual no-RTOS clock. Full preprocessing bytes and tokens match. Each executes11,523 mixed Tick/full-byte-frame fixtures,501 timer fixtures,10 guarded partial primary calls,6 const cases and2 stopped Tick cases. Eighteen direct/reached sentinels abort; no callback/send success is assumed. Native clocks are stable fixture values, and finite checks do not replace formal timing/initialization coverage.

All four coordinator phases preserve source/header/config/script/tool hashes and all751 installed share files. Captured router C/H match the coordinator; the historical HostInit annotation difference is in an unconsumed TU. The early audit extractor failure and immutable accounting supplement are retained. The31 policy and15 feature tests pass after import; production C/H stay unchanged.

See the [worker handoff](parallel-igmp-router-fsm/WORKER_HANDOFF.md), [accounting clarification](parallel-igmp-router-fsm/HANDOFF_ROUTER_FSM_ACCOUNTING.md), [coordinator audit](parallel-igmp-router-fsm/coordinator-review.json) and [machine record](parallel-igmp-router-fsm-results.json). Replay `replay.py`, `evidence.py`, `native_replay.py` and `diagnostic.py` in separate fresh outputs under `run_frozen.py` and `model_freeze_all.py`, then use the supplied run map and validators. Substantive limits remain unchanged.

| Schedule | Coordinator result | Runtime checks Valid/total |
|---|---:|---:|
| candidate/igmpRouterDeleteGroup | 22/22 | 13/13 |
| candidate/igmpRouterFsm | 124/124 | 20/20 |
| candidate/igmpRouterGroupFsm | 186/186 | 23/23 |
| candidate/igmpRouterTick | 43/52 | 9/11 |
| candidate/netTimerExpired | 31/32 | 9/10 |
| candidate/osGetSystemTime | 2/2 | 1/1 |
| evidence/false-igmpRouterFsm | 3/7 | 0/0 |
| evidence/false-igmpRouterGroupFsm | 1/11 | 0/0 |
| evidence/proofFsmCaller | 26/26 | 0/0 |
| evidence/proofGroupCaller | 34/36 | 0/0 |
| evidence/proofPartial | 15/17 | 0/0 |
| evidence/proofSeparation | 10/11 | 0/0 |
| evidence/proofTickCaller | 10/12 | 0/0 |
| evidence/timer-inline | 30/30 | 11/11 |

Primary scopes are unpartitioned; modular timer and actual-clock inline results remain separate. No whole API or caller closure is claimed.

Goal outcome differences: {"candidate/igmpRouterTick": [{"behavior": null, "coordinator_passed": true, "goal": "typed_igmpRouterTick_loop_invariant_pending_inputs_established", "worker_passed": false}]}

Stage status differences: {}

Warning differences: {}
