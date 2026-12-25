# BSD receive-buffer setter

[Evidence](bsd-receive-buffer-setter-results.json), [annotation patch](bsd-receive-buffer-setter-annotations.patch).

socketSetSoRcvBufOption passes **96/96 independent obligations**, including fourteen runtime/initialization checks, with the actual socketSetRxBufferSize body expanded. Actual helper proofs separately pass **123/123**: socketSetRxBufferSize 62, tcpComputeWindowScaleFactor 26, tcpGetState 19, errno 4, netLock/netUnlock 5 each and two empty no-RTOS mutex frame goals. Empty mutex no-RTE exceptions are explicit.

TCP_WINDOW_SCALE_SUPPORT is explicitly enabled for the BSD options proof profile; a regression test pins the override. This exercises the actual scale computation instead of its disabled branch. Earlier BSD results retain their original profiles and hashes and are not recertified by this change. The existing TcpScale strategy closes its general loop-bound obligation with a checked finite range split (nineteen Qed children), without new assumptions or axioms.

Original object/context validity, initialized input/context/type/state/receive-buffer and separation requirements are retained. The wrapper admits all signed input values and lengths, uint32 socket types/states, size_t old buffer values and an initially uninitialized shift. Short lengths store EFAULT and return SOCKET_ERROR. Other lengths return SOCKET_SUCCESS even when the helper rejects the size or socket. Only a STREAM socket in CLOSED state with converted size in 1..TCP_MAX_RX_BUFFER_SIZE changes its buffer. Negative inputs become large size_t values and are rejected. Rejections preserve both buffer and shift; non-short calls preserve errno.

The reviewed profile maximum is 22880, below UINT16_MAX, so accepted requests set the shift to zero. This bound is enforced by the model's static guard and by matching source/header contract guards; the exact-zero claim is not applied to larger configured capacities. The scale helper itself is rechecked over its full original size_t input domain. Production executable C is unchanged.

The containing-context caller passes nineteen supplemental goals and 148 valid properties, including all 21 assertions. Seven other preconditions are Dead because the direct socketSetRxBufferSize(NULL,...) control returns before tcpGetState and tcpComputeWindowScaleFactor. They are explicitly excluded, not counted as proved. Eva proves fifteen assertions directly and WP closes six. Type and input partitions retain every value and avoid interval holes. Checks cover preservation of an unwritten shift on rejected calls, exact accepted effects, arbitrary old state, and untouched context/mutex fields.

Dependency replay uses the original call graph even though the independent target proof expands the socket helper. All six target From clauses, five socket-helper clauses, one TCP-state clause, one scale-helper clause, the errno clause and all four lock/mutex frames validate. No fake old-value dependencies were added.

ASan/UBSan execute 4644867 setter calls and eighty direct helper calls. They span 4096 seeds in six signed partitions including range boundaries, three socket types and states including unknown values, three positions, seven signed lengths, all 256 object patterns and two valid contexts. Full Socket/input frames are checked per call and context frames per seed. Minimal initialization and NULL/containing-context helper controls are included. These finite controls do not exhaust the input domains.

The isolated false received-buffer postcondition is rejected: 62/63 actual-helper goals pass and the added false exact-value obligation fails. check_wp refuses that report. Positive proofs and native controls pass. Wrong-backend and nonempty errno-hook guards reject deliberately mismatched profiles; ten actual custom-hook calls pass. These are expected test rejections. No arbitrary RTOS/hook or general model-consistency claim is made.

Native token/preprocessing equality, strict caller compilation, frozen hashes, 31 policy tests and thirteen feature tests pass. WP reports unsupported inline statement specifications; the original socket helper is independently verified and its expanded body is checked directly. Unrelated function-pointer calls in unselected bodies are outside this closure. Final caller/dependency checkers classify unreachable NULL checks and preserve original-call-graph From validation; only those affected companions were replayed. Raw main logs retain unreviewed_target. Review changes only the selected reviewed flag against the original registry hash. No new axiom or installed-library change was used.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/bsd-receive-buffer-setter-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_bsd_receive_buffer_setter_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_bsd_receive_buffer_setter_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_bsd_receive_buffer_setter_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_bsd_receive_buffer_setter_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
python3 proof/frama-c/codebase/verify_bsd_receive_buffer_setter_helpers.py --run FRESH --out FRESH_HELPERS
~~~
