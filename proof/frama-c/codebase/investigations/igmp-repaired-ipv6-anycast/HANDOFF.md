# Repaired IPv6 anycast address investigation

Local unreviewed submission; reviewed/accepted/certified=false. No production executable/model changes. No general active setter closure.

Schedules:
- primary/ipv6ComputeSolicitedNodeAddr: 19/27, RTE 10/13
- primary/ipv6CreateMulticastFilterEntry: 50/55, RTE 19/19
- primary/ipv6FindMulticastFilterEntry: 30/34, RTE 8/8
- primary/ipv6GetAnycastAddr: 70/71, RTE 10/10
- primary/ipv6JoinMulticastGroup: 29/40, RTE 23/28
- primary/ipv6LeaveMulticastGroup: 24/29, RTE 16/17
- primary/ipv6SetAnycastAddr: incomplete/missing export; announced [1091]
- primary/netLock: 5/5, RTE 1/1
- primary/netUnlock: 5/5, RTE 1/1
- primary/nicGetPhysicalInterface: 60/61, RTE 17/17
- primary/osAcquireMutex: 1/1, RTE 0/0
- primary/osReleaseMutex: 1/1, RTE 0/0
- evidence/combined-proofGetPartial: 26/26, RTE 0/0
- evidence/combined-proofSetterActive: 814/817, RTE 0/0
- evidence/false-ipv6GetAnycastAddr: 0/4, RTE 0/0
- evidence/false-ipv6SetAnycastAddr: 3/20, RTE 0/0
- evidence/false-separation-wp: 9/11, RTE 0/0
- evidence/modular-proofErrors: 48/54, RTE 0/0
- evidence/modular-proofGetAlias: 22/23, RTE 2/2
- evidence/modular-proofGetPartial: 11/12, RTE 0/0
- evidence/modular-proofReadonly: 8/11, RTE 0/0
- evidence/modular-proofSetterActive: incomplete/missing export; announced [18]
- evidence/modular-proofSetterAlias: 5/9, RTE 1/1

Controls: 8 effective Eva; 3 named false WP; 1 ineffective records.

Scope and limitations:
- Fresh two-function source-bound Anycast investigation; no previous Global/LinkLocal proof or native success transferred. All review/acceptance/certification flags remain false.
- Setter NULL and index errors require no interface/address payload. In-range multicast rejection reads only initialized readable addr.b0 before interface/context; readonly or partial unused interface and uninitialized address suffix remain admitted. Active nonmulticast path retains conservative writable-interface/context requirements and unrestricted general effects; no general API, termination, rollback or callback-frame theorem.
- Actual active setter locks, caches physical interface, tests old selected anycast address and may Leave; copies input address then rereads live input and cached physical driver before possible Join, then rereads interface.netContext at unlock. Actual helpers can mutate fields or call unavailable backends; source/driver/context preservation is not assumed.
- Getter NULL parameters return without reads. Bad index copies unspecified with writable output but no interface/context validity requirement. Active paths require only netContext pointer/readable context and initialized readable selected address. Exact self-copy and another address row output are allowed; partial overlap excluded, live context-pointer reread protected. No whole-interface or all-table initialization.
- Getter whole-address initialization and byte postconditions are separately counted; Typed union/pointer model gaps remain explicit. Pre-state source/guard relationships are not automatically a portable C provenance or padding theorem.
- Fresh independent actual mutex/lock, physical lookup, ComputeSolicitedNodeAddr, Join/Leave/Find/Create schedules. Existing helper contracts and bodies/loops remain unchanged; each unresolved helper requirement, returned-local initialization or effect is a cut, not an installed successful provider. UpdateMulticastFilter/backend closure remains open.
- Fresh automatic profile: IPv6/NDP enabled, anycast1/unicast3, virtual/VLAN/port tagging enabled, noRTOS, IPv6trace0, MDNS responder disabled and no state-change hook. Other feature profiles remain outside evidence. Original baseline Setter timed out15s; getter20/20 is unreviewed Bytes/inlined diagnostic only. New independent stages use Typed modular bodies.
- Original public ipv6.h is unchanged under late-interface contract convention because NetInterface is incomplete there. Both candidate C contracts match exact private late prototypes and parsed merged definitions. Private noRTOS mutex C/H match; original relative os_port.h can consume original bare header. No installed public field contract claim.
- Independent/helper, modular finite callers, actual-body Eva/From and saved-context target WP remain separate. Combined target success does not discharge producer alarms or callee obligations. Missing JSON/timeouts/zero schedules are not proof; strict nonempty raw2/4-field identity and boolean iffValid checks apply.
- Typed union/Hoare unsoundness warnings, implicit memory hypotheses and unsupported alignment/function-pointer checks retained. No installed model, executable body or feature modification was made. Existing source assertions and helper loops remain visible.
- Native original/candidate select12 actual definitions in6 once-retained declaration/global prefixes. This is linkage selection, not universal execution. UBSan/GCC/x86_64 ABI only. Real libc/locks/table helpers; only excluded UpdateMulticastFilter aborts. Selected definitions strict with unusedparameter exception and retained unused netDefaultContext warning exception only; original whole multicast sign-compare rejection remains diagnostic.
- Per native view120 explicit primary calls:23 early errors,14 getters including partial/readonly/self/other-row output and arbitrary stored multicast bytes,40 actual assignments/self assignments plus40 roundtrips,2 full-table resource errors,1 readonly first-byte-only multicast rejection. Raw stored-address cases are functional C inputs, not protocol-valid membership assertions.
- Native contexts are initialized constructed numInterfaces0/no-driver or actual Ethernet-type/full-table objects, not actual netInit/live networking. Aggregate-zero object representation comparisons are captured ABI observations, not portable padding initialization. Partial fixtures inspect only reached fields.
- Two real fully occupied multicast tables exercise original Compute/Find/Create/Join; no failure provider. ERROR_OUT_OF_RESOURCES follows selected anycast address copy while other copied interface representation remains unchanged. This establishes finite partial-effect observations, not rollback or public-network reachability.
- One direct and two reached backend aborts per view preserve Join-created/refcount1 after address copy and Leave-decrement/refcount1 before copy. Three actual-call false/separation aborts per view are additional;12 abort executions total. They do not establish completed hardware setter behavior.
- Formal controls require intended first source-bound alarms. False-post/separation also require own non-bottom return under the conservative classifier. Earlier cuts, Unknown or pruning remain ineffective. Early false witnesses do not establish consistency of every active domain. From statuses remain finite literal evidence; Considered valid is not independent proof.
- Full751 installed-share files,27856nativeSDK headers,snapshot/siblings/config/resolvedtools and actual argv captured before/after; not fullOS/shared libraries/plugin image. Read-only postprocessing captures raw roots. Seven literal CSV fields, exact recognized multiline continuations/multiplicities/statuses preserved; narrow builtin-directory normalization only, genuine solver/status variance separate.
- Existing six exact nicGetLogicalInterface continuation keys are reused as parser rules only, tested with actual row reconstruction plus unrelated-text/function rejection controls. No preceding proof transferred. Prior LinkLocal1298-file seal is rehashed unchanged.
- Candidate1/setup1 is preserved:58 diagnostic stages succeeded, but strict unpreprocessed source-token checking found an extra blank line before the existing annotation-only getter #endif. Candidate2 changes only that newline in positive/two false source views plus derived patch, contracts/bodies/helpers/profile/fixtures unchanged. Setup2 repeats zero-goal preflight; no substantive retry or refinement. No shared token-checker change.
- No new confirmed production defect or source fix. General physical-parent graphs, actual backend callbacks, broad setter aliases and subsequent public callers remain unresolved.

Policy31+feature15 passed under contemporaneous capture.
From CycloneTCP use baseline.py for fresh resolver profile, then candidate2/replay.py and candidate2/evidence.py --run FRESH_BASELINE --out FRESH_PHASE; native1/native_replay.py same parameters. Wrap each with full_share_freeze.py and exact generatedconfig/Why3/native/WP/runner pins. replay_validator.py accepts explicit --run --primary --evidence --native --out, optional --expect. Strict keys/argv/native identity; genuine solver/status/missing-report/conditional-stage variance retained.
