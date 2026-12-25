# PPP restart-zero callbacks and timestamps

[Evidence](ppp-zero-clock-results.json), [annotation patch](ppp-zero-clock-annotations.patch).

**lcpZeroRestartCount, ipcpZeroRestartCount and ipv6cpZeroRestartCount each pass 9/9 actual-body goals**, totaling **27**, after removing only the clock declaration contract and inlining its pinned implementation. The actual clock separately passes two goals in each of three profiles (six checks of one helper). Ordinary modular verification remains **36/39**: `typed_<function>_ensures_3`, timestamp initialization, remains open for each. Their ordinary registry entries remain unreviewed.

Each caller passes **5/5** supplemental goals and **32/32** selected properties: totals **15** and **96**, with no selected Dead properties. All six target From clauses and the clock's From clause in every caller validate. Eva proves 27 of thirty caller assertions; WP closes three.

The contracts require writable PppContext storage and initialized systemTicks. Each function zeroes and initializes its own FSM's restart counter and initializes its timestamp, preserving all other fields. Destination fields, unrelated local state/identifier/failure counter and other FSM counters may initially be unwritten. Full uint32 ticks and metadata markers are retained in the caller, including repeated calls. No separation requirement or new clock axiom is added. Exact sampled times are checked natively; no exact volatile-time postcondition is claimed.

The accepted scope is the existing below-INFO tracing profile with the pinned default no-RTOS clock and identity conversion. INFO tracing and other OS backends retain open-ended contracts. Separate INFO parse/native-preprocessing checks confirm the logging calls and unresolved contract branches remain present; they are not counted as proofs. Body replay checks token equality, absence of the inlined callee contract/call, and native preprocessing equality. Generated configurations/interfaces/commands/clock views are included in stable input hashes.

Native checks execute **2359296 actual calls** (786432 per function) across three uint32 tick partitions, four old-counter patterns and 256 complete context/guard byte patterns. Exact zero/timestamp values and complete context/guard/global-clock frames pass. The first native build failed to link because ASan global registrations retained unrelated callback tables and uncalled full-stack dependencies. The final harness uses `--param=asan-globals=0`: stack/heap ASan and UBSan remain enabled, but global memory is not ASan-instrumented. No target execution occurred in the failed attempt. The original driver and link diagnostics are preserved; the native-only flag change leaves production source/contracts and formal profiles unchanged.

Three strict native caller checks, token/preprocessing equality, INFO preprocessing equality, stable hashes, 31 policy and twelve feature tests pass. No executable C or installed-model changes. Native runs are single-threaded and do not close the ordinary modular initialization goals.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/ppp-zero-clock-selection.json --out FRESH --jobs 2 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_ppp_zero_clock_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_ppp_zero_clock_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_ppp_zero_clock_body.py --run FRESH --out FRESH_BODY
python3 proof/frama-c/codebase/verify_ppp_zero_clock_helpers.py --run FRESH --out FRESH_HELPERS
python3 proof/frama-c/codebase/verify_ppp_zero_clock_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_ppp_zero_clock_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
~~~
