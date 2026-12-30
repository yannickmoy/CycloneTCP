# Repaired MLD Current/State report investigation

Local unreviewed submission; reviewed/accepted/certified=false. No production executable/model changes. Neither primary is closed; partial Valid goals retain allocator/helper and invariant cuts.

Scope: all eight groups inactive, readonly/partial containing context, unused NULL/typed-alias group address. Actual allocation/free remain; no whole write-frame theorem. Helper and caller cuts stay separate.

Schedules:
- primary/ethAllocBuffer: 10/12,RTE8/10
- primary/ipAllocBuffer: 8/11,RTE6/9
- primary/memPoolAlloc: 5/7,RTE2/3
- primary/mldNodeFlushReportRecords: 45/45,RTE16/16
- primary/mldNodeMatchGroup: 38/38,RTE7/7
- primary/mldNodeSendCurrentStateReport: incomplete/missing export;announced[1766]
- primary/mldNodeSendStateChangeReport: 847/885,RTE496/505
- primary/mldNodeTick: incomplete/missing export;announced[686]
- primary/netBufferAlloc: 167/180,RTE106/114
- primary/netBufferAt: 43/59,RTE15/21
- primary/netBufferFree: 9/11,RTE0/0
- primary/netBufferSetLength: incomplete/missing export;announced[369]
- primary/osAllocMem: 2/3,RTE0/1
- evidence/combined-proofCurrentPartial: 470/475,RTE0/0
- evidence/combined-proofStatePartial: 265/270,RTE0/0
- evidence/false-mldNodeFlushReportRecords: 1/2,RTE0/0
- evidence/false-mldNodeMatchGroup: 3/4,RTE0/0
- evidence/false-mldNodeSendCurrentStateReport: 0/2,RTE0/0
- evidence/false-mldNodeSendStateChangeReport: 0/2,RTE0/0
- evidence/false-separation-wp: 1/2,RTE0/0
- evidence/modular-proofCurrentAlias: 5/7,RTE1/1
- evidence/modular-proofCurrentPartial: 19/19,RTE4/4
- evidence/modular-proofCurrentReadonly: 4/6,RTE0/0
- evidence/modular-proofFlushEmpty: 8/8,RTE0/0
- evidence/modular-proofMatchInactive: 11/11,RTE0/0
- evidence/modular-proofStateAlias: 5/7,RTE1/1
- evidence/modular-proofStatePartial: 19/19,RTE4/4
- evidence/modular-proofStateReadonly: 4/6,RTE0/0

Controls:13effectiveEva;3effective namedfalseWP;6ineffective records.

Limitations:
- Both primary candidates require a readable containing context and only eight initialized NON_LISTENER states. Other fields/padding need not be initialized; context may be readonly, groupAddr may be NULL or a typed context-field alias and is unused on this scope. All active groups are excluded, including legitimate active no-emission calls. Real allocator failure precedes context reads, so NULL-context OOM calls are legitimate original paths outside this unconditional candidate domain, not memory defects established by its negative control.
- The proposal retains unbounded allocation/free/heap/errno effects. It claims only termination/noexit and the separately checked group-state preservation/initialization posts; there is no whole assigns-nothing or general frame theorem. Returned-buffer/offset/header initialization, allocator lifetime, actual At/free and original helper contracts remain separate obligations; no allocation-success or initialization bridge is supplied.
- Fresh inactive-only Match replaces the original broader three-behavior contract and is independently selected. Fresh empty-length<=8 Flush replaces the fallback and is independently selected. Neither historical Match nor Flush outcomes are imported. Two outer-loop invariants preserve inactive state/length8 with bounded traversal; their exact statuses are retained, and any dependent target properties remain conditional on open cuts. All inner loops and excluded active helpers remain original.
- Private placement: three complete-type contracts are exact C definition/private provider with the private header fallback removed; Flush is matched C/H. Original public headers remain unchanged. Candidate patch is against the repaired captured baseline; executable tokens, features and installed models unchanged. This is not a generally installed public API specification.
- Independent, modular, actual-body Eva/From and saved-context schedules are separate. Missing or zero JSON does not count as closure. Completed caller posts do not close unresolved producer/callee/RTE/loop/model cuts. Stronger-domain entry rejections, actual required-storage defects, Unknown controls, pruned paths and reached false posts are distinct. A named false WP goal must itself be unproved without model translation failure to qualify. A false-post return witnessed only through the actual malloc NULL branch does not establish consistency or closure of the successful-allocation path. The empty-Flush false Eva run prints a blank own-target return block; its named invalid post alone is conservatively insufficient for the reader return-state check, so that Eva control remains ineffective/unconfirmed despite separate WP/native controls. Current/State false Eva runs have earlier At alarms and do not establish false-post efficacy.
- Native per view18 restricted calls(12full byte frames,4partial states-only,2readonly),56 broader calls(16active quiet,22Current,20State),2 separate real-OOM NULL-context returns,40direct helpers; separate observer42primary calls delegates40real source-error sends. Seventeen abort controls per view include11direct excluded services,one reached local-host boundary,four actual returned-target false controls and self-separation. Thirty-six selected actual definitions/13prefixes are linkage, not universal execution coverage.
- Native active layouts initialize all reached fields and retain source/group duplicates in the matrix; they are bounded implementation observations, not protocol-valid unique-set or production-caller claims. Two Current queried-source cases execute actual Find/Remove and pass the actual typed group address subobject. Expected packet bytes are assembled with byte writes/memcpy, not a fixture struct-overlay. The finite conversion oracle uses the actual htons/ntohs helper and is not an independent general endian/checksum proof. UBSan/GCC capture does not establish universal C effective-type/provenance or padding theorems.
- The observer validates actual count conversion, records, addresses, source order, logical extent and contiguity before delegating to real mldSendMessage; two additional wrappers delegate actual ipAllocBuffer/netBufferFree and verify42owned allocations/frees with no borrowed frees. The captured interface has a deliberately invalid preferred multicast source, so real checksum/IPv6 paths return source errors before excluded network backends. It changes no allocator/length/checksum/free body and supplies no successful send. Uninstrumented frames remain separate from observer evidence.
- Finite report matrix maxima are680bytes Current and1016bytes State. State high-count cases use smaller second reports and all40observed sends retain actual contiguous At success. These observations do not prove general public-caller capacity or disprove the earlier direct28→48 Flush regrowth finding. That finding remains unchanged and pending caller semantics; no production fix or wire-loss claim is made.
- Real OOM is isolated in a32MiB resource-limited child using actual ipAllocBuffer1024 allocations until NULL, requiring positive allocation count and actual failure; held blocks are reclaimed at child exit. Exact count is environment-dependent and is preserved as an observation, not a golden replay total or allocator theorem. NULL-context returns here are outside the stronger primary input domain.
- Profile freshly measured: dual-stack MLD, noRTOS/defaultmalloc,8groups/4sources/8cache entries,1536-byte blocks/9chunks/payload offset74,reportmax1024. IPv6 statistics/PMTU/fragment/NDP and EthernetVLAN/VMAN/porttagging enabled; ICMPv6stats/MEMtrace disabled,MLDtrace undefined. Actual volatile clock bindings retained; no clock abstraction. Native UBSan only.
- Typed emitted model hypotheses and unsupported alignment/function-pointer checks remain explicit. Active IPv6 list union/model warnings do not become general closure because an inactive theorem avoids those paths. Field initialization is distinct from whole-object/padding initialization. All751installed share files,27856nativeSDK headers,source/siblings/config/resolvedtools/actual commands are captured, not a fullOS/shared-library image. Literal seven-column CSV,continuations,multiplicities and raw statuses retained; narrow generated-directory normalization does not erase genuine solver variance.

Candidate1 positive parsed, false-post order rejected before analysis. First correction producer matched false-targets metadata/duplicate provider false clauses and stopped after two partial file changes; candidate2 preserved. Second producer restricted extensions but stopped on duplicate identical-contract provider replacement; candidate3 preserved. Both still-rejected zero-goal setups retained. Candidate4 explicitly replaces the unique named prototype and places one false clause after terminates/frame/posts;9 exact changed false files, all positive inputs unchanged. First producer emitted failure to tool output without a separate on-disk stderr log; partial bytes and rejected setup are preserved, not reconstructed historical logs. Initial primary-start preflight rejected closed failed setup before invoking analyzer; later primary4 runs once. Candidate5 copies candidate4 exactly and adds finite fixtures/drivers. Its26 formal parse/strict checks passed; native0 rejected the noRTOS sleep macro expanding a later unistd declaration. Candidate6 moves only three system includes before profile, preserves all formal/native logic/oracles, and checks only the rejected/unstarted native0/1 branches in a fresh2-stage capture. No proof/program rerun for that correction.

Policy31+feature15 passed under contemporaneous capture.
From CycloneTCP run candidate4/replay.py --run FRESH_BASELINE --out FRESH_PRIMARY, candidate6/evidence.py and candidate6/native_replay.py with the same arguments in their own fresh output roots. Wrap each with full_share_freeze.py and exact generatedconfig/Why3/native/WP/runner pins. Portable read-only replay_validator.py accepts explicit --run --primary --evidence --native --out and optional --expect. Full consumed phase asset trees including false C/providers,fixtures,profiles and drivers are bound to their actual freeze; complete schedules require exact2/4field identities. Genuine verdict/status/missing-report and conditional-stage variance is recorded separately.
