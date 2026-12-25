# Event-backed context deinitialization

[Evidence](event-deinit-results.json), [annotation patch](event-deinit-annotations.patch).

`echoServerDeinit`, `tftpServerDeinit` and `dhcpv6RelayDeinit` each pass **11/16 independent WP goals**. The remaining pointer-value, memset validity, byte initialization, zero-value and frame obligations keep all three independently unproved and unreviewed.

The contracts describe the actual no-RTOS path: NULL does nothing; a non-NULL writable context is cleared byte by byte, including padding. Prior context/event initialization is not required. The actual `osDeleteEvent` body is empty in this backend. Its no-effects contract is verified against that body in all three profiles, with one scheduled goal per profile and an explicit no-direct-RTE exception. No resource-deletion or synchronization property is asserted for another RTOS.

The constructed actual-body callers pass **18/18 supplemental goals and 87 selected properties**, including 18 assertions. They cover NULL, fresh unwritten context/event storage, all 256 signed-char fill patterns and repeated clearing. All three From clauses validate. These stated-context results do not settle the independent structure/byte mapping obligations. The external memset model remains an assumption for zero fill; no libc implementation proof is claimed.

ASan/UBSan pass **13,830 actual calls**. They exercise fresh objects, NULL, all 256 constant/patterned byte seeds, three object positions, repeated clearing and complete surrounding-byte frames. Actual deinitializers and the actual Common no-RTOS helper are linked without replacement functions. Three negative controls validate the genuine initialized/zero outcome and reject a false nonzero byte, with valid reached call preconditions.

Matching contracts are present at declarations and definitions. Other RTOS branches remain unresolved. Native caller typing, executable-token/preprocessing comparisons, frozen-input checks, 31 policy tests and 15 feature tests pass. No executable source, installed library model or axiom changed. The new helper interface describes and verifies the existing empty no-RTOS body.

Replay from CycloneTCP into fresh directories, completing the main run before companions:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/event-deinit-selection.json --out FRESH --jobs 2 --prover-jobs 2 --timeout 1 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_event_deinit_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_event_deinit_helpers.py --run FRESH --out FRESH_HELPERS
python3 proof/frama-c/codebase/verify_event_deinit_dependencies.py --run FRESH --out FRESH_DEPS
python3 proof/frama-c/codebase/verify_event_deinit_native_contexts.py --run FRESH --out FRESH_TYPES
python3 proof/frama-c/codebase/verify_event_deinit_native.py --run FRESH --out FRESH_NATIVE
~~~

The main command remains unproved. Each target has one generated pointer-value check; none is silently omitted by the no-direct-memory-access metadata exception.
