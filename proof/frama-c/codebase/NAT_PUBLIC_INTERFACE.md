# NAT public-interface setter

[Evidence](nat-public-interface-results.json), [annotation patch](nat-public-interface-annotations.patch).

**natSetPublicInterface passes 74/74 independent goals.** The registry entry is reviewed. Caller checks pass **33/33** supplemental goals and **135/135** selected properties, with no selected Dead properties. All four From clauses validate. Eva proves 17 of 23 caller assertions; WP closes the remaining six. Actual netLock/netUnlock and no-RTOS mutex helpers pass **12/12** goals; empty mutex bodies have reviewed no-direct-RTE exceptions.

NULL context or NULL public interface returns ERROR_INVALID_PARAMETER without reading context. Otherwise the supplied interface value is stored exactly, every session protocol is cleared to NONE and initialized, and NO_ERROR is returned. The stored interface is opaque: live and one-past pointers are retained. The full uint32 session count is allowed when the full session table is writable; no artificial cap is imposed. Protocol fields may initially be unwritten. The netContext/count and positive-count session pointer must be initialized, with the lock context valid and protocol writes separated from reread context metadata and the stored public-interface field. With count zero the session pointer may remain unwritten.

The caller covers NULL guards (including an unused one-past context), live/one-past interface values, an empty table with its pointer unwritten, counts 0..4 with initially unwritten protocols, and a separate table of full uint32 protocol markers for suffix value frames and repeated calls. These finite caller heaps do not replace the independent proof. All reached lock/mutex properties validate.

The first independent attempt already passed 74/74 and the caller passed 33/33 supplemental goals, but its From check for the stored publicInterface remained Unknown. A five-iteration unfolding diagnostic did not fix that clause. The final specification explicitly lists publicInterface as both direct data and indirect control input. Direct dependency already includes control dependence, so this is an equivalent explicit form for the installed checker; guarantees were not weakened. Final registered runs reran all evidence and validated all four clauses.

Native ASan/UBSan checks execute **5382 actual calls**: counts 0,1,2,4,7,32,255,256,1024, 256 context/session patterns, two interface pointer choices, NULL guards with unused live/one-past/const contexts, and empty NULL/one-past session pointers. Exact pointer/protocol values and complete context/session frames pass per call; net/interface frames pass after each pattern group. One strict native caller check, token/native-preprocessing equality, stable input hashes, 31 policy and twelve feature tests pass. No executable C or installed-model changes. This uses the pinned no-RTOS locks and makes no concurrency claim.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/nat-public-interface-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_nat_public_interface_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_nat_public_interface_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_nat_public_interface_helpers.py --run FRESH --out FRESH_HELPERS
python3 proof/frama-c/codebase/verify_nat_public_interface_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_nat_public_interface_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
~~~
