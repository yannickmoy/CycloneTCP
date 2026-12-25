# MQTT string decoding: pointer-model residue and wrapping bounds defect

[Evidence](mqtt-string-results.json), [candidate annotation patch](mqtt-string-annotations.patch), [caller replay](verify_mqtt_string_context.py), [native and negative controls](verify_mqtt_string_native.py).

The function remains **unproved and unregistered**. Independent WP closes 57/60 goals. The full caller replay reports a wall-timeout without a completed goal report. A separate Qed-only caller replay also reaches its wall limit before exporting a complete schedule; its partial log is diagnostic only. Failed identifiers and exact property statuses are retained; no partial schedule or model warning is counted as a complete proof.

The candidate contract distinguishes three effects. A missing two-byte prefix returns ERROR_BUFFER_OVERFLOW without changing any output. A complete prefix with insufficient payload writes the decoded length, but leaves the position and string pointer unchanged. Success returns a view into the input, initializes all three outputs and advances the position by two plus the decoded length. An empty string may return a one-past pointer. No NUL-termination or payload-initialization property is claimed.

The position must be initialized and writable. The prefix addition must not wrap, and when the prefix is available the decoded length addition must not wrap either. Only the two prefix bytes need initialization. Success additionally requires readable storage for the returned extent. Output length storage is required after a complete prefix, while string-pointer storage is required only on success. Position and length metadata must be separate, and the successful pointer output must be separate from both. The contract does not impose input/output separation or a fixed length cap; native controls use separate metadata and do not exhaust aliases.

The first arithmetic form timed out independently. A bitwise form completed 50/60 goals but the caller replay timed out. Printed obligations revealed a conversion mismatch between the logic expression and the assigned size_t value. An isolated annotation-only view using explicit size_t operand conversions reached 56/60 without the shift tactic; the final source uses that expression and the checked built-in shift strategy. This changes neither executable C nor the byte/count domain. Typed still hides signed/unsigned byte-pointer casts in the returned pointer and its postcondition. The known Bytes-model limitations are not bypassed.

Eva leaves four of seven From clauses Unknown; three validate. In the 122 caller controls Eva proves 68 directly and leaves 54 Unknown. The unresolved dependencies are retained, not treated as established clauses. Several mixed success/failure states also leave caller preconditions and postconditions unresolved; this checkpoint does not certify the full caller workflow.

Native ASan/UBSan tests pass **1,245,188 actual calls**: every 16-bit length prefix across three positions and six capacities, every decoded length in a sufficiently large buffer, and NULL/one-past, maximum nonwrapping position, missing-payload and empty-string cases. They check exact outputs, partial errors and unchanged input bytes. These finite checks do not replace the open formal obligations.

Two additional calls deliberately violate the explicit nonwrapping-prefix requirement. With position SIZE_MAX-1 and bufferLen zero, or position SIZE_MAX and bufferLen one, the original addition wraps, bypasses the intended guard, and reads before the supplied buffer. ASan reports stack-buffer-underflow in the actual mqttDeserializeString body in both cases. This is a concrete implementation defect outside the candidate contract, not a network reachability claim. A possible correction would use subtraction after checking n <= bufferLen: reject when bufferLen-n < 2, then reject when the decoded length exceeds bufferLen-n-2. No production fix has been applied or proved.

The initial native driver's log classifier expected the overflow spelling and rejected the observed underflow report after all ordinary cases passed. Its unchanged-input record was recovered before edits. The corrected final driver recognizes the actual underflow reports and passes both negative controls.

Native preprocessing equivalence, native caller types, unchanged-input checks, 29 policy tests and nine feature tests pass. No installed model or executable production C changed. Other existing MQTT proofs remain source-bound historical records.

Replay from the CycloneTCP root, waiting for the first command to complete before the supplemental commands:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/mqtt-string-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_mqtt_string_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_mqtt_string_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_mqtt_string_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXT
python3 proof/frama-c/codebase/verify_mqtt_string_native.py --run FRESH --out FRESH_NATIVE
~~~

Formal nonzero exits remain expected. The native driver intentionally invokes two sanitizer-failing subprocesses and accepts only the expected out-of-bounds diagnostics.
