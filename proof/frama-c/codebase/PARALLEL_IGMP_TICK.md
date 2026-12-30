# Parallel IGMP router and snooping tick investigation

The coordinator replayed all final partitions of `igmpRouterTick` and `igmpSnoopingTick` afresh. These private, configuration-specific candidates remain reviewed=false, accepted=false and certified=false. Exact coordinator counts follow below; remaining target, timer, caller and model obligations prevent complete certificates.

The router scope covers one no-send tick, including actual state transitions and active group processing. An invalid state resets to INIT, which may fall outside the next call's scope. A NON_QUERIER-to-QUERIER transition needs a stopped general timer for the next scoped call. The snooping scope bounds the port count at 32 and excludes optional hardware hooks with explicit NULL requirements, while retaining actual expiry, FDB updates and group deletion. Neither scope supplies a fabricated successful backend. Callers assume these scoped contracts; bounded Eva and native fixtures do not establish application integration or unrestricted network behavior.

Worker evidence reported 989/1040 modular profile-goal instances, including 300/314 runtime checks: router 47/53, snooping 382/425, and their separately checked helpers. Clock and timer obligations occur once in each profile, so this is a count of profile instances, not unique global theorems. Exact nonoverlapping raw goal/behavior unions were checked for the partitioned bodies. Qed inventories are coverage references only. The worker's final snooping result combined candidate4 reports with corrected candidate5 requirement partitions; original input manifests, commands and freezes remain preserved. The fresh coordinator run executes every final partition and borrows no historical success.

The modular timer has a remaining obligation. A separate actual-clock-inline timer schedule is recorded independently and never added to the modular union. The audit checks the consumed Common clock declaration/definition, omission of the private clock contract, the actual volatile load, and absence of residual assumed statement contracts or initialization bridges. `-wp-no-filter-init` retains a mixed initialization/state predicate otherwise removed by the default filter; printed goals and a source-bound argument comparison document this distinction.

False postconditions, omitted requirements, an omitted running initialization condition and ordinary/self-separation controls remain explicit. Dead and unresolved Eva rows are preserved. No combined Eva/WP certificate is asserted. Packed/union, function-pointer, alignment and other emitted model limitations remain in the raw warning audit; Bytes and installed model changes are not used.

Each original/candidate native router build runs 11,523 active ticks, two stopped ticks and 501 timer cases. Each snooping build runs 49,152 active ticks, two stopped ticks and 501 timer cases. The 28 abort controls exercise excluded query, route and FDB backends. Four trace-profile rejection checks retain the measured configuration. Actual Init with 33 ports followed by Tick produces four UBSan shift-by-32 observations across the original/candidate group and router paths; these extend the already documented port-mask boundary and do not establish external reachability. Native target/helper definitions are checked against full preprocessing; the snooping preprocessing difference is indentation only. Selected router builds use strict warnings. Selected snooping builds permit only the retained unused `netDefaultContext` warning; whole translation-unit warning qualifications remain explicit.

Source/header, baseline command, generated configuration, task assets and all 751 installed Frama-C/Why3 share files are checked. Captured project C/H comparisons retain the unrelated historical HostInit annotation difference separately from the consumed tick views. The corrected baseline replay note is sealed separately and does not rewrite the original worker handoff. This provenance is not a full operating-system or dynamic-library snapshot.

Historical monolithic/requirement timeouts, an empty no-prover report, an invariant-selector collision and rejected aggregate, and native preprocessing/build corrections remain diagnostics. They do not contribute to fresh proof counts. All 31 policy and 15 feature tests pass after import. Production C/H are unchanged.

See the [worker handoff](parallel-igmp-tick/WORKER_HANDOFF.md), [replay correction](parallel-igmp-tick/HANDOFF_ROUTER_SNOOPING_TICK_REPLAY_NOTE.md), [coordinator audit](parallel-igmp-tick/coordinator-review.json) and [machine record](parallel-igmp-tick-results.json). Replay prepared `replay.py`, `controls.py` and both `native_replay.py --kind` profiles from an isolated CycloneTCP root, using a fresh baseline, fresh output directories, `run_frozen.py` and `model_freeze_all.py`. The coordinator validator explicitly distinguishes fresh reports from historical composite evidence. Keep one Frama-C process and prover job per workspace.

The final replay driver splits the router group-state-machine requirement category into 12 named and 22 unnamed obligations. Their exact disjoint `(goal, behavior)` union equals the worker’s one 34-goal report, with identical source/profile and underlying command options. This is an explicitly audited partition-layout change, not identical historical invocations. The initial reviewer path assumption and its correction are preserved.

Fresh coordinator counts:

| Profile / body | Valid / total | Runtime checks Valid / total |
|---|---:|---:|
| router: osGetSystemTime | 2/2 | 1/1 |
| router: netTimerExpired | 31/32 | 9/10 |
| router: igmpRouterDeleteGroup | 22/22 | 13/13 |
| router: igmpRouterFsm | 100/100 | 20/20 |
| router: igmpRouterGroupFsm | 137/137 | 23/23 |
| router: igmpRouterTick | 47/53 | 9/11 |
| router: Conditional caller | 23/25 | 0/0 |
| router: Separate actual-clock timer | 30/30 | 11/11 |
| snooping: osGetSystemTime | 2/2 | 1/1 |
| snooping: netTimerExpired | 31/32 | 9/10 |
| snooping: igmpSnoopingGetRouterPorts | 31/31 | 16/16 |
| snooping: igmpSnoopingUpdateStaticFdbEntry | 151/151 | 85/85 |
| snooping: igmpSnoopingDeleteGroup | 25/25 | 3/3 |
| snooping: igmpSnoopingSetUnknownMcastFwdPorts | 28/28 | 23/23 |
| snooping: igmpSnoopingTick | 382/425 | 88/98 |
| snooping: Conditional caller | 50/51 | 1/1 |
| snooping: Separate actual-clock timer | 30/30 | 11/11 |

Modular profile instances: 989/1040, runtime checks 300/314.

Fresh goal outcome differences from the corresponding worker reports: {}

Property-row and warning differences are retained in the machine audit. No outcome is silently replaced by an older success.
