# LLDP remote-table lookup

[Evidence](lldp-remote-lookup-results.json), [annotation patch](lldp-remote-lookup-annotations.patch).

lldpMgmtFindRemoteTableEntry passes **44/44 independent WP goals** and is registered. Its caller replay closes **23/23 supplemental goals and all 141 selected properties**, with no Dead properties. Both From clauses validate. Eva proves 17 of 20 caller assertions directly; WP closes the remaining three.

The contract specifies the first entry with nonzero receive length and an exact timeMark/portIndex/index tuple match, or NULL. It permits the full uint32 key ranges and every uint_t count. Count and loop index have the same unsigned width, so termination includes UINT_MAX: the loop exits before that index could be incremented. No huge table is executed in the native checks.

Initialization requirements follow the short-circuit reads: every receive length, each active entry's timestamp, its port only when the timestamp matches, and its index only when both preceding keys match. Unread keys may be unwritten. An empty table may have an unwritten, NULL or one-past pointer. Receive lengths including SIZE_MAX are permitted because the function never accesses the packet payload. No unrelated context, payload, position or TTL field needs initialization. The function writes no memory and calls no helper.

Native ASan/UBSan checks execute **198,146 actual calls**. They cover eight boundary values per tuple coordinate across table sizes 0, 1 and 4 (1,536 combinations), three full uint16 coordinate sweeps (196,608 calls), and empty NULL/one-past tables. A reverse traversal selects the earliest matching pointer independently; duplicate entries and full uint32 keys are covered. Complete context and table byte comparisons validate the tested no-write frames.

LLDP and both RX/TX modes are enabled in the recorded profile. One strict native caller type check, native preprocessing equivalence, stable-input checks, 30 policy tests and 11 feature tests pass. Typed memory and installed models are recorded; no installed model or executable C changed. Generic unsupported alignment/function-pointer checks are retained; the selected independent proof has no incompatible cast, union, flexible-array or implicit separation warning. Surrounding management functions are not certified by this result.

Replay from the CycloneTCP root into fresh directories (complete the first command before the others):

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/lldp-remote-lookup-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_lldp_remote_lookup_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_lldp_remote_lookup_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_lldp_remote_lookup_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXT
python3 proof/frama-c/codebase/verify_lldp_remote_lookup_native.py --run FRESH --out FRESH_NATIVE
~~~
