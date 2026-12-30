# Repaired IPv6 AddPrefix/AddDefaultRouter investigation

Local unreviewed submission; reviewed/accepted/certified=false. No production executable/model changes. No general API closure. Initial candidate has a disproved width post; final candidate fixes it without narrowing the accepted input lengths.

Schedules:
- primary/ipv6AddDefaultRouter: 44/73, RTE 18/31
- primary/ipv6AddPrefix: 50/100, RTE 24/46
- primary/ipv6CompPrefix: 45/49, RTE 18/18
- primary/osGetSystemTime: 1/1, RTE 1/1
- evidence/combined-proofPrefixActive-ipv6AddPrefix: 24/48, RTE 0/0
- evidence/combined-proofRouterActive-ipv6AddDefaultRouter: 24/34, RTE 0/0
- evidence/false-ipv6AddDefaultRouter: 0/1, RTE 0/0
- evidence/false-ipv6AddPrefix: 0/1, RTE 0/0
- evidence/false-separation-wp: 5/15, RTE 5/6
- evidence/modular-proofPrefixActive: 1/8, RTE 0/0
- evidence/modular-proofPrefixAlias: 2/9, RTE 1/1
- evidence/modular-proofPrefixLong: 6/15, RTE 5/6
- evidence/modular-proofPrefixPrecedence: 1/8, RTE 0/0
- evidence/modular-proofPrefixQuiet: 6/15, RTE 5/6
- evidence/modular-proofPrefixZero: 3/8, RTE 0/0
- evidence/modular-proofReadonly: 3/14, RTE 0/0
- evidence/modular-proofRouterActive: 1/8, RTE 0/0
- evidence/modular-proofRouterFirst: 3/9, RTE 1/1
- evidence/modular-proofRouterQuiet: 6/15, RTE 5/6
- filter/combined-proofPrefixActive-ipv6AddPrefix: 25/48, RTE 0/0
- filter/combined-proofRouterActive-ipv6AddDefaultRouter: 25/34, RTE 0/0
- filter/false-ipv6AddDefaultRouter: 0/1, RTE 0/0
- filter/false-ipv6AddPrefix: 0/1, RTE 0/0
- filter/independent-ipv6AddDefaultRouter: 55/73, RTE 26/31
- filter/independent-ipv6AddPrefix: incomplete/missing export; announced [100]
- filter/modular-proofPrefixActive: 1/8, RTE 0/0
- filter/modular-proofRouterActive: 1/8, RTE 0/0
- inline/combined-proofPrefixActive-ipv6AddPrefix: 40/54, RTE 0/0
- inline/combined-proofPrefixWrap-ipv6AddPrefix: 40/54, RTE 0/0
- inline/combined-proofRouterActive-ipv6AddDefaultRouter: 23/33, RTE 0/0
- inline/false-ipv6AddDefaultRouter: 0/1, RTE 0/0
- inline/false-ipv6AddPrefix: 0/1, RTE 0/0
- inline/false-separation-wp: 7/15, RTE 5/6
- inline/independent-ipv6AddDefaultRouter: 61/96, RTE 19/32
- inline/independent-ipv6AddPrefix: 118/188, RTE 41/72
- inline/modular-proofPrefixActive: 3/8, RTE 0/0
- inline/modular-proofPrefixWrap: 3/8, RTE 0/0
- inline/modular-proofRouterActive: 3/8, RTE 0/0

Controls: 23 effective Eva; 2 named false WP; 8 ineffective records.

Scope and limitations:
- Fresh actual AddPrefix and AddDefaultRouter guarded first-match/first-free domains, not a general API certificate. Review/acceptance/certification flags remain false. All partial target proofs remain conditional on open invariant/callee/model obligations; neither a successful goal nor a finite saved context discharges the whole contract.
- Initial candidate contains an incorrect selected_fields post: uint8_t prefixLen==uint_t length. Actual assignment truncates, and lengths above255 are admitted by the candidate. This is a specification error, not a confirmed executable defect. All initial/filter schedules remain historical diagnostics; earlier successful caller goals consume that unresolved incorrect generic contract. Candidate3 corrects only that relation to (uint8_t)length without narrowing accepted requirements.
- Separate actual-body wrap witness per original/candidate executes128,129,255,256,UINT_MAX and stores128,129,255,0,255; two mismatches to old post and one actual-call old-post assertion abort/view. Uses previously frozen actual native objects under its own capture, no replacement implementation. Inputs above128 are outside ordinary validated NDP prefix-option scope; no public network bug claim.
- Prefix active match takes precedence over earlier free; inactive permanent flags choose first eligible free slot. Length0 comparison returns TRUE without payload read, >128 FALSE without payload read. A selected free slot still copies the full prefix for either length. Permanent selected rows avoid writes. Only reached states/addresses are initialized; suffix after first match may be unused. Readonly exhausted cases and NULL input where unused are admitted.
- Router follows first active16byte equal address, else first free lifetime0/nonpermanent row. Selected nonpermanent copies address, lifetime uint16*1000, preference then real volatile timestamp. Later-row unused fields remain guarded. No actual lock/network/backend/state-change callback is reached in either body.
- Prefix lifetime conversion uses special UINT32_MAX→INFINITE_DELAY and strict t<MAX_DELAY/1000 multiplication, otherwise MAX_DELAY. Threshold itself clamps; this is not min(t*1000,MAX_DELAY). Flags retain arbitrary bool_t values. Prefix field width and original source ordering are preserved.
- Initial actual CompPrefix C/H contract independently selected with open memcmp operand/initialization obligations, no complete equality relation. Bare clock1/1 is not an initialized-result/asynchronous-frame theorem. Trusted imported memcmp model remains a library boundary, not a proved libc implementation. Native uses real libc.
- First refinement changes only -wp-no-filter-init to -wp-filter-init and output paths; source, requirements, posts and contexts unchanged. Actual wp-help describes aggressive initialization-hypothesis filtering. Its narrower hypothesis processing is recorded, not assumed soundness or initialized-value bridge. Prefix timeout/noJSON is retained. Plugin binary diagnostic is not retroactively included in all-share captures.
- Second/final refinement retains exact requirements, corrects the width post, strengthens termination/noexit and bounds active frame to selected list field families across the entire table. It adds independently checked first-match/free/progress invariants. No separate unselected-row post or whole padding theorem is claimed. No further refinement follows.
- Actual CompPrefix/clock bodies are inlined in candidate3. Both private CompPrefix C/H contracts are explicitly omitted; original clock C/H already bare. Parsed targets have no residual helper calls or assumed statement contracts, one real volatile systemTicks read each, and all ten original prefix assertions. Ten assertion blocks are not the generated RTE goal count; earlier domains metadata eleven is explicitly corrected without editing history.
- Native selected four actual definitions in three once-retained global/declaration prefixes. This is linkage selection, not universal execution. UBSan/GCC/x86_64 ABI only. Original/candidate native evidence refers to initial view, candidate3 tokens/bodies audited but no second full native matrix is transferred as formal theorem evidence.
- Per initial native view961 target calls:13 quiet/partial/readonly,840 prefix matrix and108 router matrix, plus262 direct CompPrefix calls and3 false/separation aborts. Prefix matrix includes arbitrary lengths/flags, router matrix raw C address states; not all are ordinary NDP protocol states. Actual exact-self and disjoint source/other-row cases do not prove arbitrary partial-overlap/effective-type safety. Candidate lacks a general exact-or-disjoint copy requirement: partial-overlap/model-definedness remains a scope limitation.
- Whole-object native byte frames use captured initialized aggregate representation; no portable object-padding initialization or byte-to-union-word bridge. Whole-TU original ipv6FindSrcAddr sign-compare rejection retained; selected strict units permit only unused-parameter. No fabricated provider/observer/backend behavior.
- Fresh enabledIPv6/NDP/noRTOS profile prefix2/router2/address3, virtual/VLAN/porttag on, MDNS and DHCPv6 off, trace0/no state hook. Other layouts/profiles excluded. Public headers not installed: private target C and late-provider contracts match after complete NetInterface; private header fallback removed. Inline helper omission matches consumed C/H and printed merged definitions.
- Actual NDP ProcessPrefixInfoOption/RouterAdv caller source boundaries are reviewed only. Constructed finite callers, actual-body Eva/From and loaded saved-context target WP are distinct from public/network reachability. MissingJSON, empty/timeout/translation-error schedules never count as proof; inventories are not portfolios.
- Named controls require actual successful Eva exit, first source-bound named alarm, and own nonbottom target return for false posts/separation. Earlier cuts, Unknown or pruning remain ineffective. Named unproved WP false goals count only without model translation failure. Early false witnesses do not establish consistency of the entire active typed domain.
- Typed union/initialization/Hoare hypotheses and unsupported alignment/function-pointer checks retained. No shared executable/model/profile change. All751 installed-share files and27856 nativeSDK headers plus snapshot/siblings/config/resolvedtools/argv captured; not fullOS/shared libraries/plugin image. Literal seven-column CSV, recognized continuations and multiplicities preserved; only observed generated builtin directories normalize. Genuine solver/status/missing-report variance remains separate.
- Preparation history: nonexistent fixture IPV6_LINK_LOCAL_PREFIX corrected to a typed local constant in candidate2 before substantive work; candidate1/setup failure preserved. Reader-only volatile spelling audit failure preserved and corrected from expected qualifier ordering to actual systime_t volatile. No analysis rerun for reader correction. Prior2209-file AddRemove seal unchanged; no new confirmed production repair.

Policy31+feature15 passed under contemporaneous capture.
From CycloneTCP fresh baseline.py then candidate2/replay.py and evidence.py --run BASE --out OUT; native1/native_replay.py; filter1/filter_followup.py --run BASE --primary PRIMARY --evidence EVIDENCE --out FILTER; wrap1/wrap_native.py --native NATIVE --out WRAP; candidate3/inline_followup.py --run BASE --out INLINE. Use frozen exact argv/plans/configs/full-share wrappers. Read-only replay_validator.py accepts explicit --run --primary --evidence --native --filter --inline --wrap --out and optional --expect. No source/contract changes during replay; fresh identity/result variance reported.
