# BSD socket type and error getters

[Evidence](bsd-type-error-getters-results.json), [annotation patch](bsd-type-error-getters-annotations.patch).

**socketGetSoTypeOption passes44/44 independent goals; socketGetSoErrorOption passes40/40.** The checks include eleven and eight runtime/initialization goals respectively. All eleven target From clauses pass. The actual socketSetErrnoCode helper is reverified at four goals, and its From clause passes in both caller profiles.

SO_TYPE maps STREAM and DGRAM internal types to their BSD counterparts; every other uint32 value maps to SOCK_RAW. The contract does not restrict input to recognized enum values. SO_ERROR copies the original signed errno value to the output, sets the returned length, then clears the socket's errno field to0. Both getters return SOCKET_ERROR and store EFAULT for signed lengths below sizeof(int_t); their output stays unchanged on that path. The original valid objects, initialized input fields and separation requirements are preserved.

The full-domain callers pass14 supplemental goals/75 selected properties for SO_TYPE and11 goals/73 properties for SO_ERROR. All fourteen assertions in each caller pass combined; ten and twelve respectively pass directly in Eva. Checked input-initialization assertions and `-wp-no-filter-init` retain the guarded preservation facts. These constructed-storage caller results remain distinct from the independent contract proofs.

ASan/UBSan execute **602116 calls** using actual getter/helper bodies:258050 type mappings and344066 return-and-clear error reads. Coverage uses4096 seeds in three uint32 type partitions or four signed-int32 errno partitions, all256 object byte patterns, three output positions, seven signed lengths including INT_MIN/INT_MAX, complete object/output-array frames, and two minimally initialized controls per getter. Unknown type values, negative saved errno and the clear-after-copy ordering are retained. Finite tests do not exhaust the input domains.

The x86_64 profile enables BSD sockets and uses the default empty BSD_SOCKET_SET_ERRNO hook. Its proof-local guard and actual helper are rechecked; ten native custom-hook calls exercise boundary unsigned codes with NULL/non-NULL handles, and the proof header rejects that nonempty hook. Arbitrary custom hooks are outside the theorem.

The fresh registered replay passes two strict native caller checks, token/preprocessing equality, frozen input checks,31 policy tests and twelve feature tests. No executable C, installed model, new axiom or assumed replacement helper changed.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/bsd-type-error-getters-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_bsd_type_error_getters_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_bsd_type_error_getters_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_bsd_type_error_getters_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_bsd_type_error_getters_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
python3 proof/frama-c/codebase/verify_bsd_type_error_getters_helpers.py --run FRESH --out FRESH_HELPERS
~~~
