# LLDP public indexed setters

[Evidence](lldp-port-wrappers-results.json), [annotation patch](lldp-port-wrappers-annotations.patch), [actual-body replay](verify_lldp_port_wrappers_body.py).

lldpSetAdminStatus passes **137 independent target goals** and lldpSetBasicTlvFilter passes **105**, with their actual management bodies inlined: **242 target goals**. Each schedule also checks 29 actual notification-loop goals and two no-RTOS mutex goals. Separate management/notification/mutex closure passes **189/189**. Existing helpers are not counted as newly proved target functions.

Caller replays pass **46/46 supplemental goals and 490 live properties**, including all 46 caller assertions and 168 wrapper preconditions. Thirteen wrapper From locations, fifteen management locations and the notification helper's location in both contexts validate. Eva proves 44 assertions directly; WP closes two indexed-value assertions.

Ordinary modular proofs remain **53/57 for administrative status and 46/49 for the filter**. Open goals are return-value initialization and the zero-index/high-index no-write frames, plus the administrative wrong-value frame. The registry remains unreviewed; the queue records separate actual-management-body success. No production C edit or returned-initialization assumption is used.

Both wrappers preserve NULL-context errors and accept full uint32 indices. Index zero needs no initialized count or table pointer. A positive index requires the count; an index above it returns ERROR_INVALID_PORT without reading the table pointer. Administrative values 0..3 update the indexed port; all other uint32 values return ERROR_WRONG_VALUE before accessing the port pointer. The filter accepts all 256 mask bytes and stores their low four bits. Successful operations initialize the selected field, set every configured port's change flag to TRUE and return NO_ERROR. The table must be writable and separate from the context's count/pointer control fields; unrelated port payloads may remain unwritten.

The caller includes an invalid administrative value at UINT_MAX index/count with an unwritten port pointer, empty tables, zero-index calls with unwritten metadata, direct management commit-FALSE controls, first/last indexed updates and preservation after high-index rejection. Full symbolic index/status domains remain; valid indices in its three-port table use separate call sites for From precision. The independent proof covers arbitrary valid uint_t table lengths.

Actual-body views remove only the management setter contract and inline its actual C without statement contracts. The notification call remains modular, with its real loop proved in the same independent schedule. Kernel unfolding of three notification iterations is used only for bounded caller/dependency precision. **113 Dead properties are excluded**: 95 belong to inlined direct helper controls, including ten unreachable notification preconditions, and 18 to the unreachable residual notification loop. Every explicit caller assertion and wrapper precondition is live and valid. General loop termination and safety come from the independent proof without bounded unfolding.

Native ASan/UBSan checks execute **5517318 actual calls**: three uint32 status partitions, six representative indices, all mask bytes, four port counts (0, 1, 3, 7), separate full uint32 index partitions, NULL companions and six direct management controls. They compare complete context and port-table objects, including inactive trailing entries. The mask oracle uses modulo 16, checked against the declared 0x0F mask. Actual management, notification and no-RTOS mutex bodies are linked.

Stable input hashes, executable-token/native-preprocessing equality, strict native caller checks, 30 policy tests and twelve feature tests pass. Logs retain unrelated swap-contract merges, the lldpStart task-callback conversion and lldpInit trace conversion; none is in the selected call chain. No selected implicit memory-model hypothesis or incompatible memory cast is reported. Disabled TX and concurrent RTOS operation remain outside this result.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/lldp-port-wrappers-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_lldp_port_wrappers_body.py --run FRESH --out FRESH_BODY
python3 proof/frama-c/codebase/verify_lldp_port_wrappers_body.py --run FRESH --out FRESH_CONTEXT --context
python3 proof/frama-c/codebase/verify_lldp_port_wrappers_helpers.py --run FRESH --out FRESH_HELPERS
python3 proof/frama-c/codebase/verify_lldp_port_wrappers_dependencies.py --run FRESH --out FRESH_FROM
python3 proof/frama-c/codebase/verify_lldp_port_wrappers_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_lldp_port_wrappers_native_contexts.py --run FRESH --out FRESH_TYPES
~~~
