# Repaired MLD Common Init/Link investigation

Local unreviewed worker submission; reviewed/accepted/certified=false. No production executable/model changes.

Init full-table error and Link partial-field reset domains only. Complete scoped CommonLink does not close actual NodeLink/Flush cuts. Broader public callers and initialization/memcmp obligations remain unresolved.

Candidate scope:
- Init: Distinct exhaustion/error theorem: readable containing interface, all8 multicast address byte arrays initialized and each different from both actual AllNodes and actual Unspecified arrays; both global constant byte arrays initialized. No refcount/config/filter/counter/socket/Node-context initialization or writability required. Actual static AllNodes byte0=255 yields OUT_OF_RESOURCES; contract retains conditional INVALID_ADDRESS for abstract global-byte alternatives. No global zero/255 result bridge assumed. NULL interface is excluded because real AllNodes call reaches actual Find.
- Join: Fresh restricted actual helper: readable IPv6 key storage, first byte initialized. Nonmulticast first byte returns INVALID_ADDRESS with NULL/unused interface and other key bytes uninitialized. Multicast requires full initialized key plus readonly fully addressed table, absent key and full table versus actual Unspecified global. It returns OUT_OF_RESOURCES. Result dependency only first key byte is an independent From obligation, no hidden inactive region/base access.
- Find: Fresh no-match helper: readable interface/key, all reached8rows/address bytes and key initialized, every row differs from key. Returns NULL/frame/termination are obligations. Found/duplicate/key-row-alias legitimate calls are outside this helper theorem; broader native observations do not certify them.
- Create: Fresh full-table helper: readable interface and all8address bytes initialized, all rows differ from actual initialized Unspecified global. Key pointer is wholly unused, including NULL; refcount/config/filter metadata uninitialized/stale and readonly storage admitted. NULL return/frame/termination are fresh obligations, not an assumed exhaustion provider.
- Link: Readable containing interface plus original NodeLink partial-field requirements: writable mode/three timer running fields, initialized8states; only active rows need writable reset fields and initialized filterMode, INCLUDE only filter.numSources initialized. Addresses, interface/netContext values, timer payloads and source payloads unused. Active source-count fields are reset before Flush; arbitrary zero/nonzero filter counts (not a source-array extent) allowed. Post selector uses Pre. Header/context alias framing and Typed/From limitations retained.
- Helpers: Five exact previous scoped annotation proposals (NodeInit/NodeLink/Stop/Delete/Flush) selected with current source equality and fresh independent schedules. NodeInit is field-focused, not padding/whole-object initialization. GetGroupRetransmitStatus unchanged and independently scheduled. Fresh restricted Find/Create loops replace broader loop frames only in private view. No proof results inherited.
- Excluded: Successful Init/new/existing membership Update/driver/socket/callback/NodeStateChange paths excluded from Init error theorem. All normal empty-table Init calls outside it. Original netConfigInterface and ipv6LinkChangeEvent bodies are separate ordinary diagnostics consuming these private callee scopes; no general caller closure. Source feature guards enabled, no RTOS,8groups/4sources; no production/model edit.
- Declarations: Three private H fallback contracts removed (mldInit, mldLinkChangeEvent, mldNodeInit), leaving bare declarations due incomplete NetInterface include order; exact C and complete-type provider contracts parsed. Remaining seven new/helper C/H matched; original public headers remain unchanged.

Exact separate schedules:
- primary/ipv6CreateMulticastFilterEntry: 41/53, RTE 17/19
- primary/ipv6FindMulticastFilterEntry: 32/37, RTE 8/8
- primary/ipv6JoinMulticastGroup: 122/123, RTE 27/28
- primary/ipv6LinkChangeEvent: incomplete/missing export; announced [57]
- primary/mldInit: 37/38, RTE 3/4
- primary/mldLinkChangeEvent: 27/27, RTE 1/1
- primary/mldNodeDeleteGroup: 4/4, RTE 1/1
- primary/mldNodeFlushUnusedGroups: 76/77, RTE 19/19
- primary/mldNodeGetGroupRetransmitStatus: 21/21, RTE 10/10
- primary/mldNodeInit: 44/50, RTE 15/17
- primary/mldNodeLinkChangeEvent: 93/102, RTE 26/26
- primary/netConfigInterface: incomplete/missing export; announced [1402]
- primary/netStopTimer: 4/4, RTE 1/1
- evidence/combined-proofInitPartial: 18/18, RTE 0/0
- evidence/combined-proofLinkMixed: 6/6, RTE 0/0
- evidence/false-ipv6CreateMulticastFilterEntry: 0/2, RTE 0/0
- evidence/false-ipv6FindMulticastFilterEntry: 0/2, RTE 0/0
- evidence/false-ipv6JoinMulticastGroup: 8/10, RTE 0/0
- evidence/false-mldInit: 2/3, RTE 0/0
- evidence/false-mldLinkChangeEvent: 0/1, RTE 0/0
- evidence/false-mldNodeLinkChangeEvent: 0/1, RTE 0/0
- evidence/false-separation-wp: 0/1, RTE 0/0
- evidence/modular-proofCreateFull: 4/7, RTE 0/0
- evidence/modular-proofFindMissing: 5/8, RTE 0/0
- evidence/modular-proofInitPartial: 5/10, RTE 0/0
- evidence/modular-proofInitReadonly: 3/10, RTE 0/0
- evidence/modular-proofJoinFull: 4/11, RTE 0/0
- evidence/modular-proofJoinInvalid: 11/11, RTE 0/0
- evidence/modular-proofLinkMixed: 20/21, RTE 0/0
- evidence/modular-proofLinkPartial: 21/21, RTE 0/0
- evidence/modular-proofNodeInit: 7/7, RTE 0/0
- evidence/modular-proofNodeLink: 18/18, RTE 0/0

Controls: 19 effective Eva records; 7 named false WP rejection records; 8 ineffective records. Exact raw source/first-alarm/target-exit bindings retained.

Native per view1092restrictedprimary+190directhelpers+16broaderhelpers,10expectedaborts.12actualdefinitions/6prefixes; no general API/network claim.

Limitations:
- Init theorem is a restricted readonly full-table/absent-AllNodes error domain. All8 row address b arrays and actual AllNodes/Unspecified b arrays initialized; each row differs from both globals. Unused refcount/config/source-list/context/socket metadata need not be initialized or writable. NULL interface is not admitted for actual wrapper: actual AllNodes multicast key reaches Find. NULL interface remains legitimate only in Join invalid-first-byte helper domain.
- Init exact return is conditional on old actual AllNodes.b[0], without assuming an initialized constant bridge. Captured native constant has b[0]=255. Normal empty table, existing membership, successful Create/Update/backend/NodeInit and rollback are excluded. Partial effects on reached successful-membership branches are finite abort-boundary observations only.
- Common Link requires readable containing interface, writable reset fields, initialized8states and only reached active filters/INCLUDE counts. Addresses/source payloads/netContext/interface pointees/timer payloads may remain unused. Count UINT_MAX is admitted only as zero/nonzero field, not traversed source-array extent. Prestate selectors, conditional state deletion and explicit field frames remain model-qualified.
- Independent Init37/38 retains returned-local initialization cut. CommonLink27/27 is conditional on NodeLink93/102 and Flush76/77, not whole-chain closure. Fresh Find32/37/Create41/53 retain actual memcmp operand valid/initialized and no-match/frame obligations; Join122/123 retains initialization. Direct field-initialization NodeInit44/50 is distinct from full-object/padding initialization. Stop4/4/Delete4/4/Status21/21 are exact fresh helper schedules, not imported proof.
- Ordinary netConfigInterface and ipv6LinkChangeEvent both reached100s without final JSON. No zero/missing report is success or complete inventory. Finite modular/actual/saved callers use exact scoped declarations and may retain Unknown entry/loop/From conditions; completed saved schedules do not discharge those prior cuts.
- Actual Eva full-table/readonly callers report unsupported logic memcmp. Some explore Create write/read branches with Invalid-or-unreachable RTEs for readonly entry or NULL unused key; no-slot/From and initialized-address predicates can remain Unknown. These are retained model/precision and pruning cuts, not an actual native memory-defect finding. Saved-context results remain conditional even when their selected target schedules complete.
- Saved Init18/18 and mixed CommonLink6/6 are distinct finite context selections. Their producers retain16selected Unknown Init/Join/Find/Create entry/post/frame/From rows and46selected Unknown CommonLink/NodeLink/Flush entry/loop/post/From rows respectively. No selected Invalid-or-unreachable row in these two producer scopes was observed; other readonly/full-table contexts still contain the invalid/pruned RTE rows described above. No closure transfer from the saved selectors.
- The consumed memcpy/memcmp/union-byte and initialized-return model remains unchanged. No char-region bridge, assumed NULL result, successful callback, installed-model change or Bytes acceptance. Native matching duplicate/firstfree cases are outside restricted Find/Create domains and establish no general contract.
- Three private headers are bare for NetInterface incomplete-type include order: mldInit,mldLinkChangeEvent,mldNodeInit. Exact definition/private-provider contracts were parsed after complete types. Seven other candidate helpers have matched C/H; original bare Find/Create headers receive private specs. Production/public headers remain unchanged; ordinary users do not see an installed completed public contract.
- Five source-identical historical annotation proposals and NodeLink loop were borrowed with exact hashes and independently rerun. They carry no prior result acceptance. Original Find/Create loops are retained in original/metadata; restricted replacements add null-entry invariant/only local loop frame, whose unresolved obligations remain visible.
- Native per view1092restricted primary calls (Init66,Link1026),190directhelpers,16broaderFind/Create calls. Twelve selected definitions/six preserved actual source prefixes indicate selection/linkage, not universal execution. Actual libc and actual IPv6 constants; no observer. Captured GCC/ASan+UBSan aggregate-byte frames and readonly casts are finite ABI observations, not portable effective-type/provenance or whole-API proofs.
- Native10aborts/view comprise1direct Update exclusion,2reached actual Init→Find/Create→Join partial-effect controls,6false-post return controls and1self-separation. Reached controls compare fully initialized whole finite expected frame before abort; no completed successful Init/Update/network/rollback guarantee. Initializing arbitrary raw unused metadata does not make these a protocol-valid membership configuration.
- Control efficacy is independently classified from exact intended source/first alarm and, for false posts/self-separation, own non-bottom return. Earlier cuts/Unknown/pruning remain ineffective; native reached post witnesses do not repair formal control gaps. Candidate-precondition rejection can exclude a legitimate call without establishing a source defect.
- Full751 installed shares+nativeSDK/resolved tools/config/source/siblings frozen contemporaneously, not complete OS/shared-library image. Literal seven-column CSV continuations and multiplicities preserved. Narrow generated builtin-directory normalization retains all other fields; genuine solver/property-status variance recorded separately. No raised limits, model/source/provider repair or substantive refinement.

Candidate1 contracts/loop edits only.68zero-goal source/profile/parse/declaration diagnostics and25merged boundaries verified. Candidate2 copies every candidate1 byte and adds finite caller/control/native fixtures only; four fixture construction loops unrolled into exact stores before diagnostics, original drafts/diff preserved.33fresh zero-goal fixture checks; no executable target/model change.

Policy31+feature15 tests passed under contemporaneous capture.
candidate1/replay.py --run fresh-baseline/run --out fresh-primary; candidate2/evidence.py and native_replay.py for finite evidence. Wrap every phase with full_share_freeze.py and exact generatedconfig/Why3/native/WP/runner pins. Read-only replay_validator.py takes explicit --run/--primary/--evidence/--native/--out and optional --expect. Strict goal/property identities/current argv/native reconstruction enforced, genuine solver/status/missing-report variance preserved.
