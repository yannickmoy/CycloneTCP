# Parallel IGMP host legacy and V3 query investigation

Both targets remain reviewed=false, accepted=false and certified=false. Neither primary has a completed independent schedule. Initial legacy/V3 attempts announce 2,169/3,011 goals; the single guarded-frame follow-up announces 850/963. All four historical attempts time out at 100 seconds without JSON. Announcements are not inventories, and the separate attempts are not aggregated. Fresh coordinator outcomes appear below.

Legacy reads group address before context; nonmulticast and wrong-general-destination returns retain unused/NULL storage. Length and type are ignored. Accepted scope requires quiet compatibility and all matching active rows to be non-IDLE, with matching DELAYING timers stopped. It scans every matching duplicate. V3 reads compatibility before length, then guards address/destination and numeric source extent. Accepted scope uses raw code0/1, stopped timers and specific count0; general queries may advertise any16-bit source count because that branch reads no source payload. Codes0/1 scale to0/100 at tick200. Code2 also yields zero delay but is explicitly excluded. Accepted whole-context/header readability is conservative; only reached fields are initialized or writable, and already-consumed pseudoHeader storage is not blanket-separated. Source-list, running-timer, compatibility-change and general RNG paths remain outside the formal scope.

The sole frame refinement preserves exact requirement/post prefixes, actual bodies, loop annotations and corresponding From sources. Three behavior frames become guarded context ranges0..0 or0..-1; complete/disjoint obligations disappear. Six legacy and seven V3 guarded locations retain prestate selectors. Specific frames conservatively allow all group timer/count fields. Range/base/dependency well-definedness remains model-qualified, including unused pointers on early returns; this mapping is not a formal equivalence certificate. Initial views/providers are archived and the fresh initial driver explicitly uses them.

Historical helpers: MatchGroup18/18 RTE8; zero-branch GetRandomDelay13/13 RTE2; StartTimer15/16 RTE3; general RemainingTime33/34 RTE14/15; TimerRunning4/4 RTE2; clock2/2; endian2/2; Decode7/11 RTE4/6. A separate stopped RemainingTime diagnostic closes31/31 RTE15 under running==FALSE and initialized-clock requirements. Primary commands still consume the general33/34 specification; no initialization bridge or stable-clock theorem is substituted. C/H Match/Start/Remaining contracts agree. Primary, zero-delay and TimerRunning contracts remain private; actual helper bodies are supplied.

Legacy caller14/15 and separation1/2 remain partial. Three V3/early callers fail with Undefined array-size (uint32[]) and no JSON. Actual-body Eva selected Valid/Unknown/Dead counts are legacy127/4/218, general122/3/231, specific149/10/200, early152/0/251 and dispatch149/3/198. Selected From counts are12Valid,11Valid3Unknown,11Valid4Unknown,14Valid and17Valid3Unknown respectively. These are finite contexts, with no universal From closure. Twenty missing-requirement controls reject exactly their labels. False-post WP controls13/19 and39/49 retain six/ten reachable unproved branches; actual-body Eva rejects both false posts. Dead and Considered-valid rows are not independent success.

Each original/candidate native binary checks29,576 scoped legacy frames and4,096 scoped specific V3 frames. Separate native-only supplements include17,980 idle legacy and53,248 source/running V3 frames. Twenty-four general cases comprise16 scoped and8 code2-only cases; count65535 may use an actual12-byte header with a larger declared numeric extent because no sources are read. There are12 malformed,7 partial,256 decode,201 zero-delay and1 stopped-partial case per variant. Public prefix casts and alias observations are GCC/ABI-qualified, not portable effective-type/provenance or network-reachability theorems. Fifteen extracted actual definitions establish selection/linkage, not universal execution. UBSan only;12 total abort executions and2 total trace compile rejections across both variants. Backend sentinels abort, never provide success.

Full C and preprocessing tokens match. Raw preprocessing differs only by three leading indentation spaces on one HostMisc V3 inner-for line; raw hashes/diff and per-variant definition hashes remain visible. Exact declaration prefixes and extracted bodies are checked. The selected IPv4 source-list unit alone permits the actual sign-compare warning; other selected units and caller remain strict Werror. Whole-TU syntax separately qualifies sign-compare/incompatible-pointer-types. Failed packed-member oracle and strict FindSrcAddr builds remain archived, as do missing-provider preparation and reader bootstrap failures.

All40 historical complete CSV reports retain all seven fields and duplicate multiplicities. Fresh replay compares actual argv, phase-bound consumed source/header hashes, four-field exported goal identities and passed/verdict consistency. Every substantive phase captures751 installed share files and27,856 native compiler/system headers;18 native dependency units are checked. This is not a complete OS/toolchain image. Prior658-file Host receive evidence remains sealed. Unsupported model, flexible-array and solver warnings remain raw.

Exactly one historical narrative version is unavailable: native-2-full captured native-history.json SHA d955aeefe2debef685c685eabbdf821c8b42fde5ee7f85596f6652bfa1b94aaa, manifest5b7cb6d0319bd71d0ae900832bb12be1f5da1149ca287ba93c14e921921a764e; final narrative SHA63ea06477e4034c26d3c1b9208ff7ec1e6a57bbb83394353d72e347f40632b89. Its old bytes were extended without archiving and were not reconstructed. Actual drivers do not interpret it; the generic wrapper hashed it. Only this exact phase/path/hash exception is recognized. All semantic versions remain available; fresh captures bind the final narrative without repairing the historical gap. No complete historical-preservation claim is made.

No executable production or installed-model changes. Integration requires31 policy and15 feature tests. See the [worker handoff](parallel-igmp-host-query/WORKER_HANDOFF.md), [coordinator review](parallel-igmp-host-query/coordinator-review.json) and [machine record](parallel-igmp-host-query-results.json).

Fresh coordinator replay completed all four phases and127 command records. Exported goal outcomes, stage statuses and warning counts match the worker. All40 raw CSV reports were compared:456 row pairs differ only in generated builtin temporary directories, and10 initial-provider row pairs differ only in the explicitly archived provider directory. Every other field, including status and duplicate multiplicity, matches. Fourteen native dependency entries differ only in one generated configuration's absolute include path; the included configuration hash and all remaining bytes match. Both raw hashes and all raw CSV differences remain recorded. The original validator's failed path-sensitive attempt is preserved; only read-only comparison tooling was changed, with no proof or native rerun.

| Schedule | Coordinator result | Runtime checks Valid/total |
|---|---:|---:|
| independent/igmpDecodeFloatingPointValue | 7/11 | 4/6 |
| independent/igmpGetRandomDelay | 13/13 | 2/2 |
| independent/igmpHostMatchGroup | 18/18 | 8/8 |
| independent/igmpHostProcessMembershipQuery | No JSON; announced 2169 | Unavailable |
| independent/igmpHostProcessMembershipQueryV3 | No JSON; announced 3011 | Unavailable |
| independent/netGetRemainingTime | 33/34 | 14/15 |
| independent/netStartTimer | 15/16 | 3/3 |
| independent/netTimerRunning | 4/4 | 2/2 |
| independent/osGetSystemTime | 2/2 | 1/1 |
| independent/swapInt16 | 2/2 | 0/0 |
| followup/igmpHostProcessMembershipQuery | No JSON; announced 850 | Unavailable |
| followup/igmpHostProcessMembershipQueryV3 | No JSON; announced 963 | Unavailable |
| followup/stopped-RemainingTime | 31/31 | 15/15 |
| evidence/false-igmpHostProcessMembershipQuery | 13/19 | 0/0 |
| evidence/false-igmpHostProcessMembershipQueryV3 | 39/49 | 0/0 |
| evidence/proofEarly | No JSON; announced  | Unavailable |
| evidence/proofLegacy | 14/15 | 0/0 |
| evidence/proofSeparation | 1/2 | 0/0 |
| evidence/proofV3General | No JSON; announced  | Unavailable |
| evidence/proofV3Specific | No JSON; announced  | Unavailable |
| native/candidate-compatibility | No JSON; announced  | Unavailable |
| native/candidate-direct-igmpHostChangeCompatibilityMode | No JSON; announced  | Unavailable |
| native/candidate-direct-netGenerateRandRange | No JSON; announced  | Unavailable |
| native/candidate-false-legacy | No JSON; announced  | Unavailable |
| native/candidate-false-v3 | No JSON; announced  | Unavailable |
| native/candidate-random | No JSON; announced  | Unavailable |
| native/negative-trace-0 | No JSON; announced  | Unavailable |
| native/negative-trace-5 | No JSON; announced  | Unavailable |
| native/original-compatibility | No JSON; announced  | Unavailable |
| native/original-direct-igmpHostChangeCompatibilityMode | No JSON; announced  | Unavailable |
| native/original-direct-netGenerateRandRange | No JSON; announced  | Unavailable |
| native/original-false-legacy | No JSON; announced  | Unavailable |
| native/original-false-v3 | No JSON; announced  | Unavailable |
| native/original-random | No JSON; announced  | Unavailable |

Initial and guarded-frame schedules remain separate; both primaries lack exported reports. Stopped RemainingTime is distinct from the general helper consumed by the primaries. No complete inventory, partition union, whole API or caller closure is claimed.

Goal outcome differences: {}

Stage status differences: {}

Warning differences: {}
