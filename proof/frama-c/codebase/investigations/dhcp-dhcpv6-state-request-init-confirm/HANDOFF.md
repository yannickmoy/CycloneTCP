# DHCPv6 Request / InitConfirm — unreviewed investigation

Both targets remain unaccepted. No initial helper or previous package supplies an accepted provider. Independent target/helper schedules, modular and combined callers, and finite native observations remain separate.

Fixed recorded attempts: 50/51 successful nonempty WP exports; 15/15 completed Eva invocations; 219 commands. Completed Eva is not an alarm-free/general theorem. The first 31 policy and 15 feature tests passed.

## Independent results

- `proof-01/dhcpv6ClientStateInitConfirm-original`: 4/22.
- `proof-01/dhcpv6ClientStateRequest-original`: 25/61.
- `proof-01/dhcpv6ClientStateInitConfirm-scoped`: 63/73.
- `proof-01/dhcpv6ClientStateRequest-scoped`: 25/61.
- `clock-proof-01/dhcpv6ClientStateInitConfirm-scoped`: 70/79.
- `clock-proof-01/dhcpv6ClientStateRequest-scoped`: 29/61.

## Source and contract scope

InitConfirm caches interface before reading running. Its four guarded entry requirements preserve stopped and link-down paths without pointed-interface/netContext requirements when unused. Quiet behaviors propose no writes; a complete/disjoint preferred behavior carries no frame guarantee. Unlike StateInit, there is no IA flush: preferred InitConfirm reaches the actual functional range wrapper before configStartTime, timeoutEventDone and ChangeState(CONFIRM). The preferred path remains admitted and unresolved.

Request samples the actual volatile clock before the wrapped timestamp+timeout test. Its broad candidate requires only initialized readable timer fields; it leaves due-dependent count/state/storage/callback requirements open, rather than excluding legitimate future/readonly inputs globally. Count zero generates a transaction ID and calls SendMessage; intermediate count calls SendMessage and updates timeout/count; exhausted count calls ChangeState(INIT). Send return is ignored. Every path subsequently calls actual CheckTimeout. Cached first time, later callback-mutated fields and second/third samples stay distinct.

The retained native exhausted cases do not exercise normal returning send, allocation failure, random generation or arbitrary callbacks. Unsigned doubling, tenth adjustments, deadline addition and count increments are analyzed as actual C arithmetic; no stable-clock, initialization or security property is assumed. The functional range wrapper uses an opaque primitive interface formally and an explicitly aborting native boundary. No primitive body is investigated.

The getter annotation is a fresh guarded state-field/NULL-result candidate, selected independently in this batch. Its C definition/private prototype match; public ipv6.h remains plain because that declaration is parsed before complete NetInterface. Model-qualified helper counts do not close all callers or public contracts. Other existing declaration/definition/private mismatches and Typed union/skipped-check warnings remain in raw evidence.

Actual Tick and sparse direct/ordinary fixtures are included. The extracted netTick artifact is unused. Finite future native clocks are not formal volatile-clock premises; combined results can contain only residual termination/exits after Eva and are never relabeled independent RTE/body proofs. Full From/Dead/Extern CSV statuses remain available.

## Native observations

- `native-01`: {"original": {"checks": 162, "ticks": 2, "messages": 0, "callbacks": 2, "locks": 2, "unlocks": 2, "states": [0, 0, 27, 26, 0, 0, 0, 0, 0, 0, 0]}, "scoped": {"checks": 162, "ticks": 2, "messages": 0, "callbacks": 2, "locks": 2, "unlocks": 2, "states": [0, 0, 27, 26, 0, 0, 0, 0, 0, 0, 0]}}.
- `clock-native-01`: {"original": {"checks": 168, "ticks": 2, "messages": 0, "callbacks": 2, "locks": 2, "unlocks": 2, "states": [0, 0, 27, 26, 0, 0, 0, 0, 0, 0, 0]}, "scoped": {"checks": 168, "ticks": 2, "messages": 0, "callbacks": 2, "locks": 2, "unlocks": 2, "states": [0, 0, 27, 26, 0, 0, 0, 0, 0, 0, 0]}}.

Original/scoped fixtures cover readonly and sparse InitConfirm early returns, Request future/exhaustion including count UINT_MAX and wrapped clock values, ordinary Tick dispatch, actual state/timeout callbacks, all three replacement NetContext frames, both interface frames and degenerate NULL-context range calls. The six-event unlock/callback/relock trace observes actual changed lock arguments; this is a finite fixture, not reentrancy/lifetime preservation. Native byte patterns and ASan/UBSan do not detect general uninitialized-memory use.

Candidate-only controls separate missing storage, admitted Request readonly/lifetime holes, false result oracles and four named abort boundaries. In particular preferred readonly InitConfirm reaches the random exclusion before any target write: it is not the previous Init flush-write witness. Actual first source/frame and read geometry are checked against preexecution source/layout predictions. Full Send/backend and arbitrary-callback domains remain unresolved.

## Provenance and limitations

The fresh 15-second original baseline is diagnostic and has no SDK fingerprint. Every separate setup/identity/proof/native phase captures all 751 installed share files and 32,376 SDK/toolchain files. The wrapper historical no_retroactive_primary_or_parse_capture field does not negate these captures from first separate setup. This is not a whole-host/Python-module freeze. Actual original TU-local Send option-list initializer is included, source bodies and preprocessing checked; no previous failed extraction or saved state is reused.

Qualification metadata:
{
  "target_domain": "Initial guarded InitConfirm preserves stopped/link-down/notpreferred paths; preferred writes/callbacks remain admitted. Request admits full due/send/count/callback domain with only timer entry requirements. Admitted holes are not rejected-precondition successes.",
  "getter": "Guarded state-field/NULL/result candidate, exact C/private only; public ipv6.h plain before complete NetInterface. Fresh helper export is not accepted closure under all model/caller assumptions.",
  "clock": "Actual first/helper volatile samples. Candidate permits systemTicks effects while preserving unrelated storage; no returned value, clock equality or initialization premise. Exact Common C/H/private matches only in measured no-RTOS profile; not a full-platform certificate.",
  "helper_model": "Typed union-unsoundness, skipped alignment/function-pointer checks and actual Send flexible-array limitations remain schedule-specific. Opaque primitive interface functional only, no primitive/security investigation.",
  "native": "Initial both-view162 checks and candidate-only15 controls; clock-refined both-view168 checks and candidate-only16 controls (six added global-frame/sample observations and false-clock result). Neither establishes arbitrary callbacks, lifetime preservation, normal Send/OOM/random/multicast return, or uninitialized-memory safety.",
  "caller": "Actual Tick + sparse fixtures; netTick not compiled. Combined residual goals and all raw seven-column From/Dead/Extern statuses distinct from independent full-body closure.",
  "provenance": "Fresh diagnostic15s baseline lacks SDK fingerprint. All eight separate setup/identity/proof/native phases capture751shares/32376SDK from start; exact before/after inputs, argv, strict reports/full CSV and controls retained. Not whole-host/Python-module freeze. Initial1983-file seal remains unchanged.",
  "refinements": 1,
  "reviewed": false,
  "accepted": false,
  "certified": false,
  "refinement_history": "Initial Request original and scoped exports have identical25/61 statuses. Original clock lacks assigns. One clock-frame refinement follows sealed initial closure. Prior assigns-nothing preparation was not parsed or substantively executed; corrected frame allows systemTicks effects. Targets and other helper clauses/bodies unchanged. No second refinement."
}

Code-finding reconciliation:
{
  "new_production_defect_confirmed": false,
  "candidate_domain_controls": "Broad timer-only Request candidate admits readonly due writes and callback-ending context lifetime; these are candidate specification holes, not proof of valid public API misuse or network reachability. Preferred InitConfirm does not reproduce prior Init pre-random flush write.",
  "known_private_parser_repairs": [
    {
      "path": "/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-ia-cursor-fix/fixes/dhcpv6-ia-na-cursor/implementation.patch",
      "sha256": "b01a2d89cfac94cd02e40c172abe74cf91fd082a283b90cc9f3010ee8cc7c9c1",
      "installed_in_this_snapshot": false,
      "owner": "coordinator serialized main integration"
    },
    {
      "path": "/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-advertise-reply-cursor-fix/fixes/dhcpv6-client-option-cursors/implementation.patch",
      "sha256": "0a7216bc2d6d13f9d74ff26edd6b15a894fc281cc21101cb58de1c8c11358310",
      "installed_in_this_snapshot": false,
      "owner": "coordinator serialized main integration"
    }
  ],
  "source_binding": "All current views use captured snapshot bodies; prior private cursor variants are not installed or substituted. Selected parser bodies do not have returning native Message/parser execution in this batch.",
  "reviewed": false,
  "accepted": false,
  "certified": false
}

Replay and read-only validator: `/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-state-request-init-confirm/REPLAY_CLOCK.md`. All published flags stay false; coordinator integration/acceptance is separate.

## Single clock-frame refinement

The initial Request candidate exported the same 25/61 statuses as the original: missing clock assigns allowed modular loss of timer facts. The final candidate adds only a no-RTOS osGetSystemTime C/H/private contract: termination, no exits and assigns systemTicks. It deliberately permits clock changes and supplies no return-value, initialization or equality premise. Both target domains and every executable body remain unchanged. The earlier assigns-nothing preparation is retained but was never parsed, proved or run natively.

Independent clock, state/time helpers, selected modular and combined callers, a false clock-result assertion, and the original-clock frame comparison are separately reported. Six additional native global-frame/sample observations are finite and do not establish volatile sample equality. Any residual clock/helper/caller obligations remain open, even when a caller cut closes. No second refinement was attempted.
