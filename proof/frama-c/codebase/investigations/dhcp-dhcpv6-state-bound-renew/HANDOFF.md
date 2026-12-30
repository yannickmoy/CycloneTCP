# DHCPv6 Bound / Renew — unreviewed investigation

Both targets remain unaccepted. Independent body obligations, modular calls, combined residual checks and finite native observations are separate. No previous package supplies an accepted provider.

Fixed recorded attempts: 30/31 successful nonempty WP exports; 10/10 completed Eva invocations; 118 commands. Completed Eva is not an alarm-free/general theorem. The first 31 policy and 15 feature tests passed.

## Independent results

- `proof-01/dhcpv6ClientStateBound-original`: 10/20.
- `proof-01/dhcpv6ClientStateRenew-original`: 33/73.
- `proof-01/dhcpv6ClientStateBound-scoped`: 18/22.
- `proof-01/dhcpv6ClientStateRenew-scoped`: 39/75.

## Source and domain

Bound always samples the actual volatile clock before testing infinite T1. Finite T1 converts with a strict `< MAX_DELAY/1000` cutoff and saturation; the wrapped lease-start deadline controls the transition. A due transition writes configStartTime using the cached sample, then ChangeState obtains another sample for timestamp and resets count/timeout/state before invoking the callback. Those two clock samples need not be equal. The candidate requires readable initialized T1 and only finite T1 requires readable initialized leaseStartTime. Infinite, sparse and readonly paths retain unused fields. Transition storage and callback/lifetime obligations remain open.

Renew always samples the clock and reads timestamp/timeout. Only a due branch reads retransmitCount: zero reaches raw transaction-ID generation before Send, positive reaches Send then randomized doubling/cap, and both increment the counter afterward. Send errors are ignored and callback-mutated fields are reread in actual order. Only the future branch reads T2; infinite T2 avoids leaseStartTime, while finite T2 uses the same strict saturation and wrapped-deadline logic before ChangeState(REBIND). Neither target calls CheckTimeout. The Renew candidate requires only initialized readable timer fields; it deliberately does not pretend those fields establish which volatile branch is reached. Late counter/T2/lease storage and initialization remain admitted candidate-domain holes.

Actual no-RTOS clock, state, lock and functional range bodies are selected independently. The clock candidate permits only systemTicks effects with termination/no exits; no return-value, initialization or sample-equality postcondition is added. CheckTimeout is an extra helper diagnostic, not a target call. Actual Send is investigated separately and any flexible-array translation failure remains nonpositive. Typed union warnings, skipped alignment/function-pointer checks, inherited declaration/definition gaps and unfinished helper contracts remain explicit. No primitive body or security property is investigated.

The ten callers include actual Tick dispatch, sparse and readonly infinite Bound, finite Bound state/running assertions, and Renew future data with deliberately unused uninitialized fields. Those entry data are not formal clock premises. Const-local assertions may fold and do not establish write-permission exclusion. Combined Eva/WP can retain only residual or pruned contexts; no modular/combined count is promoted to independent full-body closure. Full seven-column From/Dead/Extern rows and duplicates are retained.

## Native scope

- `native-01`: {"original": {"checks": 562, "ticks": 2, "messages": 0, "callbacks": 2, "locks": 2, "unlocks": 2, "states": [0, 0, 0, 0, 0, 0, 129, 129, 0, 0, 0]}, "scoped": {"checks": 562, "ticks": 2, "messages": 0, "callbacks": 2, "locks": 2, "unlocks": 2, "states": [0, 0, 0, 0, 0, 0, 129, 129, 0, 0, 0]}}.

Both native views use actual source bodies and declared entry observers only. The explicit conversion table covers below, at and above the strict saturation cutoff, very large finite values and infinity. Six clock values and before/at/after deadline deltas exercise unsigned wrap. Context frames distinguish Bound configStartTime changes from Renew preservation, and actual Tick routes reach both handlers. Actual state callbacks mutate state/count/timestamp/configStartTime/clock/interface/netContext; relocking uses the changed pointer. All three NetContext and both interface frames are checked. Finite controlled clocks do not establish equality between arbitrary volatile samples, general initialization safety or arbitrary callback ownership.

Candidate-only controls separate four excluded initial-storage inputs, six admitted late-field/readonly/context-lifetime holes, four deliberately false oracles and two named raw-RNG/Send abort boundaries. Native controls use actual first source/frame/width/region attribution, distinguishing load start from reported invalid address. Bound readonly fails at configStartTime before ChangeState; Renew readonly reaches the state helper write. The context-free controls retain the later actual pointer read after callback. Nonmatches remain nonpositive; no returning Send/error/OOM/backend path is fabricated.

## Provenance

The new fixed 15-second original baseline is diagnostic and has no SDK fingerprint. Every separate setup/identity/proof/native phase captures all 751 installed share files and 32,376 SDK/toolchain files from start; this is not a whole-host/Python-module freeze. Source/contract/driver identities, actual ordered argv and literal CSV continuations remain replayable.

Preparation histories remain unchanged: the unexecuted T2-short fixture was made to end exactly at the field boundary; a preprocessor check involving a typedef-cast macro was replaced by the equivalent C constant-expression ABI guard before setup. Preliminary unexecuted reader offsets were corrected in fresh tools-fixed to measured T1=404, T2=408 and leaseStartTime=400. The actual fixtures already use offsetof. No proof, native or setup retry was used for these reader predictions.

Qualification metadata:
{
  "target_domains": "Bound requires initialized readable T1 and only finite T1 requires readable initialized leaseStartTime. Renew requires initialized readable timer fields only; actual counter is due-only and T2/lease are future-only. No global writable/state/interface/netContext assumptions. Late fields, transition writes and callbacks freeing context remain admitted unsafe candidate-domain cases, not rejected-precondition successes or complete API theorems.",
  "samples": "Both targets always call actual volatile clock, even infinite T1/T2 cases. Bound configStartTime uses first cached sample, while ChangeState obtains another for timestamp. Renew selects deadline with cached sample then ChangeState resamples. No sample equality/value/initialization bridge.",
  "clock": "Fresh initial noRTOS C/H/private candidate terminates true, exits false, assigns systemTicks only; independent real-body/model evidence remains qualified.",
  "helper_model": "Typed union-unsoundness, skipped alignment/function-pointer checks, Send flexible-array translation limitations and unfinished helper contracts retained. CheckTimeout is an extra independent helper diagnostic; neither target calls it. Functional range wrapper only, no primitive body or security objective; native primitive/Send/multicast boundaries abort.",
  "native": "Both-view562checks predicted and checked on closure;16candidate-only controls:4excluded storage,6admitted late counter/T2/readonly/context-lifetime,4false oracles,2abort boundaries. Native byte patterns/ASan do not prove initialization safety. Explicit saturation table and six wrapped clocks/deadline deltas, actual Tick and two state callbacks with mutated netContext/interface/state/count/time/configStartTime, three NetContext and both interface frames. No returning Renew Send/error/OOM/backend or arbitrary callback theorem.",
  "readonly": "Sparse/infinite readonly paths retained. Const-local modular assertions may fold and do not establish writability exclusion; actual read-only failure controls use mprotect and emitted first WRITE attribution.",
  "caller": "Actual Tick and ten direct fixtures; entry future values do not constrain formal volatile samples. Modular entry clauses and combined residual/pruned goals remain separate from independent full-body obligations. Full seven-column From/Dead/Extern statuses retained.",
  "provenance": "Fresh15s diagnostic baseline lacks SDK fingerprint. Every separate setup/identity/proof/native phase captures751shares/32376SDK from start; not a whole-host/Python-module freeze. Preserved unexecuted native T2 boundary and C constant-expression profile-guard preparation edits; preliminary reader offsets corrected in fresh tools-fixed to measured T1=404/T2=408/leaseStart=400 before any reader/proof/native run. No source/contract correction or diagnostic rerun.",
  "refinements": 0,
  "reviewed": false,
  "accepted": false,
  "certified": false
}

Code-finding reconciliation:
{
  "new_production_defect_confirmed": false,
  "candidate_domain_controls": "Minimal-entry candidates admit late counter/T2 storage, readonly transitions and callbacks ending context lifetime. These are candidate specification holes and ownership boundaries, not proof of valid public API misuse or network reachability. No new executable repair applied.",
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
  "source_binding": "Captured snapshot bodies remain unchanged. Prior private parser fixes are not installed or substituted; actual parser/Message return paths are not exercised by these native state fixtures.",
  "reviewed": false,
  "accepted": false,
  "certified": false
}

Replay and read-only validator: `/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-state-bound-renew/REPLAY.md`. All reviewed/accepted/certified flags remain false; coordinator integration is separate.
