# Repaired IPv6 RemoveDefaultRouter/FlushAddrList investigation

Local unreviewed submission; reviewed/accepted/certified=false. No production executable/model changes. No general API closure.

Schedules:
- primary/ipv6ChangeAddrState: 6/6, RTE 3/3
- primary/ipv6ComputeSolicitedNodeAddr: 17/25, RTE 9/12
- primary/ipv6CreateMulticastFilterEntry: 47/52, RTE 18/18
- primary/ipv6FindMulticastFilterEntry: 28/32, RTE 7/7
- primary/ipv6FlushAddrList: 15/26, RTE 5/11
- primary/ipv6FlushDnsServerList: 4/6, RTE 1/1
- primary/ipv6JoinMulticastGroup: 11/22, RTE 5/10
- primary/ipv6LeaveMulticastGroup: 14/17, RTE 9/10
- primary/ipv6RemoveDefaultRouter: 39/64, RTE 9/17
- primary/ipv6SetAddr: incomplete/missing export; announced [106]
- primary/ndpFlushDestCache: 4/9, RTE 1/1
- primary/netLock: 5/5, RTE 1/1
- primary/netUnlock: 5/5, RTE 1/1
- primary/nicGetPhysicalInterface: 45/47, RTE 17/17
- primary/osAcquireMutex: 1/1, RTE 0/0
- primary/osGetSystemTime: 1/1, RTE 1/1
- primary/osReleaseMutex: 1/1, RTE 0/0
- primary/slaacStart: 11/26, RTE 8/17
- evidence/combined-proofCache-ndpFlushDestCache: 2/2, RTE 0/0
- evidence/combined-proofFlushActive-ipv6FlushAddrList: 8/13, RTE 0/0
- evidence/combined-proofRemoveActive-ipv6RemoveDefaultRouter: 19/23, RTE 0/0
- evidence/combined-proofRemoveAlias-ipv6RemoveDefaultRouter: 19/23, RTE 0/0
- evidence/combined-proofSlaacActive-slaacStart: 2/2, RTE 0/0
- evidence/false-ipv6FlushAddrList: 0/1, RTE 0/0
- evidence/false-ipv6RemoveDefaultRouter: 0/1, RTE 0/0
- evidence/false-ndpFlushDestCache: 0/1, RTE 0/0
- evidence/false-separation-wp: 6/17, RTE 3/4
- evidence/modular-proofCache: 3/5, RTE 0/0
- evidence/modular-proofFlushActive: 7/17, RTE 7/8
- evidence/modular-proofFlushProtected: 9/18, RTE 9/10
- evidence/modular-proofFlushQuiet: 3/12, RTE 3/4
- evidence/modular-proofReadonly: 5/17, RTE 0/0
- evidence/modular-proofRemoveActive: 8/20, RTE 5/6
- evidence/modular-proofRemoveAlias: 9/21, RTE 5/7
- evidence/modular-proofRemoveCacheAlias: 9/20, RTE 5/7
- evidence/modular-proofRemoveNonmatch: 8/19, RTE 5/6
- evidence/modular-proofRemoveProtected: 10/21, RTE 7/8
- evidence/modular-proofRemoveQuiet: 6/17, RTE 3/4
- evidence/modular-proofSlaacActive: 0/4, RTE 0/0
- evidence/modular-proofSlaacQuiet: 0/3, RTE 0/0
- filter/combined-proofCache-ndpFlushDestCache: 2/2, RTE 0/0
- filter/combined-proofFlushActive-ipv6FlushAddrList: 8/13, RTE 0/0
- filter/combined-proofRemoveActive-ipv6RemoveDefaultRouter: 19/23, RTE 0/0
- filter/combined-proofRemoveAlias-ipv6RemoveDefaultRouter: 19/23, RTE 0/0
- filter/false-ipv6FlushAddrList: 0/1, RTE 0/0
- filter/false-ipv6RemoveDefaultRouter: 0/1, RTE 0/0
- filter/false-ndpFlushDestCache: 0/1, RTE 0/0
- filter/independent-ipv6FlushAddrList: 15/26, RTE 5/11
- filter/independent-ipv6RemoveDefaultRouter: 39/64, RTE 9/17
- filter/independent-ndpFlushDestCache: 4/9, RTE 1/1
- filter/modular-proofCache: 3/5, RTE 0/0
- filter/modular-proofFlushActive: 7/17, RTE 7/8
- filter/modular-proofRemoveActive: 8/20, RTE 5/6

Controls: 14 effective Eva; 4 named false WP; 7 ineffective records.

Literal selected-function From clause statuses (multiplicities retained; not independent closure):
- evidence/combined-proofCache-ndpFlushDestCache: {'Valid': 1}
- evidence/combined-proofFlushActive-ipv6FlushAddrList: {'Valid': 1, 'Unknown': 1}
- evidence/combined-proofRemoveActive-ipv6RemoveDefaultRouter: {'Unknown': 3, 'Valid': 1}
- evidence/combined-proofRemoveAlias-ipv6RemoveDefaultRouter: {'Unknown': 3, 'Valid': 1}
- evidence/combined-proofSlaacActive-slaacStart: {'Valid': 1, 'Unknown': 1}
- evidence/eva-proofCache: {'Valid': 1}
- evidence/eva-proofFlushActive: {'Valid': 1, 'Unknown': 1}
- evidence/eva-proofRemoveActive: {'Unknown': 3, 'Valid': 1}
- evidence/eva-proofRemoveAlias: {'Unknown': 3, 'Valid': 1}
- evidence/eva-proofRemoveCacheAlias: {'Unknown': 3, 'Valid': 1}
- evidence/eva-proofSlaacActive: {'Valid': 1, 'Unknown': 1}
- evidence/modular-proofCache: {'Considered valid': 5}
- evidence/modular-proofFlushActive: {'Considered valid': 5}
- evidence/modular-proofFlushProtected: {'Considered valid': 5}
- evidence/modular-proofFlushQuiet: {'Considered valid': 5}
- evidence/modular-proofReadonly: {'Considered valid': 5, 'Unknown': 3}
- evidence/modular-proofRemoveActive: {'Considered valid': 5, 'Unknown': 3}
- evidence/modular-proofRemoveAlias: {'Considered valid': 5, 'Unknown': 3}
- evidence/modular-proofRemoveCacheAlias: {'Considered valid': 5, 'Unknown': 3}
- evidence/modular-proofRemoveNonmatch: {'Considered valid': 5, 'Unknown': 3}
- evidence/modular-proofRemoveProtected: {'Considered valid': 5, 'Unknown': 3}
- evidence/modular-proofRemoveQuiet: {'Considered valid': 5, 'Unknown': 3}
- evidence/modular-proofSlaacActive: {'Considered valid': 5, 'Unknown': 2}
- evidence/modular-proofSlaacQuiet: {'Considered valid': 5, 'Unknown': 2}
- filter/combined-proofCache-ndpFlushDestCache: {'Valid': 1}
- filter/combined-proofFlushActive-ipv6FlushAddrList: {'Valid': 1, 'Unknown': 1}
- filter/combined-proofRemoveActive-ipv6RemoveDefaultRouter: {'Unknown': 3, 'Valid': 1}
- filter/combined-proofRemoveAlias-ipv6RemoveDefaultRouter: {'Unknown': 3, 'Valid': 1}
- filter/modular-proofCache: {'Considered valid': 5}
- filter/modular-proofFlushActive: {'Considered valid': 5}
- filter/modular-proofRemoveActive: {'Considered valid': 5, 'Unknown': 3}

Scope and limitations:
- One bounded option-only follow-up changes exactly -wp-no-filter-init to -wp-filter-init and output paths, preserving all source/contracts/profiles and original schedules. Actual wp-help describes aggressive initialization-hypothesis filtering. Its result is a separate scope of model/hypothesis processing, not a byte-init bridge or soundness proof. Fresh primary/cache/false/modular and available saved contexts remain separate; no synthetic aggregation.
- Fresh actual RemoveDefaultRouter/FlushAddrList contracts in the enabled IPv6/NDP/SLAAC/noRTOS profile. No general API certificate; unresolved target/invariant/helper/model cuts remain open even when individual goals or finite callers succeed. Review/acceptance/certification flags remain false.
- Remove scans every row, reads lifetime before address comparison, then permanent only on active match. Every matching nonpermanent row is cleared, followed by one actual destination-cache flush if anything was removed. Input aliases can change later comparisons after an earlier row is cleared; no postcondition that all initially matching rows are removed is asserted.
- Remove permits readonly all-inactive, active nonmatching and permanent-protected cases. NULL address is admitted only when no active comparisons occur. Inactive address/permanent/cache fields may remain uninitialized. Active removal conservatively requires initialized permanents of all active rows and writable fields of all active nonpermanent rows; this excludes some legitimate nonmatching partial/readonly active fields. No blanket input/list separation. Arbitrary partial-overlap/effective-type safety is not established by finite exact typed aliases.
- Remove initial inactive-lifetime preservation, quiet frame and termination are actual obligations. The active frame covers router address/lifetime field families and destination-cache bytes. It makes no typed whole-object/padding initialization bridge. Existing source compared_address_initialized assertion remains.
- Flush reads validLifetime and only then permanent. Active nonpermanent rows invoke actual SetAddr with unspecified address, invalid state and zero lifetimes; its error is ignored. Callee/callback effects can change later loop reads. Candidate quiet behavior has termination/noexit and assigns-nothing; active behavior has unbounded effects and no successful clear/termination/all-zero post. Active storage requirement is conservative; actual helper preconditions and callback frames are unresolved caller obligations.
- Fresh actual ndpFlushDestCache memset contract supplies byte-region frame/initialization/zero goals, with original cleared_bytes_initialized assertion retained. Its partial independent result does not justify a full provider or conversion to initialized typed cache entries. Imported libc contracts remain model assumptions, native uses real libc.
- Actual SetAddr, ChangeAddrState, ComputeSolicitedNodeAddr, multicast four, NIC physical-interface, netLock/netUnlock, volatile clock, FlushDnsServerList and slaacStart are separately selected from real sources. Original helper contracts and C/H mismatches retained, no inherited closure from prior IPv6 tasks. New noRTOS mutex C/privateH contracts independently checked; exact consumed original-header versus private-definition distinction preserved.
- Ordinary caller is slaacStart, not slaacStop. The initial historical preparation note was wrong and is retained with a separate source correction. Actual Start locks, copies interface, flushes addresses, optionally flushes DNS, then on linkup generates a link-local address, sets running and unlocks. Constructed contexts and finite actual Start observations do not prove all caller states or callback paths. NDP packet callers are source-reviewed only, excluded from primary investigation.
- Native original/candidate uses18 exact actual selected definitions and8 once-retained declaration/global prefixes. Selection/linkage is not universal execution. UBSan/GCC/x86_64 ABI only. Whole initialized aggregate byte comparisons are finite ABI observations, not portable padding/union/provenance theorems.
- Per native view526 direct primary calls comprise14 quiet/partial/readonly,256 router cases including192 live-address aliases,256 flush cases. Another33 actual slaacStart calls include NULL and32 nonNULL linkdown cases; source-determined32 nested Flush calls are not dynamically instrumented counts. Five direct cache helper calls are separate. Native raw initialized addresses/enum states are not protocol-valid packet or network reachability evidence.
- Native flush paths use NULL driver or real Ethernet with an empty multicast filter; preferred-state Leave returns an actual error that SetAddr ignores. No successful hardware substitute. Excluded multicast-filter update and link-local generation have abort-only bodies, each with direct and reached controls. Reached filter control checks real refcount decrement before SetAddr clear; reached Start linkup control checks running remainsFALSE before generator. Eight aborts per view include false posts/separation,16 total.
- Exact enabled profile address3/router2/DNS2/cache8, virtual/VLAN/porttag on, MDNS/DHCPv6 off, trace0/no state hook. Other feature layouts excluded. Public headers are not installed; target/cache contracts use exact late private declarations after complete NetInterface, and positive/false parsed merged definitions are checked.
- Independent helper/target WP, finite modular caller WP, actual-body Eva/From and loaded saved-context target WP remain separate. MissingJSON, zero schedules, model translation failures and timeouts are diagnostics, not closure or synthetic aggregate results. From rows are not WP post/frame proofs.
- Named controls require successful Eva exit, first source-bound named alarm and own nonbottom target return for false posts/separation; earlier cuts, Unknown or pruning remain ineffective. Named unproved false WP counts only without translation error. Early false witnesses do not establish consistency of the entire active typed domain.
- Typed union/initialization/Hoare hypotheses and unsupported alignment/function-pointer checks retained. No shared executable/model/profile change.751 installed-share files and27856 nativeSDK headers plus snapshot/siblings/config/resolvedtools/argv captured; not fullOS/shared libraries/plugin image. Literal seven-column CSV, recognized continuations and multiplicities preserved; only observed generated builtin directories normalize. Genuine solver/status/missing-report variance remains separate.
- Preparation history remains immutable: candidate1 setup rejected logical predicate const qualifiers, candidate2 removes exactly five logical qualifiers without changing C const declarations or theorem clauses. Native1 strict fixture rejected misleading indentation; native2 braces the two mutually exclusive layout writes without changing body/oracle behavior. No analysis rerun is inferred from preparation diagnostics. Prior1649-file AddPrefix/Router seal remains unchanged. Whole-TU original compiler rejections are separate from strict selected-unit success; selected units allow unused-parameter and core/net.c alone additionally allows unused-variable for its retained original binding. No new confirmed production defect or repair.

Policy31+feature15 passed under contemporaneous capture.
From CycloneTCP fresh baseline.py then candidate2/replay.py and evidence.py --run BASE --out OUT; native2/native_replay.py; filter1/filter_followup.py --run BASE --primary PRIMARY --evidence EVIDENCE --out FILTER. Use frozen exact argv/plans/configs/full-share wrappers. Read-only replay_validator.py accepts explicit --run --primary --evidence --native --filter --out and optional --expect. No source/contract changes during replay; fresh identity/result variance reported.
