# IP datagram dispatch handoff

Measured noRTOS IPv4+IPv6 C-only readable initialized pseudoheader-length domain, invalid-family ERROR_INVALID_ADDRESS/no-memory-write behavior. General supported-family safety/effects are not specified closed. Original family helper initialization/separation contracts remain; no silent drop or source-success provider. Actual udpSendBuffer, library and union/alias model gaps remain separate. No public API, delivery or general caller closure.

Reviewed, accepted and certified are false. Zero substantive refinements; no production executable/model changes.

Result `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/result-ip-send-datagram.json` SHA256 `ff3804ae56da3c2b79a77f2dd1ab1ba2e11ab00226759fb8a31074b6366bbec8`.
Annotation patch `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/candidate-ip-send-datagram.patch` SHA256 `bf939db13b052009bd14823ae06ed39495ec942dc11c98f9819914de2d463a81`.

| Schedule | Completed | Valid / goals | RTE valid / goals |
|---|---:|---:|---:|
| pilot/wp-target-original | True | 5 / 9 | 3 / 7 |
| pilot/wp-target-scoped | True | 13 / 15 | 5 / 7 |
| pilot/wp-target-false | True | 13 / 16 | 5 / 7 |
| pilot/wp-target-missing_init | True | 12 / 15 | 4 / 7 |
| pilot/wp-target-missing_valid | True | 12 / 15 | 4 / 7 |
| pilot/wp-target-frame_false | True | 14 / 20 | 5 / 7 |
| pilot/wp-target-invalid | True | 6 / 6 | 0 / 0 |
| pilot/wp-target-posts | True | 1 / 1 | 0 / 0 |
| pilot/wp-target-frame | True | 5 / 5 | 0 / 0 |
| pilot/wp-target-requirements | False | 0 / 0 | 0 / 0 |
| pilot/wp-target-runtime | True | 5 / 7 | 5 / 7 |
| pilot/wp-helper-ipv4SendDatagram | True | 13 / 29 | 11 / 23 |
| pilot/wp-helper-ipv4SendDatagram-requirements | True | 0 / 4 | 0 / 0 |
| pilot/wp-helper-ipv6SendDatagram | True | 11 / 32 | 9 / 21 |
| pilot/wp-helper-ipv6SendDatagram-requirements | True | 0 / 9 | 0 / 0 |
| pilot/wp-helper-ipv4SendPacket | False | 0 / 0 | 0 / 0 |
| pilot/wp-helper-ipv4SendPacket-requirements | False | 0 / 0 | 0 / 0 |
| pilot/wp-helper-ipv6SendPacket | False | 0 / 0 | 0 / 0 |
| pilot/wp-helper-ipv6SendPacket-requirements | False | 0 / 0 | 0 / 0 |
| pilot/wp-helper-netBufferGetLength | True | 24 / 24 | 9 / 9 |
| pilot/wp-helper-netBufferAt | True | 25 / 39 | 13 / 19 |
| pilot/wp-helper-ipv6GetPathMtu | True | 17 / 18 | 6 / 7 |
| pilot/wp-helper-ndpFindDestCacheEntry | True | 27 / 31 | 7 / 7 |
| pilot/wp-helper-ipv4AddRouterAlertOption | True | 10 / 22 | 7 / 14 |
| pilot/wp-helper-ipv6FormatHopByHopOptHeader | True | 17 / 39 | 14 / 31 |
| pilot/wp-helper-swapInt16 | True | 2 / 2 | 0 / 0 |
| pilot/wp-helper-swapInt32 | True | 2 / 2 | 0 / 0 |
| pilot/wp-helper-osGetSystemTime | True | 1 / 1 | 1 / 1 |
| pilot/wp-caller-udpSendBuffer | False | 0 / 0 | 0 / 0 |
| pilot/wp-caller-udpSendBuffer-requirements | True | 10 / 50 | 0 / 0 |
| pilot/wp-fixture-invalid | True | 20 / 29 | 0 / 0 |
| pilot/wp-fixture-sparse | True | 13 / 34 | 8 / 13 |
| pilot/wp-fixture-headers | True | 13 / 30 | 8 / 13 |
| pilot/wp-fixture-full | True | 10 / 26 | 0 / 0 |
| pilot/wp-fixture-callers | True | 2 / 21 | 0 / 0 |
| combined/invalidSparse-target | True | 2 / 2 | 0 / 0 |
| combined/invalidSparse-caller | True | 0 / 2 | 0 / 0 |
| combined/v4MtuSparse-target | True | 7 / 7 | 0 / 0 |
| combined/v4MtuSparse-caller | True | 0 / 2 | 0 / 0 |
| combined/v6MtuSparse-target | True | 7 / 7 | 0 / 0 |
| combined/v6MtuSparse-caller | True | 0 / 4 | 0 / 0 |
| combined/udpMtu4-target | True | 7 / 7 | 0 / 0 |
| combined/udpMtu4-caller | True | 1 / 3 | 0 / 0 |

Schedules overlap. Independent/combined/failed-export, helper/caller/control, finite From and native scopes cannot be summed into a certificate. Missing/failed/empty exports remain nonpositive.

Captured policy31/feature15 passed. Sealed 4585 assets / 4429 raw files / 31 input manifests / 39 reports; 35320 prior hashes verified.

Final continuation is in tmp/ip-send-datagram/PUBLICATION_CONTINUATION02_MAP.json; initial failed sequence PUBLICATION_PLAN.json remains historical. use explicit phase/setup/baseline paths for a fresh read-only validator, never historical solver substitution.

This is a private source-bound investigation of core/ip.c:ipSendDatagram:1. Reviewed, accepted and certified remain false. Functional dispatch/result, memory/frame/dependency, reached buffer/header effects and caller contracts only; no authenticity, security, randomness, cryptographic or network-delivery property. Repaired source snapshot and fresh baseline are used without prior saved states or helper certificates. Production bodies, public headers, models and feature configuration are unchanged.

The C-only candidate has four global requirements: pseudoHeader nonNULL, object-pointer, readable length and initialized length. Its invalid behavior returns ERROR_INVALID_ADDRESS and writes no memory. Unsupported-family inputs preserve unused NULL interface/buffer/ancillary, readonly length, sparse union bytes and unused-argument aliases. It has no unconditional supported-family validity/separation guarantee. Supported-family NULL interface/context/buffer/ancillary controls are NOT excluded by those global length-only requirements. Whole union/padding initialization is not required merely to enter an invalid path. C-only placement is a deliberate scope choice, not a header completeness obstruction; no matched public-API adoption is claimed. Terminates-false/exits-true match the unchanged public declaration and do not prove termination.

Independent complete schedules, selected behaviors/posts/frames/call requirements/RTE, actual helper proofs, actual udpSendBuffer caller obligations, finite Eva From/assigns and source-based combined schedules are distinct and often overlap. Never add them into a certificate. A successful process, real nonempty JSON schedule, exact goal/behavior plus function/property identities and strict passed/valid agreement are needed for completed proof classification. Empty, failed, missing and timed-out exports remain nonpositive diagnostics. Preserve all seven CSV fields, literal physical-line reconstruction, recognized behavior continuations and duplicate multiplicity. Raw Unknown and Invalid-or-unreachable rows are not relabeled Invalid proofs.

Measured initial setup enables IPv4/IPv6, statistics, fragmentation, IPv6 PMTU/NDP and Ethernet/VLAN with noRTOS. Relevant trace levels are measured off; absent feature macros are not invented explicit-zero definitions. Real IPv4 updates system/interface counters and identification before length/MTU rejection. Real IPv6 updates counters, reads length, then PMTU/cache state. An error is not an untouched-frame guarantee: actual Router Alert helpers can write4/8 option bytes before subsequent base-header rejection. Unsigned offset subtraction, header addition, PMTU cap, first/last cache hit and actual reread order are retained; no inferred preservation under arbitrary aliases, callbacks or resource changes.

Actual formal translation units are IP, IPv4/IPv6 send, IPv4/IPv6 misc, PMTU, NDP cache, NetBuffer, Ethernet, NIC, endian, noRTOS and UDP. The precise omitted generated interface/strategy files and hashes are in the phase profile. Original mapper declarations remain in formal; actual two multicast C/H units were added only to native closure after a preserved linker failure. Every original helper C/H/loop specification is retained; no provider success, initialization bridge or assumed loop result. Standard libc contracts are captured assumptions, not independently proved C implementations. Actual noRTOS malloc/free wrappers and finite native allocations do not establish persistent resource availability, ownership or libc implementation identity.

Eva's sparse IPv4 MTU and short-header contexts reach actual error returns and counter/id writes. NetBufferGetLength's exact_sum invariant/post can remain Unknown without pruning these observed paths. Sparse IPv6 cache-miss context is cut by the original ipv6GetPathMtu all-slot pathMtu initialization requirement despite unused miss fields; retain it as nonpositive, with actual native sparse observations separate. Real UDP no-header/IPv4/IPv6 contexts must be judged by their own reached exits and alarms, including NetBufferAt pointer/range/From and helper initialization cuts. Full-object memset fixtures are explicit finite alternatives, not bridges for sparse inputs. NetBuffer1 casts, unions, packed headers, pointer provenance and source/output aliases retain model/compiler qualifications.

Typed-union warnings, skipped alignment/function-pointer checks, unspecified helper effects, model-generated hypotheses, unproved cuts and partial interfaces remain limits even for completed selected schedules. The false-post control is useful only when its own target has a non-bottom scalar exit, the named source-bound alarm is observed, and all reached requirements are established; a caller exit or absence of warnings is insufficient. Missing-initialization, missing-validity and false-frame controls have distinct outcomes and may be masked by earlier Unknown alignment/initialization cuts. No additional requirements are added to force those controls or positive cases through.

Native-only closure uses actual IP/family/options/PMTU/cache/buffer/endian/noRTOS and multicast mapper bodies. There is no ordinary UDP native caller. Exactly nine type-checked abort-only link wrappers exclude fragmentation and Ethernet/NIC/ARP/NDP forwarding backends; direct controls and two reached-fragmentation controls are separate. No wrapper returns a successful result. Native symbol presence/absence, exact type assertions and original/scoped preprocessing identities are checked, without claiming exhaustive runtime/library identity.

The first compiler/link-only run failed on missing actual multicast mapping definitions after235commands; no program ran. Added original multicast C/H files then produced exactly four unsuppressed strict errors: ipv4FindSrcAddr at ipv4_multicast.c:1153 and ipv6FindSrcAddr at ipv6_multicast.c:1072, in each view. The corrected native build permits only those exact sign-compare diagnostics on their two objects and retains the warnings; every additional diagnostic is rejected. Fresh284-command compile/link/symbol preparation succeeded with no runtime cases. Formal views and fixture bytes were unchanged. Native runtime outcomes are recorded separately and must not be inferred from this preparation.

Native observed four original/scoped plain/sanitized runs each contained1368 matrix cases, including64 option writes before header errors,20 invalid/unused-alias cases,2 sparse MTU cases and1 readonly invalid input. All330commands completed with8,749stable captured inputs/all751shares;60actual-M sets before/after and30 original/scoped preprocessing identities passed. Pseudoheader size48 and length-field size8 were printed by each actual run. The independent enumeration uses actual family header widths, valid offset<=length combinations, MTU below/equal, IPv6 miss/first/last cache hit/cap, zero/max counters/id and Router Alert on/off. No full packet/transmit success was exercised. Actual results are bound to stdout, status, buffer-byte oracle and source hashes. All42 sanitizer/assertion/abort controls returned expectedSIGABRT. First faults: NULLpseudoheader at originalIP:82 (scopedIP:90); mode2 READ8 starts at allocationoffset0 and straddles1byte (reported region address is allocation+1); mode3 READ8offset0 in a freed48byte object. NULLinterface/context faults occur at IPv4:1570, NULLbuffer at netBufferGetLength:400, and NULLancillary at IPv4:1612. Those UBSan member-access diagnostics report no access width. Three false assertion controls bind exact fixture lines63,64,66; eleven exclusion controls perview comprise two reached fragmentation and nine direct backend calls. Actual raw source/hash/line and geometry are preserved separately for each view. NULL/undersized/freed storage observations are local memory-domain controls, not ordinary valid-input defects or portable provenance theorems. First fault source, actual diagnostic width and allocation/address geometry are recorded without inferring access widths from source alone.

All751 installed share files, actual source/config/task/generated-view inputs, eight resolved executables and consumed actual GCC-M headers are captured before/after phases. Actual-M coverage is not exhaustive SDK/toolchain/runtime capture. Initial formal native dependency subset52 stays tied to original views/fixture; corrected native subset60 uses the new native-only views and the identical fixture. First discovery is qualified as discovery; repeated header and subsequent execution inputs are captured. One analyzer/prover, fixed90s wall and1s prover/par1, no Bytes, no limit escalation, no saved-state reuse. Prospective successors remain separate until this handoff is sealed. No new production defect is claimed from incomplete formal or invalid-memory controls.

Formal initial75commands closed with10,541stable inputs/all751shares:40Eva,29nonempty completedWP,1empty requirement selector and5timeout/noJSON schedules. Full scoped13/15,RTE5/7; selectedinvalid6/6zeroRTE,posts1/1,frames5/5 overlap. Original5/9,RTE3/7. False13/16; missinginit12/15 andmissingvalid12/15; falseframe14/20. Empty target-requirement selector is nonpositive. Five90s/noJSON runs announcedIPv4packet206/requirements70,IPv6packet194/requirements76,UDPcaller116. Selected UDPcaller requirements10/50 retain actual target-call nonNULL/length-initialization Unknown and object-pointer/readability Partially proven CSV rows; individual selected valid goals do not replace these report statuses. Finite fixture invalid20/29,sparse13/34,headers13/30,full10/26,callers2/21 remain separate modular scopes. Two remaining dispatcher RTE terms are formed IPv6 member-pointer object property and local returned error initialization, not another length read. No initialized-return bridge/refinement was added. Formal and native captures are closed. Captured reader-selfcheck02 passed against the final Python readers, with exact source-bound multiline parsing controls and independent formal/setup/native/preparation checks. These are read-only postprocessing results; they do not discharge open proof goals. Publication requires successful captured validation and first captured31policy/15feature tests before sealing.

Combined01 failed all8commands at Eva report export with exit125, no JSON and no WP schedule because nested eva directories were absent. All raw failures and stable12,429input capture are retained. Combined02 changes only private common.run directory creation; argv differs only output paths, source/contracts/limits unchanged. No independent WP/native rerun or state loading. Reader-selfcheck01 failed on the actual unquoted two-line NIC quantified preconditions; stable16,433input capture retained. Separate captured inventory70CSV/160fragments identifies exactly two formulas at NIC:57/61 and their Ethernet:523 call requirements. Fresh reader03 accepts only these exact source-hash/line/function/formula-bound continuations in addition to prior behavior lists, preserves all seven fields/newlines/duplicates and reconstructs raw bytes; no report edits or status substitution.

Combined02 closed all8source-based Eva-to-WP invocations with12,429stable inputs/all751shares. InvalidSparse target2/2 contains only default/vacuous termination and exit goals; the caller0/2 remains open. IPv4 sparse, IPv6 sparse and actualUDP-MTU target schedules each7/7 contain two such default goals plus five invalid-family frame obligations inactive on their supported-family paths. The sparseIPv6 source context is additionally pruned. Their caller schedules respectively0/2,0/4,1/3 remain separate; the one UDP caller success is a termination obligation, not dispatch safety. Every combined schedule has zero RTE goals. No combined count is used to fill the independent two open dispatcher RTE goals or the five missing full schedules. The failed combined01 reports remain missing; its console observations are diagnostics only.

Read-only reader-selfcheck02 captured16,433 inputs/all751shares and completed formal75/native330/setup287 audits. Its generated parser fixtures are reader tests, not analyzer reports: exact duplicate valid quantified records preserve multiplicity/literal bytes, while changed formula/function/source line, extra tabs, repeated continuation and changed quantifier prefix reject. The older failed reader and separate70CSV/160-fragment inventory remain immutable. Final-drafts04 changes documentation only; all Python bytes are identical to the captured selfcheck03 reader set.

Publication01 expectations and validation completed, then the test input gate stopped before any test execution. Validation had captured its task-local outer launcher results-progress.json and validation/command.log; outer status and summary stdout changed those two metadata files after the stable before/after interval. Exact old/current hashes and producers are retained in POSTPUBLICATION_METADATA_QUALIFICATION.json; no source/model/report/native input changed, and no old bytes are restored. Historical validation01 is explicitly qualified, while fresh validation02 uses the same fixed proof/native evidence and an external orchestration directory. The continuation reuses the already completed expectation file and runs validation02, the first actual captured tests, seal and postseal. No analyzer/native repetition. This qualification is optional and narrowly checked for a portable fresh validator; it is not an allowed source-integrity exception.
