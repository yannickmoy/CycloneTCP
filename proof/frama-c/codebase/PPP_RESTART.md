# PPP restart-counter initialization

[Evidence](ppp-restart-results.json), [annotation patch](ppp-restart-annotations.patch), [caller replay](verify_ppp_restart_context.py), [native and trace controls](verify_ppp_restart_native.py).

`lcpInitRestartCount`, `ipcpInitRestartCount`, and `ipv6cpInitRestartCount` each pass **4/4 independent WP goals**, totaling **12/12**, including write-safety checks. All three are registered as proved under their contracts. Each requires writable context storage, writes and initializes exactly its FSM restart counter, and stores the full unsigned input value. The old context fields need not be initialized. There are no callees in the certified profile and no added body assertions or assumed lemmas. Definition and declaration contracts match.

The profile enables PPP and the relevant IPv4/IPv6 implementation. The proof explicitly requires **`PPP_TRACE_LEVEL < 4`**, including an undefined trace macro, which is the existing profile. With INFO tracing enabled, each function calls the real logging and task-suspension routines. Parse and native checks retain those calls and select an explicitly unresolved contract; logging effects and other RTOS profiles are not certified. No logging code or executable C was changed.

The same-process caller/From replay passes **27/27 supplemental goals** and **all 99 selected properties**. All **three From clauses** validate. The **51 caller assertions** cover arbitrary 32-bit values, an initially unwritten context, initialization of the chosen counter, unwritten unrelated FSM fields and pointers, repeated zero/maximum/arbitrary stores, and preserved initialized fields and surrounding guards. Eva validates 33 assertions directly; WP closes the remaining 18. The ordinary combined runs separately validate 18 body properties and 12 caller preconditions. No Dead property is counted as positive evidence.

Native GCC/UBSan controls execute **9,216 actual calls**: 12 boundary/sample values across all 256 initial byte patterns, for each function. They compare the complete surrounding object representation with an expected single-field update. These finite controls supplement the full-domain independent proof. All three caller contexts pass native type checking. Native preprocessing equivalence, unchanged-input checks, goal-integrity checks, 29 policy tests and nine feature tests pass. Evidence is bound to the recorded sources and configurations.

Replay from the CycloneTCP root into fresh directories:

```sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/ppp-restart-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_ppp_restart_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_ppp_restart_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_ppp_restart_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXT
python3 proof/frama-c/codebase/verify_ppp_restart_native.py --run FRESH --out FRESH_NATIVE
```
