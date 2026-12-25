# LLDP and MQTT-SN trace profiles

[Evidence](trace-noops-results.json), [annotation patch](trace-noops-annotations.patch).

**lldpFsmError is proved and registered for the existing profile below ERROR tracing.** Its compiled body is empty:1/1 independent frame goal,3/3 caller goals and11 selected Valid properties. Its no-direct-RTE exception is backed by inspection of the actual parsed body. This establishes no state-machine transition or logging behavior.

The three MQTT-SN functions have a different default profile: the standard runner deliberately enables DEBUG for mqtt_sn_debug.c. **mqttSnDumpWillMsg, mqttSnDumpWillMsgUpd and mqttSnDumpPingReq remain unproved and unregistered in that profile.** Their reports are2/3,2/3 and2/4, respectively; the two Valid goals are merely the vacuous unresolved-fallback termination/exit clauses, not a functional proof. fprintf preconditions remain open, debugDisplayArray has no reviewed imported specification, and Frama-C reports size_t/unsigned-int variadic conversion in thisx86_64 logging profile.

A clearly marked supplementary trace0 profile proves each MQTT-SN function's constant-success, no-memory-effects behavior:2/2 independent goals,3/3 caller goals and15selected Valid properties each. All three return-value From clauses validate. LLDP has no From locations; its assigns-nothing clause validates. No default feature selector was changed, and the supplemental proof is not used to register the DEBUG targets. Low-trace and logging contracts are guarded in both definition and declaration, with identical copies. Logging-enabled branches retain an explicitly unresolved fallback.

All low-trace contracts require no readable or writable input storage. They retainNULL, one-past pointers, unwritten pointed-to objects and read-only unwritten objects; MQTT-SN also retains the complete size_t length domain. Callers verify untouched initialization state and arbitrary stored markers. Every compiled target body is checked to contain only return or constant return, including Frama-C's literal-return temporary normalization. There are no actual accesses, arithmetic or calls requiring a runtime guard; zero RTE goals are explicitly justified rather than counted as missing proofs. Four negative callers validate real behavior and reject false initialization/return claims.

The enabled PINGREQ implementation passes message to%s and does not use length to bound that read. Two native terminated-string controls succeed at length0 andSIZE_MAX. A separate deliberately unterminated one-byte allocation, also passed with length0, triggers the expected ASan heap-buffer-overflow in the actual routine. This demonstrates the logging path needs a terminated-string requirement; it does not establish packet-path reachability or production exploitability. The diagnostic uses actual no-RTOS scheduler helpers, without stubs, and changes no production code.

ASan/UBSan pass **19,984 low-trace calls**:1540LLDP calls over patterned complete objects and18,444MQTT-SN calls over all byte patterns, three offsets, eight length boundaries andNULL/fresh/one-past/read-only controls. Complete input frames are checked. Default global sanitizer instrumentation remains enabled. All four logging-threshold branches are separately parsed and native-preprocessed; fprintf and scheduler calls remain, with array-display calls for the two WILLMSG variants. Their effects and termination are outside the accepted theorem.

The original low-trace baseline was supplemental, not the standard DEBUG-file profile. Guards exposed that distinction in the first companion runs; those failures remain in the evidence. The derived profile records its parent source manifest and exact config/argv changes. Its first native checker rejected Frama-C's harmless normalized return temporary; after correcting only that checker, a fresh complete native companion passes. Earlier incomplete driver results are not relabeled. Strict caller types, preprocessing/token equivalence, frozen input checks,31 policy tests and14 feature tests pass. Only the LLDP reviewed flag changed after validation; no executable C, installed model or proof axiom changed.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/trace-noops-selection.json --out FRESH_DEFAULT --jobs 2 --prover-jobs 2 --timeout 1 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_trace_noops_low_profile.py --run FRESH_DEFAULT --out FRESH_SUPPLEMENTARY_LOW
~~~

The default run remains nonzero for the three logging-enabled MQTT-SN targets. The supplementary driver performs fresh independent, context, dependency, native and logging-branch checks under its explicit derived configuration.
