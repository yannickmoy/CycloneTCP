# NTS client state and timestamp setter

[Evidence](nts-state-clock-results.json), [annotation patch](nts-state-clock-annotations.patch).

ntsClientChangeState passes **9/9 actual-body goals**, with the clock declaration contract removed and its pinned implementation inlined. The actual clock separately passes **2/2** goals. Ordinary modular verification remains **12/13**: `typed_ntsClientChangeState_ensures_3`, timestamp initialization, remains open. The ordinary registry entry remains unreviewed.

The caller passes **7/7** supplemental goals and **29/29** selected properties, with no Dead properties. Both target From locations and the clock's From location validate. Eva proves five caller assertions; WP closes two. The contract requires a writable context and initialized systemTicks, stores the exact full uint32 state, initializes state/timestamp and preserves other fields. Destination and unrelated fields may initially be unwritten. The existing per-target addressable systemTicks setting avoids implicit Hoare separation; no new separation requirement or clock axiom is added.

The proof uses the actual default no-RTOS clock with host clock branches disabled and identity tick conversion. It makes no exact volatile-time or concurrent-clock claim. The actual-body replay removes only the clock declaration contract, checks token equality, inlines without statement contracts, checks the parsed caller, and compares native preprocessing of the original and stripped declarations. Generated configuration, command and contract-interface files are included in stable before/after hashes.

ASan/UBSan checks execute **786432 actual calls** across three uint32 state partitions, four clock cases and 256 context byte patterns. Exact state/timestamp and complete context/global-clock frames pass. One strict native caller check, token/native-preprocessing equality, stable hashes, 31 policy and twelve feature tests pass. Production executable C and installed models remain unchanged.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/nts-state-clock-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_nts_state_clock_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_nts_state_clock_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_nts_state_clock_body.py --run FRESH --out FRESH_BODY
python3 proof/frama-c/codebase/verify_nts_state_clock_helpers.py --run FRESH --out FRESH_HELPERS
python3 proof/frama-c/codebase/verify_nts_state_clock_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_nts_state_clock_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
~~~
