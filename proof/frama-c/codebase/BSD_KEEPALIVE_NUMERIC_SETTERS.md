# BSD keepalive numeric setters

[Evidence](bsd-keepalive-numeric-setters-results.json), [annotation patch](bsd-keepalive-numeric-setters-annotations.patch).

socketSetTcpKeepIdleOption and socketSetTcpKeepIntvlOption each pass **57/57 independent goals**, including ten runtime/initialization checks. socketSetTcpKeepCntOption passes **28/28**, including four runtime/initialization checks. All sixteen target From clauses pass. The actual errno helper passes four goals and its From clause passes in every caller profile.

The interval setters retain every signed input and length. Sufficient buffers with input outside 0..INT32_MAX/1000 return SOCKET_ERROR and store EINVAL; accepted inputs are multiplied by 1000 safely. Short buffers store EFAULT before any interval validation. The count setter converts every signed input to uint32, including negative values; it adds no positivity check. All error paths preserve the old target field, with guarded posts that permit an initially uninitialized field. Success preserves errno when initially initialized. Original valid objects, initialized input and separation requirements remain. These validation branches already existed; no executable code changed.

Each interval caller passes thirteen supplemental goals and 86 selected properties, including seventeen assertions. The count caller passes twelve goals and 60 properties, including fourteen assertions. Eva validates fourteen/eleven assertions respectively; WP discharges three per caller. Controls preserve an uninitialized target field on short-buffer errors and, for intervals, invalid-value errors. socket.netContext remains uninitialized throughout. Combined checks remain distinct from independent proofs.

ASan/UBSan execute 1376264 calls: 516099 per interval setter and 344066 for count. Coverage uses 4096 seeds in four signed input partitions, plus two partitions around INT32_MAX/1000 for intervals, three positions, seven signed lengths, all 256 object/old-field patterns, complete Socket/input frames and minimally initialized const-input controls. The reference uses signed int64 multiplication/range checks or modulo 2^32 projection. These finite controls do not exhaust the input domains.

The accepted x86_64 profile enables TCP and keepalive, uses signed int32 input/lengths and uint32 target fields, the selected no-RTOS configuration and the default empty BSD_SOCKET_SET_ERRNO hook. The helper and ten custom-hook controls are rechecked, and the proof header rejects that nonempty hook. Disabled feature paths and custom errno hooks are outside the theorem. Frozen runs pass three strict native caller checks, token/preprocessing equality, input hashes, 31 policy tests and twelve feature tests. No installed model, new axiom or assumed replacement helper changed.

The original logs retain the runner status unreviewed_target. Subsequent review changes only the selected registry reviewed flags from false to true; source and proof settings are checked unchanged, including the original registry hash. The acceptance decision remains separate from those immutable proof logs.

| Function | Field | Behavior |
| --- | --- | --- |
| socketSetTcpKeepIdleOption | keepAliveIdle | interval |
| socketSetTcpKeepIntvlOption | keepAliveInterval | interval |
| socketSetTcpKeepCntOption | keepAliveMaxProbes | count |

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/bsd-keepalive-numeric-setters-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_bsd_keepalive_numeric_setters_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_bsd_keepalive_numeric_setters_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_bsd_keepalive_numeric_setters_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_bsd_keepalive_numeric_setters_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
python3 proof/frama-c/codebase/verify_bsd_keepalive_numeric_setters_helpers.py --run FRESH --out FRESH_HELPERS
~~~
