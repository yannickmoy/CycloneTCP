# MQTT raw-data serialization

[Evidence](mqtt-serialize-data-results.json), [annotation patch](mqtt-serialize-data-annotations.patch).

**mqttSerializeData remains unresolved: 30/35 independent WP goals.** The complete caller replay proves 17/22 supplemental goals, with selected property statuses {'Valid': 109, 'Unknown': 5, 'Partially proven': 4}. All four From clauses validate in the recorded caller. Eva proves seven of thirteen caller assertions directly; six need further proof. The registry remains unreviewed.

The contract retains the actual modular size_t capacity comparison. On overflow-error paths only readable initialized position metadata is needed; unused input/output pointers may be NULL and position storage may be read-only. Successful copies require writable position, a representable object pointer for buffer+old-position, the exact destination/source extents, initialized source bytes, and source/destination separation as required by memcpy. No nonwrapping scalar bound or position/payload separation is imposed. The copied bytes may overlap position metadata; the position is written after copying. Exact payload equality is therefore promised only when position storage is separate from the destination. Position and copied extent initialization, wrapped final position, exact status and byte/position frames are also specified.

The first independent run proved 29/35 goals. Inspection of the unresolved pointer-value goal exposed that valid_or_empty alone leaves zero-length destination pointer arithmetic unconstrained. A guarded object_pointer requirement was added to both contracts and all affected formal/native checks rerun; the first contract and reports are retained. The change tightens the intended pointer-safety requirement and is not an executable fix.

Typed reports incompatible uint8/sint8 pointer views at the memcpy destination, validity predicate and payload equality. Remaining initialization/value/frame obligations are retained; a green subset is not counted as a sound complete proof. Region was tried with the first contract and aborts while loading a signed-byte string-logic term without a region. The installed Bytes model has separately documented copy/codec defects and was not adopted. Existing memcpy/string declarations and generated termination/no-exit contracts remain external assumptions; no library model changed.

Native ASan/UBSan tests execute **6416898 in-contract calls**. They cover every uint16 byte-pattern seed across three positions, five lengths and six capacity patterns (including SIZE_MAX); three full-width size_t partitions on no-access error paths; malloc-backed destination/position overlap; input aliasing position metadata; disjoint slices within one buffer; one-past zero-copy pointers; and actual static-const error metadata. An independent bytewise-copy followed by little-endian position-overlay oracle checks whole output/source/metadata frames. The native driver initially failed Python parsing before compilation or calls; that setup failure is archived, corrected, and the complete suite passes against the final annotations.

Two separate negative controls set position to SIZE_MAX or SIZE_MAX-1 and copy one or two bytes with capacity zero. The unsigned sum wraps to zero, bypasses the capacity test, and ASan/UBSan rejects the resulting access before the allocated buffer. These calls violate destination-validity requirements, are excluded from the positive count, and establish no network reachability. A possible defensive guard is `n > bufferLen || dataLen > bufferLen - n`; production C is unchanged.

One strict native caller check, token/preprocessing equality, stable hashes, 31 policy and twelve feature tests pass. No production executable or installed-model changes.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/mqtt-serialize-data-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_mqtt_serialize_data_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_mqtt_serialize_data_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_mqtt_serialize_data_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_mqtt_serialize_data_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
~~~
