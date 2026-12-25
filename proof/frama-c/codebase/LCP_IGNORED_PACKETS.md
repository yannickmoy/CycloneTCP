# LCP ignored-packet handlers

[Evidence](lcp-ignored-packets-results.json), [annotation patch](lcp-ignored-packets-annotations.patch).

**lcpProcessEchoRep and lcpProcessDiscardReq pass two independent goals each**, ten supplemental caller goals and all 46 selected caller properties. Both constant-result From clauses validate. They are registered for the explicit **PPP-enabled, below-INFO tracing profile**.

Each compiled body returns NO_ERROR and ignores both arguments. No memory writes, dereferences, arithmetic or calls remain. The no-direct-RTE exceptions are based on parsed-body audits. These are constant-success handlers, not packet validators; no packet-processing or logging guarantee is inferred. Contracts impose no pointer validity, initialization, value or separation requirement on the unused arguments.

The 28 caller assertions all validate after WP; 22 pass in Eva alone. Controls cover NULL combinations, unwritten objects, one-past pointers, read-only objects, arbitrary uint32 context fields and arbitrary uint8 identifiers. Exact status and unchanged fields are checked. No selected Dead property is counted.

ASan/UBSan pass **18440 calls**: all 256 old-byte patterns, three context and three packet positions, four pointer modes including NULL and shared storage, whole-array frames after each call, and four additional minimal controls per handler. Global ASan instrumentation is disabled to permit linker garbage collection of unrelated callback tables, so global redzones are not checked. Assertions remain enabled; stack and undefined-behavior checks run.

INFO tracing is separately preprocessed and native-type-checked. Its actual fprintf, task-suspend and task-resume calls remain present; its contract remains explicitly unresolved. No logging effects or backend termination are certified. Ordinary and INFO preprocessing match the saved production source, and executable C tokens are unchanged.

The first native checker rejected Frama-C's normalized return temporary after the first handler's runtime checks passed. Its accepted token forms were extended to that exact constant assignment-and-return sequence; only the affected native companion was replayed. Original evidence and checker are retained, and target C/H/contracts/profile are unchanged. Metadata registration changes only the two reviewed flags. Input hashes, strict caller builds, 31 policy tests and fourteen feature tests pass.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/lcp-ignored-packets-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_lcp_ignored_packets_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_lcp_ignored_packets_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_lcp_ignored_packets_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_lcp_ignored_packets_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
~~~
