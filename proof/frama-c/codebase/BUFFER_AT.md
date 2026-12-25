# Buffer single-chunk range lookup

[Evidence](buffer-at-results.json), [annotation patch](buffer-at-annotations.patch).

**netBufferAt remains unresolved: 25/39 independent goals.** Typed reports signed/unsigned-byte pointer conversions; SMT attempts encounter Why3 unbound-variable translation failures. Returned-range posts, first-chunk exactness, metadata access/initialization, pointer values and loop obligations remain open. The combined caller aborts on an undefined flexible-array size before a complete WP report. Region aborts in existing signed-byte string logic without a region. The previous Bytes-model registration is retained as historical evidence in the snapshot; the current registry is unreviewed and does not rely on the unresolved Bytes-model trust issues.

The contract retains the existing non-wrapping offset+length requirement, readable descriptor/payload extents, initialized descriptor address/length/size fields, conditional returned-range readability/writability/initialization and containment. Payload bytes need not be initialized. No separation is required, so payloads may overlap each other or descriptor metadata. The metadata size field remains required initialized by the shared predicate even though this function does not read it; the contract is not claimed to be minimal.

Two functional posts were added: empty buffers return NULL, and requests whose starting offset lies in the first chunk return its exact byte pointer if the requested length fits, otherwise NULL. General earliest-chunk behavior is checked by the native oracle; the contract's universal containment post alone does not assert earliest selection. Zero-length requests return a pointer only when their offset lies strictly inside a nonempty chunk; an offset at the end of the logical buffer returns NULL. A request crossing a chunk boundary returns NULL even if later chunks contain enough bytes.

The original whole-NetBuffer readable-storage requirement was ignored by Typed because of its flexible-array member. Requiring readability of the chunkCount field actually accessed, together with the retained descriptor/payload requirements, weakens the unused header-storage requirement and recovers one goal (24/39 to 25/39). No initialization restriction was added. Existing loop bounds, offset monotonicity, NULL-result invariant, frame, variant and containment assertion remain checked, without additional assumptions.

The From clause stays Unknown, including a separate same-domain three-entry unrolling control. Eva proves nineteen of twenty caller assertions; the final marker-preservation assertion remains Unknown, and the callee containment assertion also remains Unknown. The harness uses the existing malloc/free models for genuine flexible-array storage, with their allocation/cast limitations visible. It covers empty/one/three chunks, unwritten payload, empty-chunk skipping, first/later slices, crossing/end cases, SIZE_MAX request axes and payload aliasing the descriptor count.

ASan/UBSan tests pass **1901572 valid calls**, using an independent 128-bit cumulative-offset oracle. They cover 64 three-chunk layouts at four counts with 98 offsets and 34 lengths, every uint16 single-chunk length at ten boundary requests, three size_t high partitions with every uint16 low part on both request axes, read-only/overlapping/metadata-alias payloads and an unwritten payload. Initialized cases compare complete metadata and payload byte frames.

Two separately classified outside-precondition controls show why the existing nonwrap requirement matters: offsets 1/2 with lengths SIZE_MAX/SIZE_MAX-1 wrap the implementation's end check and yield non-NULL pointers for oversized requests. No oversized range is dereferenced in these controls, and no caller reachability or memory-corruption claim is made. Production code was not changed.

The first profile failed on incompatible pointer types in an ACSL conditional; explicit pointer types fixed that postcondition. The next caller failed because its sizeof expression lacked ACSL parentheses. Failed inputs, stopped waiting launchers and subsequent replays are preserved. One strict native caller check, token/preprocessing equality, stable hashes, 31 policy tests and twelve feature tests pass. No installed model changed.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/buffer-at-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_buffer_at_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_buffer_at_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_buffer_at_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_buffer_at_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
~~~
