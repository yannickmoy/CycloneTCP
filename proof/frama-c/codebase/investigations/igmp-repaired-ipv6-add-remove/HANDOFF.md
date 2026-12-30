# Repaired IPv6 Add/Remove investigation

Local unreviewed submission; reviewed/accepted/certified=false. No production executable/model changes. No general API closure.

Schedules:
- primary/ipv6AddAddr: incomplete/missing export; announced [1163]
- primary/ipv6ChangeAddrState: 8/8, RTE 3/3
- primary/ipv6ComputeSolicitedNodeAddr: 19/27, RTE 10/13
- primary/ipv6CreateMulticastFilterEntry: 50/55, RTE 19/19
- primary/ipv6FindMulticastFilterEntry: 30/34, RTE 8/8
- primary/ipv6JoinMulticastGroup: 29/40, RTE 23/28
- primary/ipv6LeaveMulticastGroup: 24/29, RTE 16/17
- primary/ipv6RemoveAddr: 22/47, RTE 9/16
- primary/ipv6SetAddr: incomplete/missing export; announced [975]
- primary/netLock: 5/5, RTE 1/1
- primary/netUnlock: 5/5, RTE 1/1
- primary/nicGetPhysicalInterface: 59/61, RTE 17/17
- primary/osAcquireMutex: 1/1, RTE 0/0
- primary/osGetSystemTime: 1/1, RTE 1/1
- primary/osReleaseMutex: 1/1, RTE 0/0
- evidence/combined-proofAddMatch-ipv6AddAddr: incomplete/missing export; announced [488]
- evidence/combined-proofRemoveInactive-ipv6RemoveAddr: 8/14, RTE 0/0
- evidence/false-ipv6AddAddr: 0/63, RTE 0/0
- evidence/false-ipv6RemoveAddr: 0/1, RTE 0/0
- evidence/false-separation-wp: 3/13, RTE 3/4
- evidence/modular-proofAddMatch: 2/11, RTE 0/0
- evidence/modular-proofAddNoCompare: 5/16, RTE 3/4
- evidence/modular-proofAddNullFree: 6/16, RTE 3/4
- evidence/modular-proofAddPrefix: 3/11, RTE 0/0
- evidence/modular-proofLifecycle: incomplete/missing export; announced [28]
- evidence/modular-proofReadonly: 4/17, RTE 0/0
- evidence/modular-proofRemoveAlias: 8/19, RTE 7/9
- evidence/modular-proofRemoveInactive: 3/13, RTE 3/4
- evidence/modular-proofRemoveProtected: 4/13, RTE 3/4
- quiet/combined-proofQuietAdd-ipv6AddAddr: 183/183, RTE 0/0
- quiet/combined-proofQuietRemove-ipv6RemoveAddr: 17/17, RTE 0/0
- quiet/false-ipv6AddAddr: 54/63, RTE 0/0
- quiet/false-ipv6RemoveAddr: 0/1, RTE 0/0
- quiet/false-separation-wp: 5/11, RTE 3/4
- quiet/independent-ipv6AddAddr: incomplete/missing export; announced [1244]
- quiet/independent-ipv6RemoveAddr: 55/55, RTE 16/16
- quiet/modular-proofQuietAdd: 5/12, RTE 3/4
- quiet/modular-proofQuietPermanent: 7/14, RTE 5/6
- quiet/modular-proofQuietReadonly: 4/10, RTE 0/0
- quiet/modular-proofQuietRemove: 6/11, RTE 3/4
- unsplit/false-ipv6AddAddr: 0/1, RTE 0/0
- unsplit/independent-ipv6AddAddr: 102/102, RTE 36/36

Controls: 17 effective Eva; 4 named false WP; 12 ineffective records.

Scope and limitations:
- Initial Add/Remove contracts are source-bound candidates, not general API certificates. Add preserves first matching row and permits unread suffix fields; Remove traverses every row and may reread an input address changed by earlier removal. Initial active requirements deliberately leave actual SetAddr/physical/multicast/callback/clock cuts unresolved.
- Add converts both lifetimes before any interface read. Actual strict less-than MAX_DELAY/1000 means the threshold itself clamps to MAX_DELAY; UINT32_MAX means infinity. First matching permanent row returns untouched; nonpermanent refresh writes lifetimes, samples actual volatile clock, then changes state. Only complete no-match reaches first free INVALID/nonpermanent row and reads DAD before actual SetAddr. The returned SetAddr error is ignored.
- NULL address is legitimate on no-comparison/no-free Add, first-free NULL error and inactive Remove paths. First-byte multicast creation rejection can leave suffix/context/old-address storage unused. Initial candidate expresses guarded readable/initialized fields and containing objects, not blanket interface/padding initialization or universal writability. First-prefix existential predicates, byte/union operands, pre/post label and guarded-memory definedness remain model-qualified obligations.
- Remove tests validLifetime before address comparison, then permanent only on equality. Every active nonpermanent match invokes actual SetAddr with the real unspecified constant, then continues. Typed exact alias to the first removed address can change later comparisons; no first-match or arbitrary callback-preservation theorem is claimed.
- Fresh actual helpers are independently scheduled: noRTOS mutexes/locks, physical lookup, state change, solicited-node address construction, multicast table Find/Create/Join/Leave and original SetAddr. Original helper requirements/posts/frames/loops are preserved except freshly proposed noRTOS mutex contracts. No historical SetAddr core or successful helper/backend specification is imported.
- Actual osGetSystemTime retains volatile access and original bare contract. A one-goal bare helper schedule does not establish initialized returned values, clock frame or asynchronous semantics. No return-initialization bridge is added. Real libc memcmp remains a trusted installed model boundary; native uses real libc.
- Automatic current profile: IPv6/NDP/noRTOS,3 address slots,8 multicast slots,virtual/VLAN/port-tagging enabled,mDNS responder disabled,trace0,no state hook,DHCPv6 client disabled. Actual production DHCPv6 Add/Remove callers are audited at source only and their feature-disabled bodies are not proved or counted. Constructed lifecycle and alias entries are not production packet/public network reachability evidence.
- Public source/header files remain unchanged. Candidate target C contracts exactly match late private provider declarations after complete NetInterface; private Add fallback is removed, already-bare Remove declaration is retained. No public contract installed. Mutex C/privateH match; relative original os_port.h may consume original bare header, with merged definitions and dependencies retained.
- Initial and any quiet follow-up have distinct domains, contracts, loop/frame and termination claims. A quiet closure excludes active comparisons, first active permanent matches, free-entry creation including NULL/multicast errors, and all active removals. It does not repair or close initial active-domain helper cuts. Dead helper paths and pruned saved contexts remain explicit.
- Quiet ordinary AddPrefix challenge is the existing first permanent-match entry with uninitialized unused suffix states. Its first rejection is reached_states, before the intended no_comparison challenge; retain intended-label ineffectiveness rather than changing the fixture. The protected Remove challenge rejects zero_lifetimes. These are legitimate actual-body call classes excluded by the stronger quiet theorem, not source memory-defect witnesses.
- Nonempty actual JSON schedules require successful exit, exact announced inventory, unique goal/behavior and four-field identities, boolean passed iff Valid and expected selected function set. Missing JSON, zero goals, translation failure or wall timeout is diagnostic only. Independent/helper/modular/actual Eva/From and saved-context target evidence are separate; no synthetic sum or certificate.
- Controls bind first named source alarm; false posts/separation additionally require own non-bottom target return. Unknown/earlier-cut/pruned controls remain ineffective. Early false witnesses do not establish consistency of the entire active typed domain. From Considered valid and Dead are not independent proved dependencies.
- Native initial original/candidate executes137 positive primary calls per view:10 quiet,84 first-match lifetime/permanent matrix,12 first-free NULL/multicast errors,12 lifecycle,16 live-alias removals,3 full multicast-table exhaustion. Six abort controls per view directly/reachably exclude UpdateMulticastFilter and reject false claims.15 selected definitions in6 once-retained prefixes is linkage, not universal execution; ipv6.c supplies constants/declarations only.
- Native captures GCC/x86_64 ABI and UBSan only. Whole-object initialized aggregate frames do not establish portable padding initialization. Partial fixtures inspect only actual initialized fields. Real clock, locks, table helpers, libc and SetAddr are used. No no-op callback, successful hardware provider or body modification. Real ignored allocation/table errors and pre-callback field observations do not establish initialized live network reachability.
- Original native whole-TU multicast sign-compare rejection is preserved separately from strict selected-unit success; selected exceptions only unused parameters and original core/net.c netDefaultContext unused variable. Source/CPP token comparison is string/comment aware, exact extracted bodies and each actual full preprocessing/prefix hash retained; indentation normalization is separate from raw identity.
- Preparation history is preserved: first source generator assumed both target headers had annotations and stopped on bare Remove declaration; corrected generator records that absence. Setup1 then rejected one negative-fixture unbraced loop as misleading indentation. Candidate3 changes only braces/newline in that fixture, retaining candidate2 and stable failed capture. No substantive run used failed preparation.
- Quiet candidate4 positive parse passed, but the false Add control rejected ensures-before-terminates clause order. The stable failed two-stage setup is preserved. Candidate5 changes only four false C/provider clause placements; positive contracts, loop invariants/frames, all bodies/helpers/fixtures and limits unchanged. No quiet substantive run preceded this correction.
- Second and final refinement changes only -wp-split to -wp-no-split for quiet Add independent WP and matching false-post WP. Same candidate5 inputs/contracts/helper specs/feature profile/100s/1s/par1. Actual argv delta audited; separate goal sets and no partition union or automatic soundness/API closure claim.
- All751 installed-share files,27856 native SDK headers,snapshot/siblings/config/resolvedtools/actualargv are captured before/after; not a full OS/shared-library/plugin-image capture. Literal seven-column CSV, recognized literal continuations, statuses and multiplicities preserved. Narrow generated builtin directory normalization does not erase genuine solver/status/conditional-stage variance.
- Prior2710-file SetAddr seal is rehashed unchanged. No new confirmed production defect or executable/model fix. Ignored SetAddr errors are observed semantics rather than an assumed defect or rollback promise; no root/central edits or automatic acceptance.

Policy31+feature15 passed under contemporaneous capture.
From CycloneTCP generate fresh baseline using baseline.py, then candidate3/replay.py and candidate3/evidence.py --run FRESH_BASELINE --out FRESH_PHASE; native1/native_replay.py same parameters. candidate5/quiet-followup.py is distinct; option1/unsplit.py is the separate final option-only Add attempt. Wrap each with full_share_freeze.py and exact generatedconfig/Why3/native/WP/runner pins. replay_validator.py accepts explicit fresh phase paths and optional --expect. Strict keys/argv/native identity; genuine solver/status/missing-report/conditional-stage variance retained.
