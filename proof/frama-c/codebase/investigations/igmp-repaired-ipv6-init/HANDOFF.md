# Repaired IPv6 initialization investigation

Local unreviewed evidence; reviewed/accepted/certified=false. No production/model change.

Schedules:
- primary/ipv6Init: incomplete/missing; announced [88]
- primary/nicGetPhysicalInterface: 36/36, RTE 17/17
- primary/ordinary-netConfigInterface: incomplete/missing; announced [75]
- evidence/combined-proofCycle-nicGetPhysicalInterface: 9/9, RTE 0/0
- evidence/combined-proofPartial-ipv6Init: 4/4, RTE 0/0
- evidence/false-ipv6Init: 0/1, RTE 0/0
- evidence/false-nicGetPhysicalInterface: 0/1, RTE 0/0
- evidence/modular-proofCycle: 4/4, RTE 0/0
- evidence/modular-proofParent: 9/9, RTE 0/0
- evidence/modular-proofPartial: 9/9, RTE 0/0
- evidence/modular-proofPhysical: 9/9, RTE 0/0

Controls: 2 effective Eva, 2 named false WP, 6 ineffective records.

Scope/limitations:
- Primary target is ipv6Init only. The original two-target lifecycle baseline includes ipv6LinkChangeEvent as next-target preparation; no substantive LinkChange proof or native coverage is claimed in this package.
- No NULL early return exists. Domain uses readable containing interface, writable IPv6 context, and initialized/readable reached pointer/count/driver/parent fields from an actual bounded walk. No blanket interface or output initialization requirement. Full size_t MTU range; arbitrary bounded cycles in helper input are permitted. Physical helper predicate additionally requires a readable containing NetContext, separately from its initialized numInterfaces field.
- Actual physical lookup occurs first; full context memset precedes the live selected driver-pointer/MTU read. Pairwise separation of output context, selected pointer cell and selected MTU cell excludes overlapping live-read cells as well as output/read overlap. This is an explicit narrower alias domain, not a proof of all legitimate alias layouts. Prestate logical selection fixes postcondition meaning across writes.
- Fresh helper contract/loop and three ghost assertions replace old whole-table/whole-interface initialization assumptions; independently rerun on actual unchanged C body. Integer-recursive selection and inductive reached relation are definitions, not an initialized-result bridge. Every helper post/loop/termination/RTE cut remains independently accountable.
- Direct writes to linkMtu/router/defaultHop/curHop/echo flags and enabled identification are separate from typed array lifetime and fragment-count zero posts. Real memset calls and installed Typed byte/union model are retained. No inferred whole-object or padding initialization theorem, no Bytes acceptance, and no library-model repair.
- Actual netConfigInterface independent diagnostic retains original broader caller and other helper contracts. Constructed modular/actual-body entries are distinct from production caller coverage. Saved-context WP uses exact producer bytes and is separate from independent WP; no counts are summed. The context frame has no precise From dependency set; only the scalar status has From nothing. From statuses and all seven-column properties/multiplicities remain literal, including Unknown/Dead/Considered valid.
- Native original/candidate each75 primary calls:72 initialized matrix objects with six size_t values,0..3 traversed parents and0..2 extra bound, plus3 partial/readonly driver-context cases. Eight direct bounded-cycle helper calls per view and two false-post aborts per view are separate. No original netConfigInterface or LinkChange native execution. Selection is two exact definitions/two retained prefixes, not universal execution coverage.
- Native uses real libc memset and actual physical helper, UBSan/GCC/x86_64 only. Initialized byte-frame snapshots compare the actual full context representation and unchanged surrounding object bytes. Partial cases read only assigned fields. No successful provider, wrapper or excluded service. Native identity metadata inherited an unused-variable core/net.c exception label, but core/net.c is not selected here: actual strict compile argv use only the unused-parameter exception for both units. Native observations do not establish all alias/provenance/object-layout cases.
- Negative overlap fixture casts the IPv6 context storage to a NicDriver only as a candidate-precondition challenge; it is not portable C effective-type/provenance or native satisfiability evidence. Every formal control requires the intended first source-bound alarm; false posts also require a nonbottom own target return. Unknown, prior alarms, pruning and missing reports remain ineffective; native controls do not transfer formal efficacy.
- Preparation1 stopped at an incorrect generic include-anchor assumption in core/nic.c, leaving a partial candidate and rejected missing-setup invocation. Candidate2 inserts only an annotation-only predicates include after actual debug.h; original files/captures are preserved. Fresh setup2 has34 diagnostics and native syntax4; no executable correction or production change.
- Private target/helper header fallbacks removed, exact late declaration contracts supplied after complete types and checked against definitions/parsed ASTs. No public contract installed. Captured original enabled IPv6/NDP/fragmentation/noRTOS/trace and parent-walk profile retained without feature override.
- Completed WP requires successful exit, nonempty JSON, announced count, unique(goal,behavior) and full4field identity, strict boolean iff Valid. Missing/timeout/translation results are diagnostics. Typed union/alignment and unsupported guard warnings remain visible. Full751 installed-share files and27856 nativeSDK headers, snapshot/siblings/config/resolvedtools/argv are captured, not whole OS/shared libraries/plugin images.
- No confirmed production defect or repair found. Prior788-file HopLimit seal unchanged. Local unreviewed submission; reviewed/accepted/certified=false. Independent/helper/modular/combined/From/native classifications never imply automatic general API acceptance.

Policy31+feature15 passed under contemporaneous capture.
From CycloneTCP fresh baseline.py then candidate2/replay.py and evidence.py, native1/native_replay.py --run BASE --out freshOUT under full_share_freeze.py. Read-only replay_validator.py takes explicit --run --primary --evidence --native --out and optional --expect. Exact fresh source/config/argv required; solver/property variance reported separately.
