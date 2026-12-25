# IPv6 default settings

[Evidence](ipv6-defaults-results.json), [annotation patch](ipv6-defaults-annotations.patch), [caller replay](verify_ipv6_defaults_context.py).

slaacGetDefaultSettings passes **16/16 independent WP goals** and ndpRouterAdvGetDefaultSettings passes **80/80**. Both are registered in the recorded feature profile. Caller replays close **8/8 supplemental goals and all 170 selected properties**. All 24 From locations validate. Eva proves 52 of 56 caller assertions directly and WP closes the remaining four. Unreachable properties from other functions are excluded.

Each contract requires writable settings storage, with no initialized old fields or extra separation requirement. It specifies exact defaults, initialized assigned fields, termination and field-level write effects. SLAAC initializes four fields; the router-advertisement initializer sets twenty fields, including interval arithmetic, flags, prefix/route/context list pointers and lengths, and the callback. In the recorded profile NDP_MAX_RTR_ADVERT_INTERVAL is 600000, yielding a 200000 minimum interval and 1800-second default lifetime. Other macro configurations are not certified by this run.

Callers begin with assigned fields unwritten, then repeat initialization after changing scalar fields and storing a one-past interface pointer. They check exact defaults, initialization, arbitrary neighboring sentinels and the unwritten interface pointee. The independent proof permits all old field contents. There are no callees, loop annotations, callback-effect assumptions or executable changes. Two primary contracts and matching header copies contain two requirements, 48 postconditions, two From statements, two termination clauses and two no-exit clauses.

Native preprocessing equivalence, strict native caller type checks, stable input hashes, 30 policy tests and nine feature tests pass. No installed model changed. Typed-memory logs contain no incompatible-cast, union or implicit-separation warning. Generic unsupported alignment/function-call guard warnings are retained; the selected functions neither cast storage nor call pointers. Supplemental artifacts use final production hashes. These are configuration-initialization proofs; existing checkpoints for other functions remain historical and source-bound.

Replay from the CycloneTCP root into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/ipv6-defaults-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_ipv6_defaults_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_ipv6_defaults_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_ipv6_defaults_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXT
~~~
