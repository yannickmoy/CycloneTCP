# Repaired MLD Node/Common Tick investigation

Local unreviewed worker submission; reviewed/accepted/certified=false. No production executable/model changes.

Stopped/readable domain only. Initial independent Node and ordinary scheduler remain unresolved. Complete scoped Common and finite saved-context results do not close their helper/caller cuts.

Candidate scope:
- Node: Valid readable context storage, initialized interface pointer VALUE, initialized compatibility mode and all reached8states. Every INIT row excluded, even legitimate link-down INIT. No interface pointee reads in admitted domain; NULL interface value allowed. Reached older/general/statechange/group running fields initialized FALSE; inactive/unreached timers, all addresses/source lists/filter/counters/flags/netContext/padding may remain uninitialized. No separation or writability requirements.
- V1: Older timer stopped; all8states initialized notINIT. DELAYING group timer stopped. IDLE/NON_LISTENER timers unused. General/statechange timers entirely unused.
- V2other: Any mode !=V1 follows actual else branch. Older/general/statechange stopped, IDLE group timer stopped; DELAYING/NON_LISTENER timers unused. Captured enum representations outside named values are separate native ABI observations if used.
- Common: Requires readable containing NetInterface and mtQuiet on its embedded MldNodeContext; NULL interface is not admitted because actual member address formed. Exact C/privateprovider contract, original public mld_common.h fallback preserved due incomplete interface/context at include order. Context.interface need not equal enclosinginterface, can NULL because no pointee read.
- Clock: Every actual netTimerExpired call reads volatile systemTicks before running check, even stopped. Initialized global clock required. Actual noRTOS GetTime C/H have no contract; independent original general timer proofs and actualclockinline diagnostics separate. No clock constancy/resultinit bridge.
- Frame: Assigns nothing/termination/nonexit and selected mode/state preservation are candidate obligations. All original helper contracts and bodies unchanged; fresh helper schedules, no inherited closure.
- Excluded: INIT (including link-down/no-address benign calls), any reached running timer even if not yet expired, every send/compatibility/source-list/counter/flush path, writable arbitrary activeAPI, ordinary netTick context/configuration domain. Broader native no-send paths remain outside theorem.
- PublicCaller: Actual netTick loops configured interfaces and calls mldTick after tickcounter update; original netTick independently scheduled, no full scheduler/callback/network certificate.

Exact separate schedules:
- primary/actual-clock-netStartTimer: 13/13, RTE 4/4
- primary/actual-clock-netTimerExpired: 30/30, RTE 11/11
- primary/ipv6GetLinkLocalAddrState: 6/6, RTE 4/4
- primary/mldNodeTick: incomplete/missing export; announced [680]
- primary/mldTick: 16/16, RTE 1/1
- primary/netStartTimer: 11/14, RTE 2/3
- primary/netStopTimer: 4/4, RTE 1/1
- primary/netTick: incomplete/missing export; announced [1319]
- primary/netTimerExpired: 20/28, RTE 3/10
- evidence/combined-proofCommonLocal: 2/2, RTE 0/0
- evidence/combined-proofV1Partial: 150/150, RTE 0/0
- evidence/combined-proofV2Partial: 328/328, RTE 0/0
- evidence/false-mldNodeTick: 12/14, RTE 0/0
- evidence/false-mldTick: 0/1, RTE 0/0
- evidence/false-netTimerExpired: 0/3, RTE 0/0
- evidence/false-separation-wp: 0/1, RTE 0/0
- evidence/modular-proofCommonLocal: 6/11, RTE 3/4
- evidence/modular-proofReadonlyCommon: 4/6, RTE 0/0
- evidence/modular-proofReadonlyNode: 4/12, RTE 0/0
- evidence/modular-proofStoppedTimer: 8/8, RTE 0/0
- evidence/modular-proofV1Partial: 18/30, RTE 15/16
- evidence/modular-proofV2Partial: 18/30, RTE 15/16
- evidence/modular-proofZeroInterval: 7/7, RTE 0/0
- inline/combined-proofV1Partial: 569/569, RTE 0/0
- inline/combined-proofV2Partial: incomplete/missing export; announced [811]
- inline/false-mldNodeTick: 328/330, RTE 0/0
- inline/mldNodeTick: incomplete/missing export; announced [750]

Controls: 13 effective Eva records; 5 named false WP rejection records; 4 ineffective records. Exact raw source/first-alarm/target-exit bindings retained.

Native per view:3077 restricted primary+102 broader Node+510 direct helpers;15 expected aborts. No inline-native rerun. Seven actual definitions/five source prefixes; no universal/public network claim.

Limitations:
- Candidate stopped/readable domain excludes every INIT row, including legitimate link-down INIT, and every reached running timer, including unexpired timers. No active send/compatibility/source-list/counter/flush closure. Unreached fields/padding remain uninitialized; only interface pointer value is read on admitted paths, NULL permitted. Common always forms embedded context and needs its readable containing interface.
- Initial independent Node680 announced goals and ordinary netTick1319 announced goals reached100s without JSON. Neither is a certificate or exact complete goal inventory. Scoped Common16/16 depends on the unclosed Node contract. No synthetic aggregate or general Tick API proof.
- Fresh modular actual Expired20/28, Start11/14, Stop4/4 and LinkLocal6/6 remain separate. Actual-clock-inline Expired30/30 and Start13/13 retain original timer specifications and volatile noRTOS clock body; zero-goal inlined helper AST has no residual assumed statement contracts. No clock constancy/result-initialization bridge.
- One bounded same-target-domain Timer+Clock-inline diagnostic removes exactly the original Expired C/H contracts from a private view before actual-body inlining. Target requirements/posts/loops are byte-identical. Positive/false zero-goal AST contains only two original loop annotation blocks, no callee statement contract. Its actual WP/RTE JSON and selected caller schedules are separate. Inline saved V1/V2 contexts retain the same Unknown group_stopped entry, quiet loop and states_preserved cuts; complete target goals do not independently discharge them. No post-WP AST or new native execution claimed.
- Saved V1/V2 modular-source Node150/150 and328/328 remain finite context evidence: entry group_stopped, quiet loop invariant and states-preserved status gaps are retained. The initial caller producer/consumer argv and final saved-state bytes are preserved, but that driver did not separately hash the dynamic state immediately before/after load. New inline driver records both load hashes. No retroactive per-load freeze claim.
- Typed emits implicit context/interface/timer versus systemTicks separation hypotheses. They are retained verbatim per schedule and are additional model hypotheses, not separately proved ACSL obligations. Initialized interface pointer value does not automatically settle every emitted pointer-value/lifetime RTE obligation; initial Node pointer-value timeout remains open.
- Original public mld_common.h retains fallback in production. Candidate1 merged it into terminatesfalse/exitsTrue despite syntax success; candidate2 removes exactly that named private header fallback and supplies exact C/private provider after complete types. The earlier domain-map phrase fallback preserved describes the original public header, not the consumed private header. Node C/H matched; no installed public contract change.
- Native3077 restricted primary,102 broader Node and510 helper calls per view use actual bodies under captured GCC/ASan+UBSan. Broader INIT and running/unexpired fixed-clock observations are outside theorem. No physical clock constancy or concurrent writer guarantee. Partial/readonly checks read initialized live fields only; unused context/interface cast is pointer-value ABI observation, not an effective-type payload theorem.
- Native15 aborts per view comprise7 direct exclusions,4 reached boundaries,3 false posts and1 self-separation. Seven selected definitions/five real source prefixes are linkage counts, not universal execution. Compatibility sentinel checks prior real stopped timer before abort; this is a partial-effect boundary observation, not completed state transition or successful service provider.
- Effective controls require exact named source row/first alarm; false posts and separation also require own non-bottom target return. Earlier Unknown/invalid cuts and blank returns conservatively remain ineffective. WP named false-goal rejection is separate. Domain rejection can exclude a legitimate call without establishing a source defect.
- Readonly global initialization, pointer/union and unsupported alignment/function-pointer checks remain model-qualified. No Bytes acceptance, model/source/provider change or increased limit. Full751 installed shares+nativeSDK/resolved tools/config/source/siblings frozen contemporaneously, not complete OS/shared-library image.
- Literal seven-column CSV continuations and multiplicities preserved. Narrow generated builtin-directory normalization retains all other fields; solver/property-status variance is recorded separately. All old setup/parser/reader failures remain, including inline setup rejection before Frama because exact omitted comment left an empty annotation-only conditional.

Candidate1 source/profile/parse52 diagnostics exit0, but inspection found mldTick merged fallback terminatesfalse/exitsTrue. Candidate2 removes only that named private H fallback leaving bare declaration and exact C/private provider; target requirements/posts and bodies unchanged. Fresh52 checks and exact merged definitions/declarations verified. An exploratory reader assumed one provider declaration; actual AST has original bare forward plus exact private contracted declaration. Durable checker selects the exact contracted declaration and verifies all body contracts. Candidate3 adds finite fixtures and false Expired C/H only; positive source bytes unchanged,24fixture checks. No executable/model edit.

Policy31+feature15 tests passed under contemporaneous capture.
candidate2/replay.py --run fresh-baseline/run --out fresh-primary; candidate3/evidence.py and native_replay.py for finite evidence; inline1/inline_replay.py for separate actual-helper-inline diagnostic. Wrap every phase with full_share_freeze.py and exact generatedconfig/Why3/native/WP/runner pins. Read-only replay_validator.py takes explicit --run/--primary/--evidence/--native/--inline/--out and optional --expect. Strict goal/property identities/current argv/native reconstruction enforced, genuine solver/status/missing-report variance preserved.
