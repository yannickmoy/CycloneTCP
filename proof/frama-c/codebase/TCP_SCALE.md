# Enabled TCP window-scale computation

[Evidence](tcp-scale-results.json), [annotation patch](tcp-scale-annotations.patch), [caller replay](verify_tcp_scale_context.py), [native checks](verify_tcp_scale_native.py).

`tcpComputeWindowScaleFactor` passes **26/26 independent WP goals**, including seven RTE goals. The caller replay closes **16/16 supplemental goals and all 55 selected properties**. Its From clause validates; Eva proves eight of thirteen caller assertions directly and WP closes the remaining five. No Dead property is counted.

The proof explicitly enables TCP_WINDOW_SCALE_SUPPORT for core/tcp_misc.c. The default empty branch is not counted as a production success. The override has a regression test and does not change the core/tcp.c profile; unrelated historical core/tcp_misc.c proofs are not automatically recertified.

The function converts the full 64-bit size_t receive-buffer size to uint32_t, then stores the least shift that makes that 32-bit value fit within UINT16_MAX. The result is initialized and lies between zero and sixteen. The contract requires only a readable initialized receive-buffer size and writable output field, with no numerical input cap, old output initialization, whole-socket initialization or separation requirement. All other fields remain unchanged.

Consequently UINT32_MAX produces shift 16 and size_t value 2^32 produces shift zero. These describe the existing C behavior; this proof does not establish protocol-wide constraints or a reachable caller defect. Native tests confirm the conversion across three upper-size_t patterns.

Three loop invariants retain the shift bound, exact right-shifted window and minimality condition. The existing initialization invariant, frame and decreasing window variant remain. The initial ordinary strategy closed 25/26 goals and left bound preservation unresolved. A built-in checked Wp.range split on shifts 0 through 16 closes that goal, including both out-of-range branches; the log records 19/19 Qed children. This adds no assumption, axiom, admitted goal or body assertion. The From clause explicitly includes the receive-buffer size as a control dependency as well as a value dependency.

The caller uses a full size_t value with initially unwritten output, then checks UINT32_MAX, 2^32, 65535 and 65536. It verifies exact fitting/minimality, initialization, capacity preservation, arbitrary surrounding sentinels and an unwritten unrelated socket type. Native ASan/UBSan tests execute **393456 actual calls**, using an independent count-of-thresholds oracle, every low-16-bit and high-16-bit partition at three upper-size_t patterns, all scaling threshold neighborhoods, and complete Socket object comparisons. These finite native tests supplement the independent proof.

One primary contract and one matching header copy contain three enabled requirements, four enabled postconditions, one From statement, termination and no exit. The disabled annotation branch assigns nothing and requires no object, but that empty configuration is excluded from the accepted result here. Four loop invariants total, one local frame and one variant are retained. The separate strategy unit has two checked strategy declarations.

Independent and caller logs have no incompatible-cast, union or implicit-separation warning. Stable input hashes, native preprocessing equivalence, strict native caller type checks, 30 policy tests, eleven feature tests and eight runner tests pass. No executable C or installed model changed.

Replay from the CycloneTCP root into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/tcp-scale-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_tcp_scale_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_tcp_scale_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_tcp_scale_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXT
python3 proof/frama-c/codebase/verify_tcp_scale_native.py --run FRESH --out FRESH_NATIVE
~~~
