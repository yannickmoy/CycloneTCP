# MLD source-list Add/Remove on repaired snapshot

Local worker submission: reviewed/accepted/certified=false. No main executable/model changes.

Fresh independent target/helper schedules are listed below. Open comparison, initialization, helper and loop/frame obligations prevent general closure. Saved-Eva contexts and modular finite callers are separate evidence and are never added to independent totals.

Domains:
- profile: IPv6+MLD enabled,4 source slots/8 groups/robustness2/noRTOS; native layout16-byte packed address,20-byte entry,84-byte list. No feature disabled.
- common: Readable containing list, initialized count0..4, initialized16 address bytes for every active entry; inactive suffix counters/addresses and unused active counters remain uninitialized. This is stronger than valid early matches with malformed count/unused suffix.
- Add: Input16 bytes always readable/initialized. Duplicate and full-absent may use readonly list. Append requires writable count and selected row, and exact self-copy or disjoint address object (partial overlaps excluded). Prestate selector/frame and copied address posts; no blanket list separation.
- Remove: Count0 admits NULL source and readonly list. Positive count requires readable initialized address. Absent readonly list admitted. On first match only count/destination rows writable; only copied source counters initialized. Query may alias shifted list storage; selected index and shift posts evaluated in Pre. Conservative active-row assigns, no minimal-byte frame theorem.
- helpers: Original MLD Find exact C/H contracts, original loops and compare_bridge assertion retained. Fresh independent helper results may remain open and are not assumed as completed certificates. IPv6 Find public header has bare prototype; actual C-only contract has preconditions/assigns/termination, no functional return post. Modular caller weakness remains. Actual memcmp modeled, no body-level libc theorem.
- ordinary: Actual same-mode Merge INCLUDE/EXCLUDE caller and IPv6 Find bodies are used in native; finite formal ordinary INCLUDE context separate. Source Merge fallback effects/termination remain unresolved. No general Merge protocol theorem.

Exact schedules:
- primary/ipv6FindSrcAddr: 29/33, RTE 10/10
- primary/mldNodeAddSrcAddr: 70/93, RTE 12/17
- primary/mldNodeFindSrcAddr: 54/63, RTE 10/10
- primary/mldNodeMergeReports: incomplete/missing export; announced [1078]
- primary/mldNodeRemoveSrcAddr: 47/91, RTE 11/19
- evidence/combined-mldNodeAddSrcAddr: 29/35, RTE 0/0
- evidence/combined-mldNodeRemoveSrcAddr: 21/42, RTE 0/0
- evidence/false-ipv6FindSrcAddr: 0/2, RTE 0/0
- evidence/false-mldNodeAddSrcAddr: 0/3, RTE 0/0
- evidence/false-mldNodeFindSrcAddr: 0/2, RTE 0/0
- evidence/false-mldNodeRemoveSrcAddr: 0/2, RTE 0/0
- evidence/false-separation-wp: 13/14, RTE 2/2
- evidence/modular-proofAddDuplicate: 12/14, RTE 1/1
- evidence/modular-proofAddEmpty: 11/15, RTE 0/0
- evidence/modular-proofAddFull: 6/12, RTE 0/0
- evidence/modular-proofAddSelf: 12/14, RTE 1/1
- evidence/modular-proofFindEmpty: 9/9, RTE 0/0
- evidence/modular-proofIpv6FindEmpty: 2/3, RTE 0/0
- evidence/modular-proofRemoveAbsent: 5/11, RTE 0/0
- evidence/modular-proofRemoveDuplicates: 10/14, RTE 1/1
- evidence/modular-proofRemoveEmpty: 9/12, RTE 0/0
- evidence/modular-proofRemoveFirstAlias: 10/15, RTE 1/1
- evidence/modular-proofRemoveLast: 10/13, RTE 1/1
- evidence/modular-proofRemoveReadonlyEmpty: 3/11, RTE 0/0

Controls: 12 effective source-bound Eva records, 5 named false WP rejection records, 5 ineffective records. First failing alarm, literal source row, own-target return states and all Unknown/missing outcomes are retained. Native assertion aborts remain separate.

Native original/candidate each:1020 direct primary calls (1018 within intended bounded domain and2 malformed-count early-duplicate observations),515 direct actual helpers,2 actual Merge callers and5 false assertions. Exhaustive finite vectors cover484 Add and484 Remove calls over0..4 entries/3 address IDs/4 queries;20+20 aliases; partial and readonly inputs; source counter extremes. Duplicate removal is first-match-only. Complete initialized objects support whole-byte frames; partial objects support only named initialized-field checks. These are finite captured-ABI sanitizer observations, not protocol or all-input closure.

candidate1 baseline guarded domains; candidate2 conservative exact-self/disjoint Add copy domain, unexecuted false-placement error; candidate3 exact matched false Add placement. setup2 twelve negatives all parsed default CASE0 due wrong macro selector; setup3 separately parses actual CASE0..11. Every historical byte/capture retained, no substantive schedule rerun.

Typed/no-filter-init with unchanged libc models and source-helper assertions. All751 installed share files plus native SDK header roots captured; exact resolved native dependency aliases bind equal hashes. Full-build-flags PP feeds actual selected .i compilation. Not a complete OS/shared-library image.

Policy31+feature15 tests passed under contemporaneous capture. Actual native helper signed/unsigned warnings remain strict failures; only those selected helper units use a nonfatal sign-compare exception for runtime linkage. Target and Merge selected units have strict checks without warning exceptions.

candidate3 replay.py/evidence.py/native_replay.py --run fresh-baseline/run --out fresh-phase, each wrapped with full_share_freeze.py and exact generated config/Why3/WP/native templates. Portable read-only replay_validator.py accepts explicit --primary/--evidence/--native/--run, optional --expect. Exact identities/argv/CSV keys enforced; genuine solver/status/missing-report variance recorded separately.
