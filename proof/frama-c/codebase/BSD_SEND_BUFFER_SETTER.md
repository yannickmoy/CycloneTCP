# BSD send-buffer setter

[Evidence](bsd-send-buffer-setter-results.json), [annotation patch](bsd-send-buffer-setter-annotations.patch).

socketSetSoSndBufOption passes **76/76 independent obligations**, including thirteen runtime/initialization checks, with the actual socketSetTxBufferSize body expanded. Actual helper proofs separately pass **79/79**: socketSetTxBufferSize 44, tcpGetState 19, errno 4, netLock/netUnlock 5 each and two empty no-RTOS mutex frame goals. The empty mutex no-RTE exceptions are explicit.

The original object, context, initialization and separation requirements are retained. The contract admits all signed input values and lengths, uint32 socket types/states and size_t old buffer values, including an uninitialized old buffer. Short lengths store EFAULT and return SOCKET_ERROR. Other lengths return SOCKET_SUCCESS even when the helper rejects the request. The buffer changes only for a STREAM socket in CLOSED state with converted size in 1..TCP_MAX_TX_BUFFER_SIZE (22880 here). Negative inputs become large size_t values and are rejected. Rejections preserve the buffer; non-short calls preserve errno. This documents the existing ignored-helper-error behavior; production C is unchanged.

The containing-context caller passes sixteen supplemental goals and 136 checked properties, including all nineteen assertions. Four additional preconditions are Dead because the direct socketSetTxBufferSize(NULL,...) control returns before tcpGetState; they are explicitly excluded, not counted as proved. The retained original-call-graph caller also passes sixteen goals and all 128 properties. Eva alone proves fourteen caller assertions; WP closes five. Complete branch partitions distinguish types below/above STREAM and negative values from zero, preserving the full input domain while avoiding interval holes after unsigned conversion.

Dependency analysis uses original helper calls even though the independent target proof expands the helper. All five target From clauses, four socket-helper clauses, one TCP-state clause, the errno clause and all four lock/mutex frames validate. No fake old-buffer dependency was added to the changed behavior.

The first candidate passed 43/44 independent goals but retained one frame obligation and a From precision gap. Aligning the helper definition/declaration removed a broad unconditional write clause from the enabled contract; original requirements and other-profile fallback remain. The refined modular run passed 40/41, with the precise no-write call frame still unresolved. Its Qed diagnostic exposed a conservative call-effect obligation. Expanding the actual helper closed 76/76 without weakening the wrapper frame. WP reports unsupported inline statement specifications; the original helper contract is separately proved and the expanded executable body is checked directly. Unrelated function-pointer calls in unselected bodies are not part of this proof.

A partially prepared second run was explicitly stopped after a script assumed a header contract where only a declaration existed. Its partial outputs are retained and not accepted. The third-run negative checker initially expected the same goal count: adding the false model postcondition beside the true C/header contract instead adds one obligation. The corrected test proves 44/45 and rejects exactly the false accepted-value postcondition; check_wp refuses it. Positive proofs and native controls pass. Wrong-backend and nonempty errno-hook guards reject their deliberately mismatched profiles; ten actual custom-hook calls pass.

ASan/UBSan execute 4644867 setter calls and eighty direct helper calls. They span 4096 seeds in six signed partitions including range boundaries, three socket types and states including unknown values, three positions, seven signed lengths, all 256 object patterns and two valid contexts. Full Socket/input frames are checked per call and context frames per seed. Minimal initialization and NULL/containing-context helper controls are included. These finite controls do not exhaust the input domains.

Native token/preprocessing equality, strict caller compilation, frozen hashes, 31 policy tests and twelve feature tests pass. The final caller and dependency checkers were refined to classify unreachable NULL checks and retain original-call-graph From verification; only those affected companions were replayed. Raw main logs retain unreviewed_target. Review changes only the selected reviewed flag, checked against the original registry hash. No new axiom or installed library change was used.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/bsd-send-buffer-setter-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_bsd_send_buffer_setter_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_bsd_send_buffer_setter_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_bsd_send_buffer_setter_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_bsd_send_buffer_setter_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
python3 proof/frama-c/codebase/verify_bsd_send_buffer_setter_helpers.py --run FRESH --out FRESH_HELPERS
~~~
