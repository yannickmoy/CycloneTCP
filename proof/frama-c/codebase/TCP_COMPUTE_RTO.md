# TCP retransmission-timeout calculation

`tcpComputeRto` is now reviewed in the pinned **no-RTOS, trace-below-DEBUG profile**. The production-source runner passes **78/78 independent goals**, including all53 generated RTE checks. The actual clock helper passes2/2. Canonical caller analysis passes24 target goals,55 target properties and63 call preconditions. Executable C and installed models are unchanged; other clock backends and DEBUG tracing remain explicitly unproved.

The contract establishes safety, termination, conditional write effects, the exact completion flag, output initialization, the1000..60000 timeout clamp, the first-estimate variance relationship and subsequent estimator bounds. It admits the full signed busy-flag domain and full uint32 sequence/time/estimator values, including unsigned wrapping. An idle socket needs only its busy field; a pending socket additionally needs the sequence fields. Timestamp, clock and estimator reads and output writability are required only when an estimate completes. Read-only inactive sockets and uninitialized untouched fields remain admitted. No separation or artificial protocol-sized arithmetic bounds were added.

The proof inlines the actual no-RTOS clock body and uses `-wp-alias-vars systemTicks`, with no additional memory-model hypotheses or union/cast warnings on the selected proof. It does not equate an entry or exit read of the volatile clock with the local sample. Native checks use stable single-thread ticks; clock accuracy and asynchronous updates are outside this result.

The original-contract baseline passed37/53. The first explicit contract passed95/95 but left six behavior-specific dependency clauses Unknown. Common conditional frames and explicit direct/control inputs reach the final78/78 schedule. These changes preserve the read/write domain; the changed denominator reflects frame obligations. A failed annotation-generator diagnostic is retained without counting any goals.

The mixed companion passes27/27 goals, seven genuine assertions and70 caller preconditions; **its return dependency remains Unknown**, while all four output dependencies validate. Separate idle, pending, active, arbitrary positive-busy and arbitrary negative-busy callers pass68/68 goals and all25 dependency instances. They retain arbitrary uint32 sequence, timestamp and estimator fields on the two nonzero-busy paths. Their properties are345 Valid,78 inactive-path Dead checks and five deliberately false assertions. This partitions the caller evidence without rewriting the mixed result. The independently proved exact completion postcondition also gives the functional return relation.

**2,380,034 ASan/UBSan calls** pass using the original target and actual clock:65,536 fullwidth patterns, six modular sequence distances, three full-range representative busy values, first/subsequent estimates,12^4 clock/estimator boundary combinations, read-only inactive inputs and complete Socket byte frames. The arithmetic oracle applies explicit modulo2^32 operations. These finite checks support exact implementation behavior; the formal contract does not claim complete RFC arithmetic accuracy.

Eight caller files pass strict native type checks. A false return postcondition is rejected,0/1. All31 policy and15 feature tests pass. The [annotation patch](tcp-compute-rto-annotations.patch) contains two guarded production contracts, the canonical caller, registry entries and maintained drivers. [Evidence](tcp-compute-rto-results.json) includes clause counts, exact schedules, hashes, failed diagnostics and separate source/helper/caller/dependency/native results.

Replay from `CycloneTCP` with fresh output directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/tcp-compute-rto-selection.json --out FRESH_MAIN --jobs 2 --prover-jobs 2 --timeout 1 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_tcp_compute_rto.py --run proof/frama-c/codebase/out-net-mac-third --out FRESH_BODY
python3 proof/frama-c/codebase/verify_tcp_compute_rto_context.py --run proof/frama-c/codebase/out-net-mac-third --proof-run FRESH_BODY --out FRESH_CONTEXTS
python3 proof/frama-c/codebase/verify_tcp_compute_rto_native.py --run proof/frama-c/codebase/out-net-mac-third --out FRESH_NATIVE
~~~

To reproduce the original baseline, add `--baseline --baseline-tree proof/frama-c/codebase/out-tcp-compute-rto-next/before` to the body-driver command. Its diagnostic source snapshot is intentionally retained.
