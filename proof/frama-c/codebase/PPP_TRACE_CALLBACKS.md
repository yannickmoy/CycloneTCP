# Empty PPP lifecycle callbacks

[Evidence](ppp-trace-callbacks-results.json), [annotation patch](ppp-trace-callbacks-annotations.patch).

**Five callbacks are accepted for the feature-enabled profile below INFO tracing:** lcpThisLayerStarted, ipcpThisLayerStarted, ipcpThisLayerFinished, ipv6cpThisLayerStarted and ipv6cpThisLayerFinished. Each passes one independent frame goal, four supplemental caller goals and all fourteen selected caller properties. Fresh registered replays pass.

Their compiled bodies are empty. They require no readable or writable context, perform no memory effects, terminate and do not exit. NULL, one-past pointers, initially unwritten objects and read-only objects are permitted because context is never dereferenced. This is a proof of empty callback behavior, not a PPP state transition. lcpThisLayerFinished is deliberately absent: its actual body calls state-machine handlers and changes phase.

Each target has a reviewed no-RTE exception: the preprocessed definition contains only return, with no arithmetic, access or call that could generate a runtime guard. The exact parsed body is checked by the native replay driver. The independent report contains one actual frame goal; the console's additional Terminating/Unreachable bookkeeping is not added to that count. No From locations exist. Each assigns-nothing row validates separately; zero From rows are not presented as a dependency certificate.

Forty caller assertions cover return reachability, initially unwritten fields, one-past/NULL arguments, arbitrary full uint32 metadata preservation and read-only unwritten objects. Eva proves thirty and WP closes the ten arbitrary-value equalities. All seventy selected combined properties are Valid, with no selected union/cast or implicit separation warning. Unselected neighbor-contract merge warnings remain visible.

Native ASan/UBSan checks pass **7700 calls**, 1540 per function: 256 complete byte patterns, three object-array positions and two repeats (1536), plus NULL, initially unwritten, one-past and read-only controls. Complete array frames are checked. Global ASan instrumentation is explicitly disabled so the linker can discard unrelated PPP callback tables; global redzones are not checked by this run. The empty target bodies do not access globals. No callback stub substitutes for the original sources.

INFO-level controls retain fprintf, osSuspendAllTasks and osResumeAllTasks and select the explicitly unresolved logging contract. Native syntax and preprocessing controls preserve these branches. Their effects and termination remain open. The ordinary no-effects theorem must not be used for a logging-enabled build.

The first native driver's body-shape assertion expected an opening brace, while inventory.body_start points just after it. This verification-script issue was corrected; original failure/driver evidence is retained and both corrected and fresh registered native runs pass. Five strict native caller checks, token/preprocessing equality, frozen hashes, 31 policy tests and twelve feature tests pass. No executable C, library axiom or installed model changed.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/ppp-trace-callbacks-selection.json --out FRESH --jobs 2 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_ppp_trace_callbacks_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_ppp_trace_callbacks_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_ppp_trace_callbacks_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_ppp_trace_callbacks_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
~~~
