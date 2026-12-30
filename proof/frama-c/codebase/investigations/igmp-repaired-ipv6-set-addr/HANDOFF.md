# Repaired IPv6 SetAddr investigation

Local unreviewed submission; reviewed/accepted/certified=false. General API closure remains unresolved. Original and restricted core schedules are distinct.

Schedules:
- primary/ipv6ChangeAddrState: 8/8, RTE 3/3
- primary/ipv6ComputeSolicitedNodeAddr: 19/27, RTE 10/13
- primary/ipv6CreateMulticastFilterEntry: 50/55, RTE 19/19
- primary/ipv6FindMulticastFilterEntry: 30/34, RTE 8/8
- primary/ipv6JoinMulticastGroup: 29/40, RTE 23/28
- primary/ipv6LeaveMulticastGroup: 24/29, RTE 16/17
- primary/ipv6SetAddr: incomplete/missing export; announced [4914]
- primary/netLock: 5/5, RTE 1/1
- primary/netUnlock: 5/5, RTE 1/1
- primary/nicGetPhysicalInterface: 59/61, RTE 17/17
- primary/osAcquireMutex: 1/1, RTE 0/0
- primary/osGetSystemTime: 1/1, RTE 1/1
- primary/osReleaseMutex: 1/1, RTE 0/0
- evidence/combined-proofActivePartial-ipv6SetAddr: incomplete/missing export; announced [3797]
- evidence/combined-proofZeroPartial-ipv6SetAddr: incomplete/missing export; announced [3797]
- evidence/false-ipv6SetAddr: incomplete/missing export; announced [89]
- evidence/false-separation-wp: 9/10, RTE 0/0
- evidence/modular-proofActivePartial: 4/10, RTE 0/0
- evidence/modular-proofErrors: 31/31, RTE 0/0
- evidence/modular-proofPublicCallers: 1/5, RTE 0/0
- evidence/modular-proofReadonlyEarly: 9/9, RTE 0/0
- evidence/modular-proofSelfAlias: incomplete/missing export; announced [10]
- evidence/modular-proofZeroPartial: 4/10, RTE 0/0
- followup/actual-clock-target: incomplete/missing export; announced [681]
- followup/combined-proofActivePartial: incomplete/missing export; announced [235]
- followup/combined-proofZeroPartial: incomplete/missing export; announced [146]
- followup/false-helper: 2/3, RTE 0/0
- followup/false-separation-wp: 16/17, RTE 0/0
- followup/false-target: incomplete/missing export; announced [89]
- followup/ipv6ChangeAddrState: 8/8, RTE 3/3
- followup/modular-clock-target: incomplete/missing export; announced [697]
- followup/modular-proofActivePartial: 11/17, RTE 0/0
- followup/modular-proofCoreAlias: 12/18, RTE 1/1
- followup/modular-proofErrors: 58/58, RTE 0/0
- followup/modular-proofPhysicalReadonly: 3/6, RTE 0/0
- followup/modular-proofPhysicalZero: 6/6, RTE 0/0
- followup/modular-proofPublicCallers: 1/5, RTE 0/0
- followup/modular-proofQuietNoDriverField: 16/30, RTE 0/0
- followup/modular-proofZeroPartial: 11/17, RTE 0/0
- followup/nicGetPhysicalInterface: 41/41, RTE 17/17
- nosplit/actual-clock: incomplete/missing export; announced [157]
- nosplit/false-actual-clock: 0/1, RTE 0/0
- nosplit/false-modular-clock: 0/1, RTE 0/0
- nosplit/modular-clock: incomplete/missing export; announced [159]

Controls: 14 effective Eva; 5 named false WP; 4 ineffective records.

Scope and limitations:
- Fresh SetAddr source-bound investigation, not acceptance. Initial candidate3 and distinct core candidate6 have different domains, frames, termination/post/dependency guarantees and helper annotations; no combined numerator, no inherited Global/LinkLocal helper certificate.
- Initial errors retain NULL interface/address before reads, index error before address bytes, and in-range multicast rejection using only initialized readable b0. Unused interface may be readonly/partial. Initial active requirements deliberately omit whole-interface/pool/parent/driver/table/separation conditions demanded by actual helpers; active safety, return, frame and termination are unresolved. Original target4914 announced obligations timed out with noJSON.
- Initial partial zero/nonzero Eva callers were pruned at original nicGetPhysicalInterface whole-interface initialization requirements. Saved contexts preserve that pruning; selected combined target results are not a general active theorem. Actual helper general ancestry/parent-loop preservation, multicast byte/union/frame and hardware cuts remain explicit.
- Core active domain requires actual netContext readable and numInterfaces0, but not context.interfaces initialized. Fresh actual physical helper returns input without parent traversal; new scalar-only From/termination/frame/post independently scheduled. Original whole-interface/result valid/initialized assumptions are removed privately, not replaced by a pointer initialization bridge. Ordinary positive-count/physical-driver inputs remain outside this theorem.
- Core actual-body partial Eva can return nonbottom while reporting Unknown address-copy and Invalid scalar-state postconditions through actual libc logic/quantified predicates; these diagnostics are retained verbatim, not accepted as a field theorem or promoted to a confirmed C defect. Native concrete state observations are separate. No postcondition repair or initialization bridge is applied.
- Core driver field is required initialized and NULL only where source tests it: old nonzero address with nonINVALID old state, or new nonzero input with nonINVALID requested state. Quiet zero/INVALID paths admit unused uninitialized driver. This guard must be proved through actual memcmp/constant-relative relations; annotations alone do not establish non-reachability.
- Core requires explicit byte validity/initialization for actual libc memcmp operands, source disjoint from early state/lifetime/permanent writes, exact self-copy or disjoint address copies, and selected entry separate from actual constant. No blanket full-interface/table initialization or universal alias preservation. Whole-object typed address initialization is distinct from byte equations and padding.
- Core guarded frame is a conditional-base empty/nonempty entire selected-entry range, with early NULL/index/multicast base typedNULL. It is conservative for selected fields and drops initial early From clauses. Location definedness and prestate guards remain proof obligations. Zero-input timestamp/duplicate/DAD equality posts are omitted because legitimate fields may be uninitialized, rather than asserted equal to unread values.
- Actual order: physical helper then cached selected entry, old multicast leave before resetting state/lifetimes/permanent, input copy, live input reread, optional join, requested state and volatile timestamp on successful join, final permanent assignment even after join error. General callback changes, join/leave errors and concurrent volatile semantics are not covered by the restricted no-driver theorem.
- Second bounded followup replaces only -wp-split with -wp-no-split in two independent target and two named false-post schedules, retaining all candidate6 source/contracts/helper/profile/clock assumptions and100s/1s/par1. It is not a partition union or retry under increased limits; split and unsplit goal identities remain distinct.
- Modular osGetSystemTime has only its actual original weak body/spec; initial1/1 is not an initialized returned-local/frame bridge. Separate actual-body inline target retains one actual volatile systemTicks read and zero residual statement contracts; C/H declarations and definition audited. No installed model/body/clock change or assumption of successful initialized result.
- Actual captured profile has IPv6/NDP/noRTOS,unicast3,virtual/VLAN/porttag enabled,MDNSdisabled,trace0 and no state-change hook. Other profiles are excluded. Local libc memcmp specification remains a model boundary, native uses real libc. Typed union/Hoare hypotheses and unsupported alignment/function-pointer checks retained.
- Private target header removes only original terminates-false fallback; full C/private late prototype match. Core physical field contract initially failed incomplete-type header parsing; final private header omits old contract and complete C/late provider match. Public main headers unchanged; no installed public contract or general helper closure. Relative os_port.h may consume original bare header; actual merged declarations and definitions preserved.
- Preparation history: candidate1 wrong Find/Create helper names stopped generator before driver emission, terminal-only generator error not falsely represented as archived raw log. Launched setup1 rejected missing driver before analysis. Candidate2 corrected inventory; setup2 passed53 but merged header still terminatesfalse. Candidate3 removed only private target fallback; setup3 passed53. Failed formal preflight selected setup1 and stopped before scheduling; new runner selected setup3. Initial source reader whitespace assertion failure preserved and corrected without proof retry.
- Core preparation: candidate4 changed helper C/H and loop only; setup4 rejected incomplete NetInterface field contract. Candidate5 restored original header but source review found unwanted whole-init merge before any setup5 run. Candidate6 removed that private original helper contract, preserving all C clauses/loops/bodies; setup6 passed71. Candidate4/5 and unexecuted setup5 driver retained. These are preparation corrections, one domain refinement; second bounded proof-option followup changes only splitting.
- Native1 strict build rejected an uninitialized unused local passed on NULL-interface false-separation path, before any native program ran. Native2 changes only that control local initializer; ordinary partial inputs remain. No production/source/oracle change or program replay of completed native cases.
- Native2 original and initial-candidate views each224 actual positive SetAddr invocations:218 direct and6 nested from6 actual public Global/LinkLocal calls. These are224 explicit harness calls including the6 wrappers, not230 explicit calls or six additional primary checks. Seven modes cover14early,192matrix,2partial,6alias,6callers,3full-table exhaustion,1readonly. Five abort executions per view: direct and reached Update boundaries plus two false controls.
- Native extraction selects15 actual definitions in6 single original prefixes; linkage selection is not universal execution. UBSan/GCC/x86_64 ABI only. Real libc/volatile clock/noRTOS and multicast Find/Create/Join/Leave bodies; UpdateMulticastFilter abort-only direct/reached controls, no success substitute. Native2 is initial-candidate evidence; no separate native core theorem claim.
- Reached Join control observes address/reset writes before backend, reached Leave observes old selected fields before reset; real refcount/table errors execute. Expected solicited address is computed with same actual helper, so this is timing/state evidence, not independent formatter correctness. Constructed numInterfaces0 contexts and raw state combinations are not live netInit/network/protocol-valid reachability.
- Whole-interface representation frames use initialized aggregates and captured ABI, not portable padding initialization. Sparse fixtures inspect only reached/written fields, and exact typed self/other-entry aliases do not establish arbitrary overlap/provenance safety. Native full-table exhaustion is bounded actual-table error, not an allocator/provider theorem.
- Independent/helpers/modular finite callers/actual Eva/From/saved contexts remain separate. Full source-bound general public callers are not closed by conditional selected targets. Zero/noJSON/timeout/export failures remain diagnostics. Nonempty exact2/4-field goal identities, strict boolean iffValid, raw7-column CSV and multiplicities enforced; From Considered valid is not independent proof.
- False controls require named source-bound first alarms and own nonbottom target exit for Eva; failed/pruned controls remain ineffective. Early false witnesses show reachable early exits, not consistency of all active requirements. Missing initial falseWP report is not transferred from native/Eva. Scope-excluding negative count/driver controls do not establish production defects.
- Full751 installed-share files and27856 nativeSDK headers plus snapshot/siblings/config/resolvedtools/actualargv are contemporaneously captured; not fullOS/shared libraries/plugin image. Literal continuation rules and narrow builtin directory normalization preserve other fields/status/multiplicity; genuine solver/missing/status variance reported separately. Prior1116-file Router/DNS seal unchanged. No new confirmed production defect or source/model fix.

Policy31+feature15 passed under contemporaneous capture.
From CycloneTCP fresh baseline.py resolver; candidate3/replay.py and evidence.py, native2/native_replay.py, candidate6/followup.py and nosplit1/replay.py each accept --run FRESH_BASELINE --out FRESH_PHASE. Wrap each with full_share_freeze.py and exact generatedconfig/Why3/native/WP/runner pins. replay_validator.py accepts explicit --run --primary --evidence --native --followup --nosplit --out and optional --expect. Original/core source bundles are distinct; never replay initial phases through core contracts. Exact keys/argv/native identity; genuine solver/status/missing-report/conditional-stage variance retained.
