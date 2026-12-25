# NTS NTP-phase timeout and retransmission

[Evidence](nts-ntp-timeout-results.json), [annotation patch](nts-ntp-timeout-annotations.patch).

**ntsClientCheckNtpTimeout passes all 43 independent goals**, including 24 runtime/initialization checks. Actual state/clock helpers pass ten goals. The caller closes eight supplemental goals and all 73 selected properties, including ten assertions. All four target and two state-helper From clauses validate. The target is registered for the no-RTOS profile.

The contract retains the full uint32 domain for both timer pairs. Only those fields and the clock need initialization; the old state and timestamp can be unwritten. The result is timeout, would-block or successful retry. On retry, state becomes NTP_SENDING and state/timestamp become initialized; the retry interval equals the original code's uint32 doubling followed by the configured cap. Without retry, the interval, state and timestamp values and initialization status are preserved. Other storage is framed.

Unsigned doubling occurs before the 15,000-unit cap. In particular, 0x80000000 doubles to zero modulo 2^32, while UINT32_MAX doubles to 0xFFFFFFFE and is capped. The specification and native oracle preserve this behavior; no artificial upper bound on the old interval or executable fix was introduced.

Initially, From validated two target clauses but rejected the state/timestamp clauses for missing direct dependencies. Those fields retain their old values on non-retry paths. Adding their own old locations as dependencies closed all six target/helper clauses in an isolated matching C/header view. The correction was adopted and the full affected independent, caller, helper, dependency and native checks were replayed. It changes no precondition, postcondition, assigned region or executable statement.

ASan/UBSan pass 294,917 calls. The main matrix covers three timestamp partitions, all 256 old context byte patterns, six primary timeout and eight retry interval choices, and eight offsets at signed-comparison boundaries. It reaches 147,456 primary-timeout, 73,722 would-block and 73,734 retry cases. Five additional minimally initialized controls include zero and overflowing retry intervals. An independent uint64 modulo/sign-threshold oracle checks the result and all changed fields; complete context and tick frames are compared.

The negative control falsely requires a retry interval strictly below the cap. That postcondition is rejected while all nine real postconditions pass. Both initial and corrected-contract negative runs are retained.

The actual pinned no-RTOS clock and state-change bodies are inlined; no clock model contract is imported. A generated inlined statement specification is skipped by WP, but actual writes/calls remain checked and the state helper separately passes nine goals. TLS callback warnings in other NTS functions are outside this call path. Generic alignment/function-pointer limitations remain visible. There is no interrupt/concurrency or exact-time-at-exit claim, and the RTOS branch is not certified.

Strict native caller builds, token/preprocessing equality, stable hashes, 31 policy tests and 14 feature tests pass. No installed model or feature selector changed. Registration changes only this target's reviewed flags. Historical proofs for other functions remain bound to their own recorded source hashes.

Replay from CycloneTCP into a fresh output directory:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/nts-ntp-timeout-selection.json --out FRESH --jobs 2 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
~~~

Companion drivers: verify_nts_ntp_timeout_{context,dependencies,helpers,native,native_contexts}.py with --run FRESH --out FRESH_MODE. Candidate and negative-control commands are preserved under out-nts-ntp-timeout-next.
