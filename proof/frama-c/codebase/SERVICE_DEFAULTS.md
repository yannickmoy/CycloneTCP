# Service default settings

[Evidence](service-defaults-results.json), [annotation patch](service-defaults-annotations.patch), [caller replay](verify_service_defaults_context.py).

Four feature-enabled initializers pass **108/108 independent WP goals**: dnsSdResponderGetDefaultSettings 24, igmpRouterGetDefaultSettings 24, igmpSnoopingGetDefaultSettings 32 and natGetDefaultSettings 28. All four are registered. Caller replays close **16/16 supplemental goals and all 215 selected properties**. All 27 From locations validate; 63 of 71 caller assertions close directly in Eva and the remaining eight close in WP. Unreachable properties from other functions are excluded.

Each contract requires only a writable settings object and specifies the exact values, initialization and frame of every assigned field. There are no callees, loop invariants, assumed callback effects or extra separation requirements. Matching header and definition contracts contain four primary requirements, 54 postconditions, four From statements, four termination clauses and four no-exit clauses.

Callers begin with every assigned field unwritten, check defaults and initialization, then repeat initialization after changing scalar fields and storing a one-past interface pointer. Arbitrary neighboring sentinels and the unwritten interface pointee survive. NAT sets the private-interface count to zero but does not touch the private-interface array: both the field-level frame and a caller assertion retain this behavior. These results concern configuration initialization, not operation of the protocols.

Production C tokens and native preprocessing are unchanged. Strict native caller type checks, stable input hashes, 30 policy tests and nine feature tests pass. No installed model changed. Typed-memory logs contain no incompatible-cast, union or implicit-separation warning. Generic unsupported alignment/function-call guard warnings are retained; these functions neither cast storage nor call pointers. Supplemental artifacts use the final production hashes; registration changes reviewed metadata only. Other proof checkpoints remain historical and source-bound.

Replay from the CycloneTCP root, using fresh output directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/service-defaults-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_service_defaults_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_service_defaults_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_service_defaults_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXT
~~~
