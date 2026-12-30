# Repaired MLD Flush/Merge investigation

Local unreviewed submission; reviewed/accepted/certified=false. No production executable/model changes.

Flush empty-report scope: 45/45 independently. Refined Merge mode-change/empty/no-op scope: 1,444/1,444 independently, including 453/453 RTE goals. Active same-mode source lists remain excluded. The initial 2,064-goal timeout and all context/native results remain separate.

Initial schedules:
- primary/ipv6FindSrcAddr: 29/33,RTE10/10
- primary/mldNodeAddSrcAddr: 17/25,RTE15/17
- primary/mldNodeFindSrcAddr: 54/63,RTE10/10
- primary/mldNodeFlushReportRecords: 45/45,RTE16/16
- primary/mldNodeMergeReports: incomplete/missing export;announced[2064]
- primary/mldNodeRemoveSrcAddr: 9/25,RTE7/19
- primary/mldNodeSendCurrentStateReport: incomplete/missing export;announced[1142]
- primary/mldNodeSendStateChangeReport: incomplete/missing export;announced[540]
- primary/mldSendMessage: 13/47,RTE8/16
- primary/netBufferAt: 43/59,RTE15/21
- primary/netBufferGetLength: 24/24,RTE9/9
- primary/netBufferSetLength: incomplete/missing export;announced[369]
- evidence/combined-proofFlushEmpty: 4/4,RTE0/0
- evidence/combined-proofMergeToInclude: 717/717,RTE0/0
- evidence/false-mldNodeFlushReportRecords: 1/2,RTE0/0
- evidence/false-mldNodeMergeReports: 54/62,RTE0/0
- evidence/false-separation-wp: 1/2,RTE0/0
- evidence/modular-proofFlushEmpty: 8/8,RTE0/0
- evidence/modular-proofFlushReadonly: 6/8,RTE0/0
- evidence/modular-proofMergeEmptyAlias: 22/22,RTE1/1
- evidence/modular-proofMergeEmptyInclude: 24/24,RTE0/0
- evidence/modular-proofMergeOtherChanged: 19/19,RTE0/0
- evidence/modular-proofMergeOtherSame: 13/16,RTE0/0
- evidence/modular-proofMergeReadonly: 7/17,RTE0/0
- evidence/modular-proofMergeToExclude: 21/21,RTE0/0
- evidence/modular-proofMergeToInclude: 21/21,RTE0/0

Separate guarded-frame refinement schedules:
- evidence/combined: 97/97
- evidence/false-mldNodeMergeReports: 54/62
- evidence/false-separation-wp: 1/2
- evidence/independent: 1444/1444
- evidence/modular-proofMergeEmptyAlias: 22/22
- evidence/modular-proofMergeEmptyInclude: 24/24
- evidence/modular-proofMergeOtherChanged: 19/19
- evidence/modular-proofMergeOtherSame: 14/16
- evidence/modular-proofMergeReadonly: 8/17
- evidence/modular-proofMergeToExclude: 21/21
- evidence/modular-proofMergeToInclude: 21/21

Controls:13effectiveEva;3effective namedfalseWP;2ineffective records.

Limitations:
- Flush independent45/45 applies only to readable initialized size_t length<=8; context/buffer mayNULL, offset arbitrary includingSIZE_MAX, length mayreadonly. This covers actual no-write early returns only. Every nonempty report is excluded, even structurally valid records. Original actual At/SetLength/CommonSend/checksum/free bodies and nonempty ordinary callers retain their separate incomplete schedules.
- Initial Merge admits recognized0/1 flips; same recognized mode only with both reached source counts initialized zero; changed other modes; same unrecognized mode. Only reached mode/count/counter fields are required. newFilter is unused/NULL on mode changes and same-other paths. No blanket initialization,writability,separation. Readonly zero/no-op inputs and actual typed group.filter aliases are admitted. Active same-mode source lists remain excluded. All four loops are zero-iteration obligations; actual list helpers remain unchanged and independently incomplete, not successful providers.
- The initial four-behavior Merge schedule announced2064goals and timed out withoutJSON. No complete inventory or partition union is claimed. Any guarded-location refinement is a distinct mapped schedule: identical intended domain and Pre-selected writes/posts, separate model-definedness obligations, no complete/disjoint behavior goals and no count aggregation. All field-preservation/termination/frame/From and helper/caller boundaries retain their actual status.
- C/H placement is qualified: Flush has matched private definition/header; Merge public original header remains unchanged while private fallback is removed for complete-group-type placement and exact private provider matches the definition. Original allocator/list/send/checksum/clock/header contracts are retained; the original noRTOS declaration versus actual body and platform model qualifications are not silently repaired.
- Finite modular callers, actual-body Eva/From and saved-context WP are distinct from independent primaries. Readonly static initializer gaps and pruned or Unknown enum2/3 states remain visible. GCC/UBSan numeric enum observations are not a universal proof of every enum representation. Completed caller posts do not close unproved requirements/helper/RTE/model cuts. Strong candidate exclusions are not automatically actual memory defects.
- Native candidate5/fixture correction evidence is finite and separate from any refined annotations:162restricted primary calls/view,15broader primary calls/view,8directhelpers,5separate delegated observer calls,15abort controls.33selected actual definitions and13prefixes measure linkage, not execution coverage. Full-byte comparison cases initialize entire objects;8partial and4readonly Merge cases check only reached fields. Two active group.filter aliases use actual typed subobjects, no struct-overlay alias theorem.
- Native nonempty Flush uses actual allocator/length/checksum/source-error/cleanup, bounded initialized1/2-record0/2-source layouts and a constructed preferred multicast source. Four nonempty calls reach source validation; the larger second repeated report reaches the real contiguous-extent rejection first. No successful hardware/send substitute is used. Eleven excluded downstream services abort with direct controls; one valid-source prefix reaches an exclusion. Native finite reachability cannot repair ineffective formal controls.
- The original repeated28→48 fixture expected both calls to increment source-error statistics. Its failed native1 assertion is preserved. Fresh fixture observations distinguish chunk0(size0) shrink, appended20-byte chunk1, actual At(NULL) on a spanning48-byte payload and unchanged statistics; Flush still resets header/count and caller length8. This is a direct owned-allocation/layout observation, not a production-caller or network failure theorem. Earlier successful native stages and the corrected full run are not combined into coverage totals.
- The native observer delegates to actual mldSendMessage, checks live initialized header/count/logical length, and observes actual four source errors/one spanning rejection. It does not replace allocation/send/free behavior. Payload writes beyond the shrunken logical first-chunk length remain inside the original owned128-byte allocation initialized by the fixture; no general buffer-contiguity or capacity theorem is claimed. New second-chunk payload remains unused by the early error.
- Profile is freshly measured dual-stackMLD, noRTOS/defaultmalloc,8groups/4sources/8cache entries,1536byteblocks/9chunks/payload offset74, MLDmax1024. IPv6 statistics/PMTU/fragment/NDP and EthernetVLAN/VMAN/porttagging enabled; ICMPv6stats/MEMtrace disabled, MLDtrace undefined. Actual volatile clock bindings preserved; no clock initialization bridge or changed feature. UBSan only; noASan or OOM result in this batch.
- All generated closure claims are qualified by the emitted Typed memory hypotheses. WP skips alignment and valid-function-pointer guards; unchanged IPv6 source-list code emits Typed-union warnings, and Add/Remove lack bounded assigns. Those active helper paths are excluded by the zero-iteration scope, not generally repaired or certified. Formal field initialization/preservation does not establish whole-object or padding initialization. Native full-byte checks remain finite captured-ABI observations.
- Full751installed Frama-C/Why3 shares,27856nativeSDK headers,source/siblings/config/resolvedtools/commands are captured. This is not a fullOS/shared-library image. Seven literalCSV fields,continuations,multiplicities and raw statuses retained. Only observed generated builtin-directory fields are normalized; genuine solver/status/missing-report variance remains separate. No Bytes acceptance, model repair, production executable edit or synthetic schedule.

Partial candidate1 stopped on missing predecessor replay path before generator execution. Candidate2 proper generation/source/94setup preserved. Candidate3 added fixtures; first full entry parse rejected multi-assertion comments. Candidate4 is exact unexecuted copy after incorrect expected split-count12 (actual11) assertion. Candidate5 splits11 comment boundaries only;28diagnostics then fixed evidence/native. Native initial drafts/corrections are pre-execution and separately retained. Native1 later refuted the repeated-growth statistics hypothesis; native2 is a separately captured full corrected-observation run, not aggregated coverage. Refined positive/false setup passed; a line-wrapped-requires reader failed after closure. A fresh reader checked exact labels and executed only the previously unstarted substantive command. Generator docstring inherited stale Report/Done wording; actual28file/2contract map is authoritative.

Policy31+feature15 passed under contemporaneous capture.
Run candidate2/replay.py for initial independent schedules; candidate5/evidence.py for initial finite evidence; native-correction1/native_replay.py for fresh native observations. Optional candidate6/unified_replay2.py is separate, never merged with initial schedules. Wrap with full_share_freeze.py and exact generatedconfig/Why3/native/WP/runner pins. Portable read-only readers take explicit fresh phase paths and optional historical expectations, preserving exact identities and genuine variance.
