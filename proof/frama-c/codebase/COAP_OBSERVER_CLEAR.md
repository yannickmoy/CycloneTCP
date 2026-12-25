# Conditional CoAP observer clearing

[Evidence](coap-observer-clear-results.json), [annotation patch](coap-observer-clear-annotations.patch).

`coapServerDeleteObserver` remains independently unproved at **9/15 goals**, with both runtime checks Valid. The six remaining obligations concern byte clearing, state/initialization mapping, memset validity and the active frame. The registry flag remains false.

The contract preserves the actual distinction between inactive and active observers. An UNREGISTERED observer is untouched: only its readable, initialized state is required, so the object may be read-only and its other fields may be unwritten. Every nonzero underlying uint32 enum value takes the clearing path and requires writable object bytes. That path clears all bytes, including padding, and resets the state to UNREGISTERED. No enum-value, separation or prior-byte-initialization restriction was invented.

The constructed actual-body callers pass **6/6 supplemental goals and 48 selected properties**, including ten assertions. The active From clause validates. Callers cover inactive unwritten fields, every nonzero uint32 state value, all 256 signed-char fill patterns, repeated calls and a read-only inactive object. These results remain distinct from the unresolved universal active-byte theorem.

A separate explicit **inactive-contract specialization passes 9/9 independent goals, including both runtime checks**. It uses the original complete C function body and takes only the maintained inactive behavior's assumption (`state == UNREGISTERED`) as an additional entry condition. Both C and H contracts are specialized consistently, selected source paths and normalized contracts are checked, and native preprocessing is identical. It establishes the inactive path only; the maintained full-domain contract is unchanged.

ASan/UBSan pass **786,531 actual calls** over 65,536 uint32 enum patterns, eight edges, three output positions, constant/patterned byte fills and repeated calls. Full byte comparisons verify that inactive non-state data is preserved while active objects are zeroed. Fresh unwritten fields and read-only inactive storage are included. Two negative proof controls validate the real state/frame and reject false clearing of inactive data or false retention of an active byte.

The ordinary supplied profile enables the CoAP server and observe support and compiles below INFO tracing. No trace override was added; the normalized target contains only the state test and memset. INFO-enabled tracing retains an unresolved branch because it adds external stream effects. The external memset model is assumed for zero fill; no libc implementation proof is claimed.

The first inactive behavior selection produced only frame goals and was rejected for missing RTE. The first specialization attempt caught an original header taking precedence over the overlay and stopped before proof. The final view explicitly redirects that header include, checks both specialized declarations, retains all RTE and verifies identical native preprocessing. Neither failed attempt is counted as a safety proof.

Native caller typing, executable-token/preprocessing checks, frozen-input checks, 31 policy tests and 15 feature tests pass. No executable source, library model or axiom changed.

Replay from CycloneTCP into fresh directories, completing the main run before companions:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/coap-observer-clear-selection.json --out FRESH --jobs 2 --prover-jobs 2 --timeout 1 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_coap_observer_clear_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_coap_observer_clear_dependencies.py --run FRESH --out FRESH_DEPS
python3 proof/frama-c/codebase/verify_coap_observer_clear_inactive.py --run FRESH --out FRESH_INACTIVE
python3 proof/frama-c/codebase/verify_coap_observer_clear_native_contexts.py --run FRESH --out FRESH_TYPES
python3 proof/frama-c/codebase/verify_coap_observer_clear_native.py --run FRESH --out FRESH_NATIVE
~~~

The full main command remains unproved; the inactive specialization is a separate, narrower theorem.
