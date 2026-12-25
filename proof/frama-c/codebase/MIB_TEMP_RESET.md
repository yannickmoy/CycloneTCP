# SNMP MIB temporary-record resets

[Evidence](mib-temp-reset-results.json), [annotation patch](mib-temp-reset-annotations.patch).

The six USM, Community and VACM `Lock`/`Unlock` functions remain independently unproved: **28/72 goals pass**. USM and Community each pass 4/8; VACM each passes 6/20. Remaining goals concern structure-to-byte validity, initialization, zero values and frames, including frames across the three VACM calls. All reviewed flags remain false.

These bodies clear temporary records; they do not acquire mutexes. Contracts have no preconditions and describe only the exact temporary-field byte ranges, including padding, with no input dependencies. Every byte becomes initialized and zero. Context pointers, counters and other fields lie outside the write frame. No assumptions about the prior temporary bytes or context pointees were added.

The complete supplemental actual-body Eva/WP run passes **36/36 goals and 190 selected properties**, including 90 caller assertions. Callers cover initial zero globals, all 256 constant byte patterns using signed-char fill values, repeated clearing, NULL/non-NULL context pointers and full int32 counter values. The baseline's counter-equality assertions were Unknown; supplemental WP closes them without restricting those values. This is a result in the stated contexts, not an independent proof for arbitrary incoming global states. All ten From clauses validate in these contexts.

Native ASan/UBSan checks pass **18,438 actual calls**. They compare every global byte against an independent expected frame over all 256 constant/patterned seeds, NULL/two non-NULL context pointers, both functions and repeated calls. Formal runs use the actual full module globals. Native linking extracts each exact base-object declaration from its module source to omit unrelated callback tables while retaining default ASan global instrumentation; no function body is replaced. Six negative controls validate the true zero/frame assertions and reject the false claim that clearing also resets a non-NULL context pointer.

SNMPv3 and the selected MIB are enabled; VACM also enables agent VACM support. The default Typed model retains its incompatible structure/byte warnings. The external memset model is assumed for zero fill; no libc implementation, synchronization or secure-erasure property is proved. Known out-of-range fill-value model defects are avoided in callers by using representable signed-char fill values. No source implementation, library model or axiom changed.

The first supplemental run completed five functions and then encountered a missing command file because the main run was still preparing the sixth. That incomplete run is preserved. The complete supplemental replay ran after the main batch finished. Frozen-input checks, native caller type checks, executable-token/preprocessing comparisons, 31 policy tests and 15 feature tests pass.

Replay from CycloneTCP into fresh directories, waiting for the main command to finish before companions:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/mib-temp-reset-selection.json --out FRESH --jobs 2 --prover-jobs 2 --timeout 1 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_mib_temp_reset_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_mib_temp_reset_dependencies.py --run FRESH --out FRESH_DEPS
python3 proof/frama-c/codebase/verify_mib_temp_reset_native_contexts.py --run FRESH --out FRESH_TYPES
python3 proof/frama-c/codebase/verify_mib_temp_reset_native.py --run FRESH --out FRESH_NATIVE
~~~

The main command remains unproved. Each target has an explicit no-direct-RTE exception because its body only calls memset with a global subobject and its sizeof; the callee validity obligations remain in the independent schedule.
