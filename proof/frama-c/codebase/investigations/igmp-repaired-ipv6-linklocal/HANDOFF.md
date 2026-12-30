# Repaired IPv6 link-local address investigation

Local unreviewed submission; reviewed/accepted/certified=false. No production executable/model changes. No general active setter closure.

Schedules:
- primary/ipv6ChangeAddrState: 8/8, RTE 3/3
- primary/ipv6GetLinkLocalAddr: 127/129, RTE 26/26
- primary/ipv6GetLinkLocalAddrState: 14/14, RTE 4/4
- primary/ipv6SetAddr: incomplete/missing export; announced [975]
- primary/ipv6SetLinkLocalAddr: 26/37, RTE 4/13
- primary/netLock: 5/5, RTE 1/1
- primary/netUnlock: 5/5, RTE 1/1
- primary/nicGetPhysicalInterface: 59/61, RTE 17/17
- primary/osAcquireMutex: 1/1, RTE 0/0
- primary/osGetSystemTime: 1/1, RTE 1/1
- primary/osReleaseMutex: 1/1, RTE 0/0
- evidence/combined-proofGetPartial: 31/31, RTE 0/0
- evidence/combined-proofSetterActive: 17/17, RTE 0/0
- evidence/combined-proofStatePartial: 4/4, RTE 0/0
- evidence/false-ipv6GetLinkLocalAddr: 0/5, RTE 0/0
- evidence/false-ipv6GetLinkLocalAddrState: 0/2, RTE 0/0
- evidence/false-ipv6SetLinkLocalAddr: 0/4, RTE 0/0
- evidence/false-separation-wp: 4/5, RTE 1/1
- evidence/modular-proofErrors: 32/34, RTE 0/0
- evidence/modular-proofGetAlias: 23/25, RTE 2/2
- evidence/modular-proofGetPartial: 21/24, RTE 0/0
- evidence/modular-proofReadonly: 8/14, RTE 0/0
- evidence/modular-proofSetterActive: 16/20, RTE 0/0
- evidence/modular-proofSetterTentative: incomplete/missing export; announced [18]
- evidence/modular-proofStatePartial: 6/6, RTE 0/0

Controls: 9 effective Eva; 4 named false WP; 1 ineffective records.

Scope and limitations:
- Three source-bound link-local APIs, with no imported Global proof results. State getter admits NULL without reads and otherwise requires only readable initialized slot0.state, no context/address/other-row/writability/separation requirement. Pointer formation/provenance remains subject to Typed hypotheses, not a byte-backed fabricated struct claim.
- Getter preserves NULL parameter errors and reads only netContext pointer, readable context object, slot0 state and selected address only for preferred/deprecated. Output writable only bothnonnull and separate from unspecified constant. Active output separated from the live netContext pointer field reread at unlock; self-copy or disjoint selected-source allowed, another address row can be output. Partial overlap excluded. Source-byte selector is Pre; whole union initialization remains a model obligation.
- Setter candidate changes original preconditions to guard BOTH nonNULLparameters, preserving NULLaddr with arbitrary unused partial/readonly interface. Exact null return/frame/conditional termination supplied. General active return/frame/termination remains unresolved under conservative writable-interface and readable-context requirements. Readonly multicast rejection is source-defined but outside that conservative active domain; native observation and actual-body challenge remain separate with any earlier contract pruning visible.
- Actual setter locks then reads DAD count, calls actual SetAddr slot0 with tentative/preferred state and infinite lifetimes/permanentTRUE, then rereads context for unlock. SetAddr multicast rejection precedes physical lookup; old solicited-group leave can precede invalidation/lifetime reset and new-address copy, later join failure can retain partial writes. No source/context/callback preservation or rollback assumed.
- Fresh actual noRTOS mutex, netLock/netUnlock, physical-interface lookup, ChangeAddrState, SetAddr and volatile clock schedules are separate. General SetAddr/backend/alias/parent graph and clock-result initialization remain cuts wherever unresolved. Clock body is actual volatile systemTicks, with no result-initialization bridge. Existing original multicast helpers are actual-body/native dependencies, not certified successful providers.
- Measured automatic profile matches prior config bytes but is freshly captured: IPv6/NDP enabled, three slots, virtual/VLAN/port-tagging enabled, noRTOS, IPv6trace0, MDNS responder disabled and no state-change hook. Other RTOS/MDNS/hook configurations remain unproved. Baseline diagnostics, including any Bytes/inlining choices, do not transfer proof; new schedules use Typed modular bodies.
- Original public ipv6.h remains under documented late-interface convention because NetInterface is incomplete there. All three C contracts match exact private late provider prototypes and merged parsed definitions. This is not an installed public-header contract. Private noRTOS C/H specifications match but actual os_port.h relative includes can consume original bare header; exact dependency and parsed-definition audit retained.
- Independent primary/helpers, modular finite callers, actual-body Eva/From and loaded saved-context target WP remain distinct. Green saved-context target selection does not discharge producer alarms or callee obligations. Missing JSON, zero goals, translation errors/timeouts are not success; exact nonempty four-field identities, strict boolean iff Valid and requested function coverage enforced.
- Typed union/Hoare unsoundness warnings, implicit memory hypotheses and unsupported alignment/function-pointer checks retained. No unqualified C memory/provenance certificate from counts. No installed model, source body or feature modification was made. Declaration/source line statuses and all existing loop/assertion annotations remain visible.
- Native original/candidate16 exact definitions in6 original declaration/global prefixes preserve constants/systemTicks/netDefaultContext; linkage count is not execution coverage. Captured GCC/x86_64 ABI with UBSan only. Selected definitions strictly compiled with unused-parameter exception and retained unused netDefaultContext warning exception only; original whole multicast TU signed-comparison rejection remains separate.
- Per native view184 explicit primary calls:7 NULL/unused-input errors,30 getter/state cases including readonly/partial/self/other-row output,48 actual no-driver assignments plus96 getter/state roundtrips,2 real table-exhaustion cases,1 readonly multicast rejection. These use initialized constructed zero-interface contexts, not actual netInit-created live networking. No dynamic nested helper count or general network/callback reachability claim.
- Real occupied multicast tables exercise original Compute/Find/Create/Join; no failure provider. Check OUT_OF_RESOURCES after copied address, invalid state, zero lifetimes and permanentTRUE, with other initialized interface-frame bytes unchanged. No rollback claim. Native partial cases inspect only reached fields; byte-frame comparisons use aggregate-zero fixtures copied before mutation under captured GCC/ABI behavior. This is not a portable C padding-initialization theorem.
- Only excluded native service UpdateMulticastFilter aborts: one direct and two reached controls/view. Reached Join checks created/refcount1 before later setter-state update; reached Leave checks decremented refcount while old state remains preferred. Four actual-call false/separation aborts are additional,14executions total. These do not establish completed hardware setter behavior or helper postconditions.
- Formal controls need intended first source-bound alarms; false posts/separation also need own non-bottom return under the conservative classifier. Earlier cuts, Unknown or pruning remain ineffective. Early false witnesses do not establish every active alias domain. From results remain literal finite-context evidence; Considered valid does not become independent proof.
- Full751 installed share files,27856nativeSDK headers,snapshot/siblings/config/resolvedtools and actual argv captured before/after, not fullOS/shared-library/plugin-image. Read-only postprocessing captures raw roots. Seven literal CSV fields, exact recognized multiline continuations/duplicates/statuses retained; narrowly bounded builtin-directory normalization only. General solver/status variance separate.
- Existing six exact nicGetLogicalInterface continuation keys are reused as a read-only parser rule only, with fresh row reconstruction and unrelated-text/function rejection controls. No prior proof success transferred. Any actual preparation or native correction history is preserved separately rather than silently retried.
- Frozen preparation.json next-Prefix note incorrectly said length0 skips the prefix copy; actual SetPrefix always copies and sets prefixLen before the length branch. This future-source note is superseded in fresh Anycast/Prefix source preparation, with no Prefix analysis run. Candidate replay.py docstring says general setter contracts remain original and front-delta.json mentions SetGlobal; these are stale metadata only: exact new LinkLocal Setter C/provider contract and actual source/argv are bound by source reconstruction and merged parsing.
- Prior Global1446-file seal rehashed unchanged. No new confirmed production defect or source fix. General SetAddr and hardware/callback effects remain open; the future separately leased SetAddr investigation must establish its own source-bound scope.

Policy31+feature15 passed under contemporaneous capture.
From CycloneTCP use baseline.py for fresh resolver profile, then candidate1/replay.py and candidate1/evidence.py --run FRESH_BASELINE --out FRESH_PHASE; native1/native_replay.py same parameters. Wrap each with full_share_freeze.py and exact generatedconfig/Why3/native/WP/runner pins. replay_validator.py accepts explicit --run --primary --evidence --native --out, optional --expect. Strict keys/argv/native identity; genuine solver/status/missing-report/conditional-stage variance retained.
