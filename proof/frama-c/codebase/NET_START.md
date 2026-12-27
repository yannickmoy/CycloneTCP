# Starting the no-RTOS stack

`netStart` is now reviewed for the actual **no-RTOS backend**. The production runner passes **29/29 independent goals**, including all 11 runtime checks. The actual `osCreateTask` helper passes 2/2. Executable C is unchanged; contracts are guarded so other backends remain explicitly unproved.

The contract covers NULL, every nonzero signed running value, and starting from zero. It gives exact result codes, flag/task-ID values, initialization, bounded writes and termination. Only fields actually read need initialization. Task parameters and previous output fields may remain unwritten; inactive contexts may be read-only. The backend returns the dummy ID 1 and never invokes the task: this is not a task-execution or concurrency proof.

Inlining the actual helper closes the modular result's remaining task-ID initialization obligation (34/35). Sign-partitioning the caller preserves the complete nonzero running domain and closes its remaining untouched-field assertion. The full companion passes **6/6 supplemental goals**, with 82 Valid properties, one Dead cleanup check and one deliberately false assertion; all eleven genuine assertions and four dependency clauses validate. The ordinary runner preserves its caller label **unproved**, solely because the unreachable failure cleanup is Dead (23 Valid/1 Dead); its 30 call preconditions are Valid.

**655,363 native calls** and **327,681 direct helper calls** pass ASan/UBSan, including complete context frames, fullwidth running patterns, signed extremes, partially initialized inputs and read-only inactive contexts. The original source units are linked using LTO; no definitions are omitted or replaced. An aborting callback is never invoked by the backend, and a direct positive control confirms SIGABRT.

Typed retains a warning on the unused conversion of the context to the backend's void-pointer parameter. That value is never dereferenced or returned; the converted task callback is never invoked. Raw warnings remain recorded. Five strict callers, a rejected false postcondition, unchanged executable preprocessing, stable inputs and 31 policy/15 feature tests pass. The original Qed-only baseline was 4/13.

[Evidence](net-start-results.json); [annotation and replay patch](net-start-proof.patch).

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/net-start-selection.json --out FRESH_MAIN --jobs 2 --prover-jobs 2 --timeout 1 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_net_start.py --run proof/frama-c/codebase/out-net-mac-third --scope general --implementation inlined --out FRESH_BODY
python3 proof/frama-c/codebase/verify_net_start_native.py --run proof/frama-c/codebase/out-net-mac-third --out FRESH_NATIVE
~~~

Use `--implementation modular` to retain the ordinary call boundary. For the original-contract diagnostic use `--scope baseline --baseline-tree proof/frama-c/codebase/out-net-start-next/before`.
