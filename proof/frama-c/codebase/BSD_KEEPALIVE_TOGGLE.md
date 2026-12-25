# BSD keep-alive toggle

[Evidence](bsd-keepalive-toggle-results.json), [annotation patch](bsd-keepalive-toggle-annotations.patch).

socketSetSoKeepAliveOption passes **144/144 independent obligations**, including 22 runtime/initialization checks, with the actual socketEnableKeepAlive and embedded osGetSystemTime bodies expanded. Actual helper proofs separately pass **101/101**: socketEnableKeepAlive 84, osGetSystemTime one runtime check, errno 4, netLock/netUnlock 5 each and two empty no-RTOS mutex frame goals. Empty mutex no-RTE exceptions are explicit.

The new wrapper contract preserves legitimate NULL and alias cases. A short length never reads optval, so NULL input is allowed; it returns SOCKET_ERROR and stores EFAULT only for a live socket. Sufficient length requires readable initialized input and returns SOCKET_SUCCESS even for a NULL socket, because the helper's invalid-parameter result is ignored. For a live socket, zero disables keep-alive and preserves the probe count/timestamp; any nonzero signed value normalizes the enabled flag to TRUE, resets probes to zero and initializes the timestamp from the clock. Non-short calls preserve errno.

No input/socket separation is required: input may alias keepAliveEnabled, and that case is verified. Valid object/context and initialized context-pointer requirements are conditional on the paths that use them. The original socket-helper socket/clock separation is propagated. Clock initialization is explicitly required only when a live socket is being enabled. This is a newly reviewed contract replacing a generated placeholder, with these caller obligations stated rather than hidden.

There is no assumed clock contract. The target and actual helper expand the pinned Common/os_port_none.c clock with host-OS branches disabled and the default identity conversion. A parsed-body audit confirms no remaining clock call, the actual systemTicks read in both functions, and no clock statement/declaration specification. The addressable systemTicks setting is explicit. The contract does not equate the timestamp to a volatile clock's value at function exit and does not establish clock accuracy or concurrent-update behavior.

The containing-context caller passes eighteen supplemental goals and 158 valid properties, including all 23 assertions. Two other preconditions are Dead because the direct socketEnableKeepAlive(NULL,...) control returns before either lock call; they are excluded, not counted as proved. Eva proves eighteen assertions directly and WP closes five. Controls include NULL socket/input combinations, minimally initialized short/disabled cases, full signed lengths/input/old flags/errno, full uint32 probe/time/clock fields and input aliasing. Unrelated socket and mutex fields remain unwritten.

Dependency analysis retains the original helper and clock bodies. All ten target From clauses, seven keep-alive-helper clauses, the errno clause and all four lock/mutex frames validate. Clock dependencies are derived from the actual body, without an added clock From assumption.

ASan/UBSan execute 1003525 setter calls and sixty direct helper calls: 4096 seeds, five signed input values including extremes, three positions, seven signed lengths, NULL/live sockets, all 256 object patterns and complete Socket/input/context/clock frames. The additional matrix aliases input with keepAliveEnabled. Five minimal controls and direct NULL/containing-context helpers over six clock values are included. Exact native timestamp checks are finite sequential tests, not a concurrency proof.

An isolated false enabled-flag postcondition is rejected: 83/84 actual-helper goals pass and the enabled-value postcondition fails. check_wp refuses that report. Positive proofs and native controls pass. Wrong-backend and nonempty errno-hook guards reject deliberately mismatched profiles; ten actual custom-hook calls pass. These are expected test rejections, not an automatic safety denial.

Native token/preprocessing equality, strict caller compilation, frozen hashes, 31 policy tests and thirteen feature tests pass. WP reports unsupported inline statement specifications for the keep-alive helper; its original body is independently proved and the expanded executable body is checked directly. Unrelated function-pointer calls in unselected bodies are outside this closure. Final caller/dependency checkers classify unreachable NULL checks and preserve original-call-graph From validation; only those affected companions were replayed. Raw main logs retain unreviewed_target. Review changes only the selected reviewed flag against the original registry hash. No executable C, new axiom or installed-library change was used.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/bsd-keepalive-toggle-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_bsd_keepalive_toggle_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_bsd_keepalive_toggle_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_bsd_keepalive_toggle_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_bsd_keepalive_toggle_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
python3 proof/frama-c/codebase/verify_bsd_keepalive_toggle_helpers.py --run FRESH --out FRESH_HELPERS
~~~
