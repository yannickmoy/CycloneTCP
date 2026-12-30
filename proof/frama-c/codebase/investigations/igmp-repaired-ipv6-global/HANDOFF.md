# Repaired IPv6 global-address investigation

Local unreviewed submission; reviewed/accepted/certified=false. No production executable/model changes. No general active setter closure.

Schedules:
- primary/ipv6ChangeAddrState: 8/8, RTE 3/3
- primary/ipv6GetGlobalAddr: 180/182, RTE 27/27
- primary/ipv6GetGlobalAddrState: 20/20, RTE 6/6
- primary/ipv6SetAddr: incomplete/missing export; announced [975]
- primary/ipv6SetGlobalAddr: 45/56, RTE 4/13
- primary/netLock: 5/5, RTE 1/1
- primary/netUnlock: 5/5, RTE 1/1
- primary/nicGetPhysicalInterface: 59/61, RTE 17/17
- primary/osAcquireMutex: 1/1, RTE 0/0
- primary/osGetSystemTime: 1/1, RTE 1/1
- primary/osReleaseMutex: 1/1, RTE 0/0
- evidence/combined-proofGetPartial: 55/55, RTE 0/0
- evidence/combined-proofSetterActive: 30/30, RTE 0/0
- evidence/combined-proofStatePartial: 2/2, RTE 0/0
- evidence/false-ipv6GetGlobalAddr: 0/6, RTE 0/0
- evidence/false-ipv6GetGlobalAddrState: 0/3, RTE 0/0
- evidence/false-ipv6SetGlobalAddr: 0/5, RTE 0/0
- evidence/false-separation-wp: 4/5, RTE 1/1
- evidence/modular-proofErrors: 47/48, RTE 0/0
- evidence/modular-proofGetAlias: 23/25, RTE 2/2
- evidence/modular-proofGetPartial: 21/24, RTE 0/0
- evidence/modular-proofReadonly: 8/14, RTE 0/0
- evidence/modular-proofSetterActive: 16/20, RTE 0/0
- evidence/modular-proofSetterTentative: incomplete/missing export; announced [18]
- evidence/modular-proofStatePartial: 8/8, RTE 0/0

Controls: 9 effective Eva; 4 named false WP; 1 ineffective records.

Scope and limitations:
- Three repaired source-bound primary functions. GetGlobalAddrState has a guarded selected-state-only domain, admits NULL/invalid-index inputs without interface reads, and reads only the reached state for valid indices. No address, netContext, other slot, writability or separation assumption is imposed. Pointer formation/provenance remains subject to Typed model hypotheses, not a byte-backed fabricated struct theorem.
- GetGlobalAddr preserves NULL parameter errors and invalid-index unspecified output. Active reads require only netContext pointer, valid readable context object, selected state and selected address only for preferred/deprecated. Inactive selected address and every other slot can remain uninitialized. Output must be writable and separate from unspecified global, and on active calls from the netContext pointer field that is reread at unlock. Self-copy and a different address-row output are allowed; partial source/output overlap excluded. Byte post selector uses pre-state values. Whole Ipv6Addr initialization versus byte/union representation remains an explicit model gap where unresolved.
- SetGlobalAddr initial contract is the original repaired C contract unchanged: NULL/invalid-index branches have specified returns/no writes; active effect/termination/postconditions remain unresolved. Active conservative writable-interface/context requirement excludes a legitimate readonly multicast rejection; the native observation and ordinary actual-body analysis challenge remain outside its contract, with any earlier contract pruning retained. No automatic broad setter certificate from closed early behavior goals.
- The repaired index check occurs before index+1 and all interface/address reads. UINT_MAX/UINT_MAX-1/one-past cases freshly exercised. Existing applied fixes/ipv6-global-index record is cross-referenced; no executable repair applied in this batch and old pre-repair proof counts are not carried forward.
- Actual setter locks then reads DAD count, calls actual SetAddr with slot index+1 and tentative/preferred state, rereads interface.netContext for unlock. SetAddr rejects multicast before physical lookup, can leave old solicited group before clearing state/lifetimes, copies new address, then may join and retain partial writes on failure. Subsequent source/context rereads and callback effects are not assumed preserved. Original general SetAddr contracts and 975-goal diagnostic remain independent open helper boundaries.
- Fresh actual noRTOS mutex, netLock/netUnlock, nicGetPhysicalInterface, ChangeAddrState and volatile osGetSystemTime schedules are separate. No clock initialization bridge or fabricated hardware/provider. Physical lookup original whole-interface initialization, parent-chain and loop requirements remain conservative cuts; zero-interface native contexts do not establish the general traversal theorem. Original multicast helpers are present in actual-body caller/native runs but are not independently certified by this batch.
- Automatic profile unchanged: IPv6/NDP enabled, three unicast slots, virtual/VLAN/port-tagging enabled, noRTOS, IPv6 trace0, mDNS responder disabled, state-change hook absent. Other RTOS, MDNS or optional callback profiles remain unproved. Original baseline Setter Bytes/lock-inlining is diagnostic only due known installed Bytes model qualifications; all new independent schedules use Typed and actual modular bodies.
- Public ipv6.h cannot mention complete NetInterface fields at its declaration point and remains unchanged under its existing documented late-interface convention. Exact target C contracts are copied to late private provider declarations for modular callers and parsed merged definitions checked. This is a private reviewable contract candidate, not an installed public-header contract. Private noRTOS C/H contracts match text, but actual os_port.h relative include can consume original bare header; consumed dependency paths and merged definitions are explicit.
- Saved finite State2/2, Getter55/55 and Setter30/30 are separate context-conditioned target selections. The setter producer retains original nic whole-object/invariant and state/helper/initialization alarms; its green target selection does not discharge those callee cuts or the general SetAddr timeout. Independent target/helper WP, modular finite caller WP, actual-body Eva/From and loaded saved-context WP are distinct. Missing JSON, zero goals, translation errors, unsupported checks and wall timeouts are not success. No synthetic aggregate or inferred closure from selected posts. Exact four-field goal identities and strict boolean iff Valid are enforced on completed nonempty schedules.
- Typed union/Hoare warnings explicitly say accesses might be unsound; memory hypotheses and unsupported alignment/function-pointer checks are retained. The model qualifications prevent treating numeric goal closure as an unqualified C memory/provenance certificate. No installed model, executable source or feature modification was made.
- Native original/candidate16 exact definitions in6 original declaration/global prefixes preserve actual constants/systemTicks/netDefaultContext; count denotes linkage, not universal execution. UBSan/GCC/x86_64 finite observations only. Selected definitions strictly compiled with unused-parameter exception and retained unused netDefaultContext warning exception only; whole multicast TU retains original unrelated signed comparison rejection in ipv6FindSrcAddr.
- Per native view393 direct primary calls:44 NULL/index/unused-input errors,56 getters/state including partial readonly/self/other-row cases,96 actual no-driver assignments plus192 getter/state roundtrips,4 real full multicast-table exhaustion cases,1 readonly multicast rejection outside original setter preconditions. Dynamic nested helper invocation counts are not measured. These use initialized constructed zero-interface contexts, not an actual netInit-created live network context. Current profile, initialized representations and finite volatile samples do not imply general callback/network behavior.
- Exhaustion uses real occupied table, actual solicited-address computation and Find/Create/Join; no failing allocator/backend replacement. It verifies ERROR_OUT_OF_RESOURCES after new address copy, invalid state, zero lifetimes and permanentTRUE while remaining initialized frame bytes remain. No claimed rollback. Readonly and partial native observations read only reached fields; full byte comparisons apply only initialized fixtures copied before mutation.
- The only excluded native service is ipv6UpdateMulticastFilter, implemented as an abort sentinel, with a direct control and reached real Join/Leave controls. Join checks created/refcount1 before later setter state update; Leave checks refcount decrement while old state still preferred. Neither is a completed active hardware setter result. Four additional actual-call false/separation aborts occur after benign returns;14 abort executions across both views.
- Formal negative controls are effective only when intended source-bound first alarm matches; false-post/separation require their own non-bottom return. Earlier helper failures, Unknown initialization or pruned paths remain ineffective. Native early false-post witnesses establish reachable early cases, not satisfiability of all active alias domains. From clause results are finite caller-context evidence and reported literally.
- Baseline GetState generated caller metadata retains stale pre-repair UINT_MAX-to-slot0 wording; baseline preserved as diagnostic. Fresh finite callers assert repaired INVALID result and never import that stale claim. Broad setter active caller failures do not imply a source defect without a defined actual-body witness.
- Full installed751 shares, nativeSDK27856headers, snapshot/siblings/config/resolvedtools and actual argv are captured before/after each phase; not a fullOS/shared-library/plugin-image capture. Read-only postprocessors contemporaneously capture original raw roots. Seven literal CSV fields, continuations, duplicates and statuses retained; generated builtin-directory exception is restricted to observed names/file/pattern and genuine solver/status variance separately reported.
- Native1 stopped at strict fixture syntax before any program execution: initializer macro used in assignment lacked compound-literal type. Native2 changes only that expression to (Ipv6Addr)IPV6_ADDR with identical values; original/candidate bodies/contracts/profile/oracles unchanged. Both captures and exact diff retained. No proof retry or substantive refinement.
- Initial read-only reader rejected126 literal multiline precondition continuations from existing nicGetLogicalInterface clauses. Reader2 admits only exact observed file/line/function/kind/property-prefix/continuation keys, preserving all seven fields and rejecting unrelated short rows. Failed reader1/current original parser preserved; no proof/native/test rerun.
- Prior MLD Report/Record1366-file seal rehashed unchanged. No new confirmed production defect or source fix in this batch. The broad SetAddr/backend/alias obligations remain for future source-bound investigation; native finite success and already-repaired index validation are not substitutes.

Policy31+feature15 passed under contemporaneous capture.
From CycloneTCP use baseline.py for fresh resolver profile, then candidate1/replay.py and candidate1/evidence.py --run FRESH_BASELINE --out FRESH_PHASE; native2/native_replay.py same parameters. Wrap each with full_share_freeze.py and exact generatedconfig/Why3/native/WP/runner pins. replay_validator2.py accepts explicit --run --primary --evidence --native --out, optional --expect. Strict keys/argv/native identity; genuine solver/status/missing-report/conditional-stage variance retained.
