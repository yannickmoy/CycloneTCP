# mDNS responder settings and controls

[Evidence](mdns-controls-results.json), [annotation patch](mdns-controls-annotations.patch), [caller replay](verify_mdns_controls_context.py), [dependency replay](verify_mdns_controls_dependencies.py), [INFO-trace check](verify_mdns_controls_trace.py).

Four functions are registered as proved in the recorded profile, totaling **106/106 independent WP goals**:

| Function | Goals | Result |
| --- | ---: | --- |
| `mdnsResponderGetDefaultSettings` | 16/16 | Initializes the four settings fields to their actual defaults |
| `mdnsResponderStart` | 36/36 | Sets running TRUE and state INIT; NULL returns invalid-parameter error |
| `mdnsResponderStop` | 36/36 | Sets running FALSE and state INIT; NULL returns invalid-parameter error |
| `mdnsResponderGetState` | 18/18 | Returns the stored state without writes |

Default settings require writable storage but no old field initialization. The interface and callback become NULL; announcement count and TTL receive their configured defaults. The contract initializes individual fields without making a padding-byte claim. Caller controls include a fresh object inside an envelope with arbitrary adjacent markers, replacement of old settings holding a one-past interface and a compatible callback address, and confirmation that the interface pointee remains unwritten. The callback is not invoked.

Start/stop require a valid non-NULL context with an initialized valid network-context pointer; old running/state values may remain unwritten. No context/network-context separation is introduced. The getter requires readable context, an initialized valid network pointer and initialized state, retaining every unsigned 32-bit state value including unnamed values. Its body does not support NULL context. TTL and parent pointers are preserved; callback, interface, hostname and mutex storage may remain unwritten.

The ordinary combined runs contain **80 Valid body properties and 36 Valid caller requirements**. Complete replay passes **38/38 supplemental goals and all 255 selected properties**. All **13 normalized From properties** validate. All **48 controls** pass: Eva closes 41 directly and WP closes seven remaining equalities. The actual `netLock`, `netUnlock` and pinned no-RTOS mutex helpers pass **12/12 closure goals**, without being counted as new meaningful functions. All four native caller type checks and native preprocessing comparisons pass.

Start/stop include INFO trace calls. The accepted profile already has tracing below INFO; no new feature override disables logging. Their contracts explicitly use an unresolved fallback when `MDNS_TRACE_LEVEL >= 4`, matching the pinned INFO threshold. A separate INFO-enabled parse/native check confirms that task-suspend, fprintf and task-resume calls remain in both bodies, the unresolved contracts are selected, and native preprocessing still matches the pre-annotation source. Logging effects are not certified. The network operations additionally use the actual no-RTOS backend; arbitrary RTOS effects are not certified.

Contracts are definition-side, avoiding public-header include cycles with the complete network-context layout; old unresolved header candidates were removed. All accepted inputs remained unchanged. The 29 policy tests and nine feature tests pass. No executable C or installed model changed. These are source-bound results for the recorded enabled responder and x86_64 layout, not a certificate for other feature/trace/RTOS profiles.

Replay from the CycloneTCP root into fresh directories:

```sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/mdns-controls-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_mdns_controls_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_mdns_controls_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_mdns_controls_helpers.py --run FRESH --out FRESH_HELPERS
python3 proof/frama-c/codebase/verify_mdns_controls_native_contexts.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_mdns_controls_trace.py --run FRESH --out FRESH_TRACE
```
