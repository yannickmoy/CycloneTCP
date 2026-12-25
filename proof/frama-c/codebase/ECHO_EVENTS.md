# Echo TCP event selection

[Evidence](echo-events-results.json), [annotation patch](echo-events-annotations.patch).

echoServerRegisterTcpConnectionEvents is registered with **34/34 independent WP goals**. Caller replays close **7** supplemental goals and all **104** selected properties, with no Dead properties. Both From clauses validate. All **12** caller assertions and **54** call preconditions are live and Valid.

For exactly ECHO_TCP_CONNECTION_STATE_OPEN, the function copies the socket pointer and selects TX_READY when bufferPos < bufferLen, RX_READY otherwise. All other uint32 enum states leave the output untouched. The full size_t domains are retained, including positions/lengths beyond the actual buffer capacity: this function does not access buffer contents. The socket may be NULL, live or one-past, and is never dereferenced. Inactive calls admit NULL/one-past event descriptors and do not require initialized socket/length fields.

The first independent attempt left pointer-copy runtime checks and output initialization open. A guarded NULL-or-object-pointer requirement now states the validity needed when copying the stored socket pointer; it requires no writable/readable socket object. From additionally identified the branch's position/length dependencies for the socket assignment, now explicitly included. A printed caller goal showed unconstrained inactive output writes from the modular union of behavior frames. A redundant, proved conditional global frame now makes the write guard explicit. Original inactive/active behaviors remain; no input value or caller branch was discarded. The initialization postcondition produced goals with unconstrained initialization maps. Splitting its conjuncts, explicit Post labels and conditional global initialization predicates did not close the independent goals. A full-source control disabling aggressive initialization-hypothesis filtering passed all 34 goals, including both initialization postconditions by Qed. The runner now supports a boolean filter_init option; only this target sets it false, producing -wp-no-filter-init in independent and caller replays. Default behavior for other targets is unchanged. The final separate initialization clauses preserve the original conjunction. The installed model is unchanged.

No blanket connection/output separation is imposed. Postconditions refer to the entry socket and entry comparison, and the frame permits only the two output fields. Caller/native objects are separate; those checks additionally demonstrate preservation of the complete connection, socket objects, output flags and padding. No helper, executable C or installed-model changes were needed.

Native ASan/UBSan checks execute **4784116 actual calls**. They exercise three 65536-value uint32 state partitions, all comparison outcomes, four socket identities and inactive NULL outputs. Active controls cover every pair of eight size_t boundary values over 256 object patterns. Formal callers leave buffer contents and socket pointees unwritten. Stable hashes, token/native-preprocessing equality, strict native caller type checking, 31 policy tests, twelve feature tests, eight runner tests and seventeen verifier tests pass. A WP pedantic warning about the redundant global pointer frame lacking its own From clause is retained; both behavior-specific dependency clauses validate separately. No incompatible-cast, union or implicit memory-model hypothesis warning is reported for the selected proof.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/echo-events-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_echo_events_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_echo_events_dependencies.py --run FRESH --out FRESH_FROM
python3 proof/frama-c/codebase/verify_echo_events_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_echo_events_native_contexts.py --run FRESH --out FRESH_TYPES
~~~
