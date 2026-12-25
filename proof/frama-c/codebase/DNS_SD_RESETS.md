# DNS-SD service-state reset loops

[Evidence](dns-sd-resets-results.json), [annotation patch](dns-sd-resets-annotations.patch).

Both functions are independently proved and registered: dnsSdResponderStartProbing **39/39** and dnsSdResponderLinkChangeEvent **30/30**. The unrestricted proofs include initialized reads, loop safety, frames and termination. Supplemental caller goals: **18**, all passing; live Valid properties: **200**. All five From clauses validate. All **26** caller assertions and **104** call preconditions are live and Valid. **18** residual-loop properties after four unfolded iterations are excluded from successes.

Each non-NULL context resets every service state to MDNS_STATE_INIT and initializes it, preserving other fields. NULL returns immediately; StartProbing returns ERROR_INVALID_PARAMETER for NULL and NO_ERROR otherwise. Only numServices must be initialized in an empty context: the services pointer can remain unwritten, NULL or one-past. Nonempty service storage must be writable and separated from the context's count and table-pointer fields. The count retains its full uint_t domain, and old states and unrelated service fields need no initialization. No callback runs.

The first profile parse exposed a declaration parameter named interface where the definition uses context; the header annotation now follows its actual parameter without changing C. The first independent attempt left loop count/initialization and frame obligations open. Printing the goals exposed a write region depending on the loop-havoced count. Referring explicitly to entry-state table/count in the loop frame closed the complete schedules, without changing preconditions or C. A diagnostic cloned-source run passed 39 goals before both production annotations were rerun.

Caller setup now uses four explicit field assignments instead of an unannotated initialization loop. The caller and dependency replays unfold four iterations at initial parsing, matching their bounded four-service table; this is separate from the independent unbounded loop proofs. An earlier placement of the unfolding option after RTE forced reparsing and duplicate strategy definitions; that failed run is retained. The final replay keeps the setting in the first command segment. No live caller assertion or call precondition is classified Dead.

Native ASan/UBSan checks execute **7077892 actual calls**: both functions, three 65536-value uint32 old-state partitions, counts zero through eight, paired NULL calls, and empty NULL/one-past tables. Full context and service objects are compared, including untouched suffix states and unrelated fields. Formal callers additionally leave old states and unrelated metadata unwritten. Stable hashes, token/native-preprocessing equality, two strict native caller checks, 30 policy tests and twelve feature tests pass. No callee, installed-model or executable C change was needed.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/dns-sd-resets-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_dns_sd_resets_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_dns_sd_resets_dependencies.py --run FRESH --out FRESH_FROM
python3 proof/frama-c/codebase/verify_dns_sd_resets_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_dns_sd_resets_native_contexts.py --run FRESH --out FRESH_TYPES
~~~
