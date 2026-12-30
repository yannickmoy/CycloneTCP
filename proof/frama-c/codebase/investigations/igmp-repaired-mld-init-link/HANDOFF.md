# Repaired snapshot: MLD Init and LinkChangeEvent

Local self-reviewed investigation; reviewed/accepted/certified=false. No production executable/model changes.

Independent Init44/50 and Link96/102 remain partial. Stop4/4,Delete4/4,Status21/21 close their exact fresh scopes; Flush76/77 retains an open preservation cut. Actual Join and ordinary wrappers remain separate incomplete functional obligations.

Domains:
- profile: Actual IPv6+MLD enabled,8 multicast groups/4 source slots/noRTOS; MLD_TRACE_LEVEL undefined. Original trace-less Delete body is selected by this captured profile; no logging replacement or feature change.
- Init: Writable embedded mldNodeContext; readable initialized parent netContext pointer, which is copied and never dereferenced. NULL NetContext value allowed. No blanket interface/context initialization or stack-object separation required. Complete containing NetInterface used by finite fixtures; field-pointer formation remains an independent Typed obligation.
- Init posts: Direct attachment/version/timer.running field initialization and memset-derived state/count values. Whole embedded context frame is claimed, but whole-object or padding initialization is not. Six independent Init obligations remain open, including byte-model initialization and memset destination validity.
- Link: Readable containing context; initialized state in all8 rows. Only old-active rows require initialized filterMode and only INCLUDE requires initialized filter.numSources. Only reset fields of old-active rows require write permission; mode and3 timer.running fields always writable. Old counters/flags/timer payloads/address/source arrays/netContext/interface may remain unused and uninitialized. Arbitrary unsigned filter counts, including UINT_MAX, are only zero-tested, not array extents here.
- Link posts and frame: Prestate guarded selectors: inactive remains NON_LISTENER; active INCLUDE with zero filter count is removed by actual Flush/Delete; other active rows become INIT_LISTENER. Active reset fields become0/false. Conservative named-field frame spans all8 rows; not a minimal-byte frame. Predicate/base/conditional-location well-definedness remains model-qualified.
- helpers: Fresh actual Stop/Delete restricted field contracts. Original GetGroupRetransmitStatus contract/body unchanged and independently checked. Flush changes valid(context) to valid_read(context) plus guarded writable deletion states, retaining every other original clause and exact loop. Its prefix-preservation cut remains open; passing dependent target goals are conditional, not a closed helper chain.
- declarations: Init definition and private provider declaration after complete types match exactly. Original public mld_node.h fallback retained because NetInterface is incomplete in the core/net.h include cycle; ordinary callers do not receive an installed public Init contract. Link,Stop,Delete,Flush private C/H clauses match. No core header/preprocessor alteration.
- ordinary callers: Actual mldInit and mldLinkChangeEvent separately scheduled. mldInit actual IPv6 Join independently included with original contract/body; join/allocation/callback effects remain open. Native executes2 actual common Link contexts per view, not common Init or hardware. Modular finite and saved-Eva target schedules remain distinct.

Exact schedules:
- primary/ipv6JoinMulticastGroup: 29/40, RTE 23/28
- primary/mldInit: 5/9, RTE 3/4
- primary/mldLinkChangeEvent: 2/18, RTE 0/1
- primary/mldNodeDeleteGroup: 4/4, RTE 1/1
- primary/mldNodeFlushUnusedGroups: 76/77, RTE 19/19
- primary/mldNodeGetGroupRetransmitStatus: 21/21, RTE 10/10
- primary/mldNodeInit: 44/50, RTE 15/17
- primary/mldNodeLinkChangeEvent: 96/102, RTE 26/26
- primary/netStopTimer: 4/4, RTE 1/1
- evidence/combined-mldNodeInit: 2/2, RTE 0/0
- evidence/combined-mldNodeLinkChangeEvent: 31/37, RTE 0/0
- evidence/false-mldNodeDeleteGroup: 0/1, RTE 0/0
- evidence/false-mldNodeFlushUnusedGroups: 0/1, RTE 0/0
- evidence/false-mldNodeGetGroupRetransmitStatus: 0/4, RTE 0/0
- evidence/false-mldNodeInit: 0/1, RTE 0/0
- evidence/false-mldNodeLinkChangeEvent: 0/1, RTE 0/0
- evidence/false-netStopTimer: 0/1, RTE 0/0
- evidence/false-separation-wp: 5/6, RTE 0/0
- evidence/modular-proofDelete: 4/4, RTE 0/0
- evidence/modular-proofFlushBusy: 11/11, RTE 0/0
- evidence/modular-proofFlushReadonly: 3/10, RTE 0/0
- evidence/modular-proofFlushRemove: 11/11, RTE 0/0
- evidence/modular-proofInitNullStack: 10/10, RTE 0/0
- evidence/modular-proofInitStackPointer: 6/6, RTE 0/0
- evidence/modular-proofLinkExclude: 19/19, RTE 0/0
- evidence/modular-proofLinkInactive: 19/19, RTE 0/0
- evidence/modular-proofLinkIncludeEmpty: 19/19, RTE 0/0
- evidence/modular-proofLinkIncludeNonempty: 18/19, RTE 0/0
- evidence/modular-proofStatusAllow: 7/7, RTE 0/0
- evidence/modular-proofStatusPositive: 7/7, RTE 0/0
- evidence/modular-proofStatusZero: 7/7, RTE 0/0
- evidence/modular-proofStop: 4/4, RTE 0/0

Controls: 19 source-bound effective Eva records, 7 named false WP rejection records, 2 ineffective records. Exact alarms/source rows/own-target return states and all ineffective outcomes are in the result.

Native each view:563 direct primary (18 Init,545 Link),203 direct helpers,2 actual common Link and7 assertion aborts. Full initialized byte-frame inputs are distinct from partially initialized and readonly named-field fixtures. No native common Init/Join/hardware claim.

Limitations:
- No complete Init/Link or general helper/caller certificate. Passing target goals may depend on unresolved Flush or other consumed helper obligations; independent, combined and modular counts are not added.
- Typed libc byte/struct initialization, pointer-value/formation, frame and loop-preservation gaps remain; no initialization bridge, fabricated provider or Bytes acceptance.
- Unused pointer/field domains are expressed without blanket separation or initialization, but finite fixtures use real complete containing C objects. They do not prove arbitrary pointer-cast/provenance, effective-type or padding properties.
- Native original/candidate each563 direct primary calls (18 Init,545 Link),203 direct helpers,2 ordinary Link calls and7 false assertion aborts. Selected7 definitions are linkage selections, not universal execution coverage; nested calls are not dynamically counted.
- Native ASan+UBSan uses actual exact preprocessed selected definitions and full compile flags. No observers, backend replacement or synthetic success. Sanitizers do not prove absence of all uninitialized reads; partial fixtures inspect only named initialized fields.
- Original mldNodeFindSrcAddr signed/unsigned warning remains a strict whole-TU diagnostic. Selected native definitions compile without warning exceptions; fixture unused-annotation-variable syntax exceptions are separate.
- Named false/missing controls are effective only with intended source/first-alarm/target-exit evidence. Unknown, earlier-cut, missing-CSV or pruned cases remain ineffective; native aborts do not repair formal control gaps.
- Actual public fallback versus private Init provider is not public declaration propagation. Ordinary mldInit/Join and mldLink results preserve their own open cuts.
- Full source/sibling/model/native-header roots and resolved tools/config/templates/runner are frozen. This is not a complete OS/shared-library image. Raw seven-column rows and multiplicities retained; only exact generated builtin-directory fields normalized separately from genuine status variance.

No substantive refinement. Baseline/35 source profile parses and29 finite-fixture diagnostics remain distinct from all real schedules. Five new specs: Init private declaration only after complete types (original public fallback retained), Link and three minimal actual helpers matched C/H. Original GroupStatus and Flush loop remain source-bound fresh obligations.

Policy31+feature15 tests passed under contemporaneous capture.
candidate1 replay.py/evidence.py/native_replay.py --run fresh-baseline/run --out fresh-phase, wrapped by full_share_freeze.py with generated config/Why3/WP/native templates and actual runner source. Read-only replay_validator.py takes explicit --run/--primary/--evidence/--native/--out and optional --expect. Exact schedule/argv/CSV keys enforced; genuine solver/status/missing-report variance recorded separately.
