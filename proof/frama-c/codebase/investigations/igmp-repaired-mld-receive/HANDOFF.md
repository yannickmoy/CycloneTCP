# MLD receive/report on repaired snapshot

Local worker investigation; reviewed/accepted/certified=false. No production executable/model changes.

Fresh independent Report23/43 and Message39/44; Find32/51, GetLength24/24, At43/59, actual common mldProcessMessage21/46. Fresh source-reject Query351/351 and V2 Query983/983 are restricted pruned schedules, not general Query closure.

Domains:
- profile: Actual IPv6/MLD enabled,8 group slots/4 source slots/noRTOS; MLD_TRACE_LEVEL undefined, actual trace/dump macros disabled. Ipv6Addr16, legacy message24, V2 Query header28; no feature/provider changes.
- Report early: Read initialized compatibilityMode first. Mode>V1 admits NULL message and unused pseudoHeader/length. At mode<=V1 only multicastAddr.b[0] is required before nonmulticast return; remaining message/context fields unused. Readonly unchanged inputs admitted.
- Report scan: Multicast candidate requires readable containing context and the exact first-stop Find prefix domain. Every reached state initialized; only reached active row addresses and actual comparison input16 bytes initialized. First matched prefix admits unconstrained suffix state/address storage; no-match covers all8 reached states. Only selected DELAYING row state and flag writable. First matching non-DELAYING row prevents later duplicates from changing. Flag input, timers, source counts/addresses, context interface and netContext need not be initialized unless otherwise reached.
- Report selectors and frames: Selected-row/update/frame guards use Pre to avoid live alias rereads changing the selector. No blanket separation. Updated behavior conservatively assigns all8 state/flag locations; posts preserve only relevant preinitialized fields. Untaken location-set well-definedness and byte/union casts remain model-qualified. No whole object/padding initialization or portable effective-type/provenance theorem.
- Message: Initialized type always required even length0. Unknown types avoid context/pseudo. Query length exactly24 or>=28 dispatches; gap lengths avoid Query inputs. ReportV1 dispatch ignores length and inherits Report scope. Query accepted length requires non-link-local source; b0 always, b1 only when b0==FE. All later accepted link-local Query classes excluded, including otherwise harmless later early returns.
- fresh helpers: Actual Find prefix specification freshly checked, not inherited from historical IGMP/MLD evidence. Query and QueryV2 source-reject contracts freshly checked on actual bodies with no context/message reads. Their large schedules include pruned branches, not general Query behavior. GetLength/At and ordinary common mldProcessMessage original bodies/contracts independently diagnosed. No successful provider or initialization bridge.
- ordinary boundaries: Common caller computes unsigned total-offset, then minimum length, At, logging macros, TTL, Query routerAlert and actual node dispatch. Wrapped empty offsets tested natively are source-body observations with original At requirement gaps; no automatic caller closure. Accepted source-link-local timers/RNG/state/source-list/backend paths remain outside primary dispatch domain.
- native: Per view1059 direct primary calls:768 full initialized Report frames,18 partial/readonly Report cases,2 captured-GCC-ABI overlay Report cases,271 dispatch cases. Plus33 direct actual scoped helpers,8 constructed common/buffer calls and16 expected aborts (8 direct excluded services,2 reached link-local Query boundaries,5 false posts,1 false self-separation). Nine selected function definitions plus exact IPv6 constant prefix is linkage selection, not universal execution coverage. Full initialized byte frames separate from partial-field observations. Nested helpers not dynamically counted.

Exact schedules:
- primary/mldNodeFindGroup: 32/51, RTE 9/13
- primary/mldNodeProcessListenerQuery: 351/351, RTE 161/161
- primary/mldNodeProcessListenerQueryV2: 983/983, RTE 491/491
- primary/mldNodeProcessListenerReport: 23/43, RTE 7/13
- primary/mldNodeProcessMessage: 39/44, RTE 4/4
- primary/mldProcessMessage: 21/46, RTE 7/16
- primary/netBufferAt: 43/59, RTE 15/21
- primary/netBufferGetLength: 24/24, RTE 9/9
- evidence/combined-proofDispatchReport: 22/27, RTE 0/0
- evidence/combined-proofFirst: 11/25, RTE 0/0
- evidence/false-mldNodeFindGroup: 0/2, RTE 0/0
- evidence/false-mldNodeProcessListenerQuery: 5/7, RTE 0/0
- evidence/false-mldNodeProcessListenerQueryV2: 25/27, RTE 0/0
- evidence/false-mldNodeProcessListenerReport: 0/5, RTE 0/0
- evidence/false-mldNodeProcessMessage: 0/5, RTE 0/0
- evidence/false-separation-wp: 9/12, RTE 0/0
- evidence/modular-proofDispatchReport: 23/27, RTE 0/0
- evidence/modular-proofDuplicate: 23/26, RTE 0/0
- evidence/modular-proofEmpty: 9/12, RTE 0/0
- evidence/modular-proofFirst: 17/21, RTE 0/0
- evidence/modular-proofInvalid: 11/13, RTE 0/0
- evidence/modular-proofModern: 4/9, RTE 0/0
- evidence/modular-proofQueryGap: 15/15, RTE 0/0
- evidence/modular-proofQueryLegacy: 17/17, RTE 0/0
- evidence/modular-proofQueryV2: 19/19, RTE 0/0
- evidence/modular-proofUnknown: 15/15, RTE 0/0

Controls: 8 effective source-bound Eva records, 6 named false WP rejection records, 10 ineffective records. Exact alarm/source/return-state bindings preserved.

Native each view:1059 direct primary,33 scoped helper and8 common caller observations;16 expected aborts. Overlay2 cases are captured-ABI only. No dynamically counted nested helper calls.

Limitations:
- Report/Message and original Find/At/common caller retain open functional, frame, initialization, pointer/model and helper cuts. Complete nonempty report means accounting complete, not every goal Valid or full API certification.
- Actual memcmp logic/union-to-byte pointer casts produce installed Why3 unbound-variable failures. Those are preserved model diagnostics, not solved by assumed predicates, a byte bridge, different memory model or native tests.
- Source-reject Query helper schedules351/351 and983/983 contain pruned obligations and apply only before context/message reads. They prove no timer/random/source-list/network behavior. RNG is not investigated for any cryptographic objective.
- Saved-Eva combined targets, independent targets/helpers, modular finite callers and From rows remain separate; no aggregate portfolio or denominator union. Missing schedules and failed/pruned controls are not proof.
- False-post native/Eva witnesses may exercise early returns; they do not establish satisfiability/consistency of the stronger active typed-predicate domain. Missing-requirement controls can reject a narrower candidate without showing an original C defect.
- Eight excluded Query services abort, each directly checked, with two real accepted-query paths reaching abort. No replacement success/callback/logger/provider. Actual libc memcmp used.
- Native overlay cases cast message pointers into context fields: captured GCC/ABI observations, not portable effective-type/provenance or separation theorems. ASan+UBSan finite checks do not prove general initialization or padding safety.
- Native lengths can exceed backing on source-rejected Query paths because untouched message tails are not read; these are unused-input cases, not valid network-packet claims. Constructed common-call frames are finite, not general public/network reachability.
- Whole-TU original FindSrcAddr signed/unsigned warning retained. Selected units use only unused-parameter warning exception for actual unused legacy arguments; no executable repair.
- Full source/sibling/share/native-header/config/resolved-tool/runner captures are not a complete OS/shared-library image. All seven CSV fields and multiplicities preserved; narrow generated-directory normalization separate from genuine solver/status variance.

No substantive refinement. Original15s baseline diagnostic;35 positive/false source/profile/dependency parses. Candidate2 only added finite fixtures. Setup2 preserved12 strict/dependency successes and parser failure (two assertion clauses in one comment); candidate3 splits those two comments, with17 fresh diagnostics. All primary source/contracts/helpers/profile bytes unchanged. Historical Find prefix specification was copied explicitly but independently scheduled freshly, with current open model/initialization/memory/termination cuts. Public private C/H contracts match for all5 new contracts. Query source-reject domains exclude accepted link-local paths. Conservative Report/Message state/flag frames and prestate selectors remain model-qualified.

Policy31+feature15 tests passed under contemporaneous capture.
candidate1/replay.py for independent primary; candidate3/evidence.py and candidate3/native_replay.py for corrected fixtures --run fresh-baseline/run --out fresh-phase, wrapped by full_share_freeze.py with generated config/Why3/WP/native templates and actual runner source. Read-only replay_validator.py accepts explicit --run/--primary/--evidence/--native/--out and optional --expect. Exact schedule/argv/CSV keys enforced, genuine solver/status/missing-report variance recorded separately.
