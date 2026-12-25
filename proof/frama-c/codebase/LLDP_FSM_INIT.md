# LLDP RX/TX initial-state entry paths

[Evidence](lldp-fsm-init-results.json), [annotation patch](lldp-fsm-init-annotations.patch), [actual-body replay](verify_lldp_fsm_init_body.py), [native checks](verify_lldp_fsm_init_native.py).

The actual-body proofs close **228/228 goals for lldpInitRxFsm and 182/182 for lldpInitTxFsm**, 410 total, including 197 RTE goals. The caller replays close **118/118 supplemental goals and 186 live selected properties**. All 52 caller preconditions and eight From locations validate. Eva proves 21 of 29 caller assertions directly and WP closes eight more. The 66 Dead properties belong to unreachable noninitial branches; none belongs to a caller assertion or caller precondition, and none is counted as positive caller evidence.

**These are independent proofs of the actual initial-state paths, not modular proofs of the general transition functions.** Their original contracts remain unproved, and the registry stays unreviewed for the two initializers. The investigation queue records the separate actual-body success. A Qed-only modular diagnostic closes 2/12 RX and 2/14 TX goals and fails direct-RTE report integrity because those wrappers perform their accesses in callees. That diagnostic is not a full-portfolio proof result or an accepted certificate.

The proof views remove the selected transition contracts and inline the actual C bodies without inline statement contracts. TX also includes the actual lldpTxInitializeLLDP body. The initializer contracts remain. No implementation statement is changed: token comparisons and native preprocessing equivalence cover every transformed production unit.

Each initializer always requests its fixed initial state, regardless of the previous full-width enum value. The proof views add checked false assertions at the beginning of every other switch case and the default case. **All eleven assertions are independently proved by Qed**, before the excluded branch effects; none is admitted or assumed without its own obligation. RX has seven such exclusions and TX has four. This establishes that other state actions and their callbacks cannot execute on these entry paths.

The logs retain missing-contract diagnostics for those excluded actions and a memory-model separation requirement for lldpTxFrame involving SOCKET_DEFAULT_MSG and LLDP_MULTICAST_ADDR. That requirement is not an initializer assumption: both calls to lldpTxFrame are behind independently proved unreachable branch entries. The initializers themselves have no implicit separation requirement, incompatible-cast or union warning. This reviewed exclusion does not certify lldpTxFrame or any general transition path.

Both contracts require a writable port, initialized previous state/enabled/context fields, and a NULL or live context pointer, including one-past pointers. An active port additionally needs a writable context busy field. TX also requires that its change flag and the active context busy field be separate: otherwise writing busy could overwrite the promised cleared flag. This is a minimal two-field separation requirement, not an input-value restriction. The earlier attempts exposed the missing pointer condition and TX alias condition; their failed goals and printed obligations are retained. The busy From clause conservatively includes its previous location to account for the joined inactive path, without requiring the old busy value to be initialized.

RX sets its receive state to LLDP_WAIT_PORT_OPERATIONAL. TX sets its transmit state to TX_LLDP_INITIALIZE and clears/initializes somethingChangedLocal. An active port sets and initializes context->busy to TRUE; an inactive port does not dereference the context and permits NULL or one-past context pointers. Previous states cover all uint32 values and enable flags cover every signed integer value. Caller checks include initially unwritten busy/change flags, repeated initialization, and preservation of surrounding sentinels and unrelated unwritten metadata.

Native ASan/UBSan checks execute **3840 actual calls**, 1920 per initializer, with eight signed enable values, six previous states, sixteen object-byte patterns, inactive NULL/one-past contexts and repeated initialization. Complete port and context objects are compared. The closed test executable uses LTO to remove unreachable other state actions; no helper stubs substitute for the actual transition bodies.

The accepted scope excludes debug-output effects. The pinned Common/debug.h defines TRACE_LEVEL_DEBUG as 5; the recorded profile leaves LLDP_TRACE_LEVEL undefined, which preprocesses as zero. An initial run was deliberately stopped because header inclusion preceded the debug-level definition and selected a different contract branch. Those header candidates were removed; guarded contracts now appear only on the definitions, after the relevant macros are available. The rejected run, unchanged hashes and reason are retained. Higher-debug branches retain no termination/effect claim.

The two definition contracts have thirteen low-trace requirements, ten postconditions, six From statements covering eight locations, and four complete/disjoint behaviors. There are no duplicate header contracts or production body hints; eleven checked reachability assertions exist only in proof views. Stable input hashes, native preprocessing equality, strict native caller type checks, 30 policy tests and eleven feature tests pass. No installed model or executable production C changed.

Replay from the CycloneTCP root into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/lldp-fsm-init-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp --diagnostic-qed
python3 proof/frama-c/codebase/verify_lldp_fsm_init_body.py --run FRESH --out FRESH_BODY
python3 proof/frama-c/codebase/verify_lldp_fsm_init_body.py --run FRESH --out FRESH_BODY_CONTEXT --context
python3 proof/frama-c/codebase/verify_lldp_fsm_init_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_lldp_fsm_init_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXT
~~~
