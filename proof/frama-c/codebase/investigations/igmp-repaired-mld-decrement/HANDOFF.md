# MLD group retransmit decrement on repaired snapshot

Local worker investigation; reviewed/accepted/certified=false. No production executable/model changes.

Fresh independent target238/238 for positive group counter or bounded zero-group source counters>=2. Actual removal branches and general report callers are excluded, with fresh original-helper diagnostics and finite broader native observations retained.

Domains:
- profile: Actual IPv6/MLD enabled,4 source slots/8 groups/noRTOS; MLD_TRACE_LEVEL undefined. Captured x86_64 uses32-bit int_t and uint_t; profile asserts unsigned0-1 conversion to int_t is-1. This implementation-defined conversion is profile-bound, not a portable C guarantee.
- common: Readable containing MldNodeGroup storage and initialized group retransmitCount; no other context/group/address/state fields initialized by default. No blanket write permission or separation.
- positive: When group retransmitCount>0, only that field must be writable and only it is decremented. Source list counts, addresses and counters unused/uninitialized permitted; even UINT_MAX source counts are allowed because no list scan occurs.
- source branch: When group counter is0, both source counts initialized and<=4; only reached source counters initialized,>=2 and writable. Empty readonly group allowed. Source addresses, inactive rows and other fields unused/uninitialized allowed. Counts preserved and every reached counter decremented exactly1. Actual reverse loops and call sites unchanged.
- excluded legitimate classes: Any zero-group call with reached source counter0 or1 is outside this candidate, even if a valid ordinary call. Removal paths can read addresses and shift entries through actual Remove/Find. Count>4 in this branch excluded. No removal/protocol/general API theorem.
- helpers and caller: Original Remove/Find and actual SendStateChangeReport contracts/bodies independently diagnosed, with their open cuts preserved. No new helper provider or transferred proof. No-removal target obligations establish the relevant guards; broader ordinary caller requirements cannot be inferred. No native production caller execution.
- frames: Behavior-specific named field frames; source-branch range locations and guards model-qualified on empty/readonly inputs. No whole object or padding initialization post. No pointer provenance/effective-type theorem.
- native: 445 restricted calls/view:400 initialized no-removal byte frames,16 positive full frames with unused UINT_MAX list counts,3 positive partial,25 partial source lists,1 readonly empty. Additional400 initialized constructed removal/duplicate-list observations outside primary domain. Actual Remove/Find bodies and libc, no observer/provider; nested helper calls not dynamically counted. Three selected definitions is a linkage count.

Exact schedules:
- primary/mldNodeDecGroupRetransmitCounters: 238/238, RTE 81/81
- primary/mldNodeFindSrcAddr: 54/63, RTE 10/10
- primary/mldNodeRemoveSrcAddr: 9/25, RTE 7/19
- primary/mldNodeSendStateChangeReport: incomplete/missing export; announced [687]
- evidence/combined-proofBoth: 60/60, RTE 0/0
- evidence/combined-proofPositive: 26/26, RTE 0/0
- evidence/false-mldNodeDecGroupRetransmitCounters: 0/2, RTE 0/0
- evidence/false-separation-wp: 19/20, RTE 0/0
- evidence/modular-proofAllow: 28/28, RTE 0/0
- evidence/modular-proofBlock: 26/26, RTE 0/0
- evidence/modular-proofBoth: 28/28, RTE 0/0
- evidence/modular-proofEmpty: 24/24, RTE 0/0
- evidence/modular-proofMaximum: 20/20, RTE 0/0
- evidence/modular-proofPositive: 20/20, RTE 0/0
- evidence/modular-proofReadonlyEmpty: 5/18, RTE 0/0

Controls: 11 effective source-bound Eva records, 2 named false WP rejection records, 1 ineffective records. Exact alarm/source/return-state bindings preserved.

Native each view:445 restricted direct primary and400 broader constructed removal/duplicate cases,2 expected assertion aborts. No native production caller or dynamically counted helper calls.

Limitations:
- Restricted238/238 target schedule is not a general decrement/removal or ordinary caller certificate. Independent helper/caller, finite modular caller, saved-Eva target and From results remain separate; no combined numerator.
- Original helper logical-memcmp, byte/union initialization, pointer/frame and ordinary send/allocation/callback boundaries remain. No assumed initialization bridge, successful provider or installed model change; Typed only.
- Counter0/1 negative fixtures may reject legitimate original-body calls under the explicitly narrower no-removal candidate. Candidate precondition rejection is not automatically a source defect.
- Whole-TU and selected Find signed/unsigned strict warnings retained. Only runtime Find helper receives nonfatal sign-compare exception; target and Remove selected units compile strictly without exception.
- Native ASan+UBSan finite captured-ABI inputs do not prove absence of all uninitialized reads or general padding/alias/provenance safety. Partial inputs inspect initialized named fields only. Whole-byte frames use initialized object bytes.
- Constructed duplicate lists demonstrate actual first-match removal/revisit behavior only; no uniqueness, protocol validity, public caller reachability or network claim.
- Unknown, earlier alarm, pruned, unsuccessful or missing controls are ineffective. Named false-goal rejection and own-target return-state/source-bound Eva evidence are reported separately from native assertion aborts.
- Full source/sibling/share/native-header/config/resolved-tool/runner captures are not a complete OS/shared-library image. Raw7CSV rows/multiplicities retained; narrow generated-directory normalization separate from genuine solver/status variance.

No substantive refinement. Original15s baseline diagnostic;19 positive/false source/profile/dependency parses and preserved failed fixture setup2 (missing limits header), then22 fresh diagnostics plus2 unchanged successful original-native diagnostics from setup2. Candidate2 changes only entry limits include and skipping those2 repeated setup checks; completed primary was not rerun. New matched target C/H contract and two reverse-loop invariants only; original Remove/Find/StateChange/NodeTick contracts and executable bodies unchanged. Profile asserts32-bit int_t/uint_t and UINT_MAX conversion to signed-1 for zero-count reverse loop. Partial no-removal domain excludes actual deletion paths; broader native duplicate/removal cases are outside it.

Policy31+feature15 tests passed under contemporaneous capture.
candidate1/replay.py for independent primary; candidate2/evidence.py and candidate2/native_replay.py for corrected fixtures --run fresh-baseline/run --out fresh-phase, wrapped by full_share_freeze.py with generated config/Why3/WP/native templates and actual runner source. Read-only replay_validator.py accepts explicit --run/--primary/--evidence/--native/--out and optional --expect. Exact schedule/argv/CSV keys enforced, genuine solver/status/missing-report variance recorded separately.
