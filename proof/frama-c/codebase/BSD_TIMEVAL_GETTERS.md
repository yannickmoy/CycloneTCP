# BSD timeval timeout getters

[Evidence](bsd-timeval-getters-results.json), [annotation patch](bsd-timeval-getters-annotations.patch).

Both socketGetSoSndTimeoOption and socketGetSoRcvTimeoOption pass **52/52 independent goals**, including fourteen runtime/initialization checks each. The actual errno helper passes four goals. All twelve target From clauses and both helper From checks pass.

The contracts preserve the original valid objects, initialized input fields and separation requirements. They cover every uint32 timeout and signed int32 length. INFINITE_DELAY yields zero seconds and microseconds; other timeouts yield quotient and remainder conversions from milliseconds. Short buffers return SOCKET_ERROR, set EFAULT, and preserve length and both output fields. Success sets the length to sizeof(struct timeval), initializes both fields, and preserves errno. The reviewed x86_64 layout is two signed int32 fields, eight bytes total.

Each full-domain caller passes17 supplemental goals and84 selected properties, including all fifteen assertions. Eva alone validates ten assertions and leaves five Unknown; combined WP discharges those five. These constructed-storage caller checks remain distinct from the independent contract proofs.

The first run already passed all function goals but left two From clauses per function Unknown. Computed dependencies classified timeout as both arithmetic data and sentinel-branch control. Adding explicit indirect:socket->timeout alongside the existing direct input discharged those checks; no domain restriction, executable change or added old-output dependency was needed. Original first inputs and first/second run manifests are retained.

ASan/UBSan execute516100 actual getter/helper calls,258050 per getter:4096 seeds in three uint32 partitions, three object/output positions, seven signed lengths including INT_MIN/INT_MAX, all256 object byte patterns, complete frames, and two minimally initialized controls per function. Finite tests are corroboration, not universal proofs.

The default empty BSD_SOCKET_SET_ERRNO hook is guarded and its actual helper reverified. Ten custom-hook native calls pass, and the proof header rejects that nonempty hook. Custom hooks are outside the accepted theorem. The registered replay passes two strict caller compilations, token/preprocessing equality, frozen input checks,31 policy tests and twelve feature tests. No executable C, installed model, new axiom or assumed replacement helper changed.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/bsd-timeval-getters-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_bsd_timeval_getters_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_bsd_timeval_getters_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_bsd_timeval_getters_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_bsd_timeval_getters_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
python3 proof/frama-c/codebase/verify_bsd_timeval_getters_helpers.py --run FRESH --out FRESH_HELPERS
~~~
