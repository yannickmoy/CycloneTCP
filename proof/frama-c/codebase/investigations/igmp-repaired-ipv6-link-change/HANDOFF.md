# Repaired IPv6 link-change investigation

Local unreviewed evidence; reviewed/accepted/certified=false. No production/model change.

Schedules:
- primary/ipv6FlushAddrList: 28/28, RTE 11/11
- primary/ipv6FlushDefaultRouterList: 25/26, RTE 14/14
- primary/ipv6FlushFragQueue: 19/23, RTE 4/4
- primary/ipv6FlushPrefixList: 28/29, RTE 16/16
- primary/ipv6LinkChangeEvent: 89/96, RTE 31/35
- primary/ndpChangeState: 8/8, RTE 2/2
- primary/ndpFlushDestCache: 4/8, RTE 1/1
- primary/ndpFlushNeighborCache: 35/37, RTE 9/9
- primary/ndpFlushQueuedPackets: 53/53, RTE 28/28
- primary/ndpLinkChangeEvent: 49/50, RTE 19/19
- primary/ndpRouterAdvLinkChangeEvent: 36/36, RTE 24/24
- primary/netBufferSetLength: 132/132, RTE 73/73
- primary/netLock: 5/5, RTE 1/1
- primary/netUnlock: 5/5, RTE 1/1
- primary/nicGetPhysicalInterface: 36/36, RTE 17/17
- primary/ordinary-netProcessLinkChange: incomplete/missing; announced [77]
- primary/osAcquireMutex: 1/1, RTE 0/0
- primary/osGetSystemTime: 2/2, RTE 1/1
- primary/osReleaseMutex: 1/1, RTE 0/0
- primary/slaacLinkChangeEvent: 44/44, RTE 26/26
- evidence/combined-proofActive-ipv6LinkChangeEvent: 11/11, RTE 0/0
- evidence/combined-proofActive-ndpFlushNeighborCache: 9/9, RTE 0/0
- evidence/combined-proofHelpers-netBufferSetLength: 19/19, RTE 0/0
- evidence/combined-proofPartial-ipv6LinkChangeEvent: 11/11, RTE 0/0
- evidence/false-ipv6LinkChangeEvent: 0/1, RTE 0/0
- evidence/false-ndpFlushQueuedPackets: 0/1, RTE 0/0
- evidence/false-ndpRouterAdvLinkChangeEvent: 0/1, RTE 0/0
- evidence/false-netBufferSetLength: 0/1, RTE 0/0
- evidence/false-nicGetPhysicalInterface: 0/1, RTE 0/0
- evidence/false-slaacLinkChangeEvent: 0/1, RTE 0/0
- evidence/modular-proofActive: incomplete/missing; announced [15]
- evidence/modular-proofHelpers: 11/11, RTE 0/0
- evidence/modular-proofParent: 9/15, RTE 0/0
- evidence/modular-proofPartial: 9/15, RTE 0/0
- followup/combined-proofActive-ipv6LinkChangeEvent: 11/11, RTE 0/0
- followup/combined-proofActive-ndpChangeState: 2/2, RTE 0/0
- followup/combined-proofActive-ndpFlushNeighborCache: 9/9, RTE 0/0
- followup/false-ipv6LinkChangeEvent: 0/1, RTE 0/0
- followup/false-ndpChangeState: 0/1, RTE 0/0
- followup/false-ndpFlushNeighborCache: 0/1, RTE 0/0
- followup/false-separation-wp: 0/1, RTE 0/0
- followup/independent-ipv6LinkChangeEvent: 88/96, RTE 31/35
- followup/independent-ndpChangeState: 10/10, RTE 2/2
- followup/independent-ndpFlushNeighborCache: 36/37, RTE 9/9
- followup/independent-ndpLinkChangeEvent: 49/50, RTE 19/19
- followup/modular-proofActive: incomplete/missing; announced [15]
- followup/modular-proofPartial: 9/15, RTE 0/0
- followup/ordinary-netProcessLinkChange: incomplete/missing; announced [77]

Controls: 3 effective Eva, 10 named false WP, 19 ineffective records.

Scope/limitations:
- Primary target is ipv6LinkChangeEvent. Fresh 19 target/helper schedules plus original netProcessLinkChange diagnostic are kept separate; previous Init/MTU/configuration results are historical, not imported proof providers. No general lifecycle API certificate is claimed.
- Actual physical lookup and driver MTU read precede writes, then hop reset, address/prefix/router cleanup, fragment cleanup, NDP, RA, SLAAC and final permanent-address pass. Unlike Init, driver MTU is read before linkMtu is written: no provisional Init-style driver/output separation clause survives in the final contract. Old unexecuted generator/diff retained. Contract domain metadata was copied from preparation outline and still says explicit alias exclusions across writes: exact clauses supersede that stale phrase; only stated constant and clock separation remains.
- Formal domain requires valid writable containing interface, bounded reached physical helper input, initialized live driver/MTU/defaultHop fields, address lifetimes zero and permanent flags false. This deliberately excludes active removal and permanent SetAddr. It is not a minimal field-only writable theorem or a theorem for every partial/readonly interface.
- Prefix/router lifetimes are initialized; their permanent flags only when positive lifetime reaches that read. Every fragment chunkCount is initialized zero; unused size/address/max-count are not required merely from emptiness. Every neighbor state is initialized; only INCOMPLETE requires initialized queueSize zero, while non-INCOMPLETE queue metadata is overwritten without read and PERMANENT rows remain untouched. RA and SLAAC pointers are initialized NULL. All remaining unreached fields may be partial.
- Fresh actual helpers include scoped length0/count0 SetLength, guarded empty queued-packet flush, quiet address flush, empty fragment queue, guarded prefix/router removal, neighbor flush, NDP link handling and NULL-attachment RA/SLAAC bodies. Original general helper contracts/loops are preserved as history, explicitly replaced only in private C/H views. Their clauses are obligations, not successful providers; any target/caller using unresolved helper posts remains conditional.
- Original ndpChangeState and ndpFlushDestCache contracts and bodies are independently selected. Initial original ChangeState specification lacks the newState equality post sought by the neighbor-prefix invariant. One distinct follow-up adds only state==newState and state-field initialized posts to matching private C/H, preserving every old requirement/frame/From clause, target domain, body, loop and clock specification. These are independently checked against the actual store, not assumed result bridges; initial and refined schedules are not aggregated. Real volatile clock body remains, with fresh bare frame/From/termination contract and no value or initialized-return assertion. Typed result/clock initialization, union, memset and frame/loop preservation cuts remain explicit.
- Enabled IPv6/NDP/fragmentation/RA/SLAAC/noRTOS profile preserved. MLD and DHCPv6 are absent in measured preprocessing, not silently disabled to gain proof. Actual measured arrays: addresses3, prefixes2, routers2, fragments4, neighbor-cache8. NDP state hook absent. Original netProcessLinkChange retains broader helper/callback requirements and is only an independent diagnostic; constructed entries are not production-caller closure.
- Frames cover IPv6 and NDP contexts, not a byte/padding initialization theorem. Exact guard/init/read-only distinctions and actual alias model hypotheses are retained. No precise whole-context From relation is supplied. Finite From rows remain Valid/Unknown/Dead/Considered-valid as exported, separate from WP frame goals. Saved actual-body contexts and modular callers never combine into an independent proof numerator.
- Native evidence is initial candidate2 only; refined candidate4 has exact executable-token and source-contract checks but no second native run. Native original/candidate each78 completed target calls:72 initialized byte-frame matrix cases,2 partial cases,1 bounded parent case,3 broader attachment cases (one completed actual fixture callback). The75 restricted calls and3 attachment cases are distinct. Five direct helper calls/view and16 aborts/view are separate:6 direct excluded services,7 reached boundaries,3 false-post assertions.20 selected definitions/11 prefixes describe linked selection rather than universal execution coverage.
- Actual callback can mutate hop/defaultHop/address lifetime after NDP cleanup. Separate callback writes permanent/address then reaches final SetAddr sentinel, demonstrating later reread ordering without claiming target completion. Six excluded services only abort: SetAddr, memory allocation/free, buffer free, ICMP error and SLAAC link-local generation. Reached sentinel checks concern already-initialized MTU/hop fields only, not rollback or complete frame. No successful hardware/network/allocator provider.
- Native uses original actual bodies, real libc memset and volatile/noRTOS bodies; no wrappers. Full preprocessing raw hashes, indentation diffs and string/comment-aware token identities are retained; each selected definition and shared prefix is reconstructed. Strict selected core/net.c alone permits unused-variable in addition to unused-parameter; whole-TU warnings reported separately. Native is finite UBSan/GCC/x86_64 evidence; actual fragment NetBuffer casts and enum/storage/layout do not establish portable C alias/provenance or whole-API safety.
- Preparation history is immutable: unexecuted three-slot prefix/router fixture corrected to measured two slots; setup1 rejected unexpanded macro in new0..MACRO range; candidate2 changes only new ACSL range whitespace and setup2 passes104 diagnostics. Native preflight four diagnostics follows. Callback fixture plan upgraded before execution, preserving exact prior fixture/diff. No production executable/model correction.
- 23 source/header files,15 modified function contracts, four unchanged independent helpers, five replaced loop blocks, two replaced SetLength loops, three inserted loops and three physical-helper statement changes are reconstructed byte-for-byte. Private Common/os_port.h copied verbatim to make its relative noRTOS include consume matching private C/H contracts; late provider clauses equal other C definitions. No public contract installed.
- Control efficacy requires intended first alarm, exact source line and Invalid status; false posts additionally require own nonbottom target return. Unknown, prior alarms, pruning, timeout and missing schedules remain ineffective. Finite native aborts do not transfer formal control efficacy. Missing JSON, inventories and selected posts are not full certificates.
- Completed schedules require successful exit, nonempty JSON, announced count, unique(goal,behavior) and full4field identity, strict passed boolean iff Valid. Raw seven-column CSV continuations and multiplicities preserved. Full751 installed-share files and27856 nativeSDK headers plus snapshot/sibling/config/resolvedtools/argv captured before/after, not whole OS/shared libraries/plugin images. Original Typed warnings and unsupported guards remain visible; no Bytes acceptance or initialization bridge.
- No confirmed production defect or repair found in this bounded investigation. Prior795-file Init seal unchanged. Local unreviewed submission; reviewed/accepted/certified=false. Native/general API and independent/helper/modular/combined/From scopes are deliberately separate.
- Candidate4 adds a direct ndpChangeState header contract where the original header was bare; its C definition retains the original noRTOS/no-state-hook guard, and only that captured profile is analyzed. Initial declaration-map/false-targets/setup/replay/evidence metadata copied into candidate4 remain unused initial references; actual follow-up.py/followup_setup.py and refinement-map identify the executed refined schedules. The copied false-ndpChangeState-provider.c does not add a false post and is unused; the actual false C-definition/positive H merge is parsed and checked. No candidate4 native run or other-profile contract adoption is claimed.
- Refinement candidate3 seven positive/false/caller parses and strict ndp_cache.c passed; strict entry fixture rejected unused r because its only use is ACSL. Stable failed setup capture preserved and no substantive run started. Fresh candidate4 retains every source/contract/fixture/profile byte, changes only the unexecuted setup warning exception for entry.c, and runs the rejected entry syntax plus unstarted separation syntax in separate recovery output. Existing parse bytes are reused through exact identity; no proof/native/test retry or additional semantic refinement.
- Reached native exclusion fixtures establish only a defined selected-call prefix under the captured ABI: queued buffer pointers are NULL before abort-only netBufferFree/ICMP exclusions, and the permanent-address case can leave the address payload uninitialized because the SetAddr sentinel never reads it. These are not satisfiability witnesses for the excluded real callee contracts or successful full-queue/permanent-address APIs. The fragment free sentinel receives NULL, not a proof of allocated-buffer ownership. All direct/reached sentinels deliberately abort before those excluded service bodies.

Policy31+feature15 passed under contemporaneous capture.
From CycloneTCP fresh baseline.py then candidate2/replay.py and evidence.py, native1/native_replay.py, candidate4/followup.py --run BASE --out freshOUT under full_share_freeze.py. Read-only replay_validator.py takes explicit --run --primary --evidence --native --followup --out and optional --expect. Exact fresh source/config/argv required; solver/property variance reported separately.
