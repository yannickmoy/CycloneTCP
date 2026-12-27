# WebSocket timeout propagation

`webSocketSetTimeout` is now reviewed in the enabled WebSocket/no-RTOS configuration: **24/24 independent goals**, including all seven runtime checks. The actual socket helper closes 20/20 plus twelve lock/mutex goals. The production runner separately confirms both setters, with 24/24 and 20/20 goals. Executable C is unchanged.

The contracts specify exact return codes, both stored timeout values, initialization, bounded writes and termination. They retain the full uint32 timeout domain, NULL handles/sockets, partially initialized standalone or embedded sockets and read-only network contexts. No separation is required. The socket helper now needs only its actual input/output fields and a readable network context, rather than whole-object writability. An explicit NULL-or-object-pointer condition closes the wrapper's initial 23/24 pointer-value gap.

The full companion closes **16/16**, with 118 Valid properties and one deliberately false assertion; all eight genuine assertions and five dependency clauses validate. Canonical wrapper and socket callers have respectively 21/19 Valid target properties and 32/12 Valid call preconditions. A concrete socket caller replaces an earlier unconstrained generated parent pointer whose readability was Unknown; the independent theorem remains general.

**524,290 native wrapper calls** and **262,145 direct socket calls** pass ASan/UBSan, including 65,536 embedded layouts, fullwidth timeout patterns, complete object frames, partial initialization and read-only network contexts. All four original source units are used without omissions or replacement helpers.

Five strict callers, two rejected false postconditions, token/preprocessing/body audits, stable hashes and 31 policy/15 feature tests pass. The original Qed-only baseline was 5/12. An initial annotation-formatting check failure is retained; no verifier policy or installed model was changed.

[Evidence](websocket-timeout-results.json); [annotation and replay patch](websocket-timeout-proof.patch).

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/websocket-timeout-selection.json --out FRESH_MAIN --jobs 2 --prover-jobs 2 --timeout 1 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_websocket_timeout.py --run proof/frama-c/codebase/out-websocket-init-first --scope general --out FRESH_BODY
python3 proof/frama-c/codebase/verify_websocket_timeout_native.py --run proof/frama-c/codebase/out-websocket-init-first --out FRESH_NATIVE
~~~

For the original-contract diagnostic use `--scope baseline --baseline-tree proof/frama-c/codebase/out-websocket-timeout-next/before`.
