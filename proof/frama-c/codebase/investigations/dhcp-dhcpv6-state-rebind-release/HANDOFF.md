# DHCPv6 Rebind / Release — unreviewed investigation

Both targets remain unaccepted. Independent body obligations, modular calls, combined residual checks and finite native observations are separate. No previous package supplies an accepted provider.

Fixed recorded attempts: 30/34 successful nonempty WP exports; 10/10 completed Eva invocations; 124 commands. Completed Eva is not an alarm-free/general theorem. The first 31 policy and 15 feature tests passed.

## Independent results

- `proof-01/dhcpv6ClientStateRebind-original`: no successful exported schedule.
- `proof-01/dhcpv6ClientStateRelease-original`: 20/50.
- `proof-01/dhcpv6ClientStateRebind-scoped`: no successful exported schedule.
- `proof-01/dhcpv6ClientStateRelease-scoped`: 26/52.
- `inventory-01/dhcpv6ClientStateRebind-original`: 21/79.
- `inventory-01/dhcpv6ClientStateRebind-scoped`: 29/81.

The two original portfolio Rebind attempts timed out at120seconds without JSON. A separately captured Qed-only inventory pass then selected the entire unchanged original/scoped Rebind schedules to record exact identities and residue. No source, contract, property selection, assumption, timeout increase or native rerun is introduced. Inventory statuses are diagnostic and do not repair the historical timeouts. Contract refinements:0; investigation follow-ups:1.

## Source and domain

Rebind reads and caches the interface pointer before sampling the actual volatile clock. Its due branches read count, reach actual raw transaction-ID generation or Send, calculate retry delay and increment the reread count. Native primitive/Send boundaries abort; no returning backend or OOM success is supplied. The future branch loops over reached client entries. Only positive validLifetime reaches the actual IPv6 getter. Each INVALID result calls ChangeState(INIT) and the loop continues. The cached interface persists across callbacks even if context->interface changes; subsequent callback arguments use the changed context field. The initial candidate requires only initialized readable interface-pointer and timer storage, preserving zero-lifetime future paths with NULL unused interface. Reached lifetime/address/getter validity, callback ownership and transition writes remain open.

Release always samples the actual clock and reads timer fields, then reads count only when due. Zero count reaches raw transaction-ID generation before Send; positive counts below REL_MAX_RC reach Send and randomized retry. Real Send errors are ignored. Exhausted count writes running FALSE before ChangeState(INIT). A state callback can restore running TRUE or change state/time/pointers; the target does not restore FALSE after the callback. Its initial candidate requires only initialized readable timers, preserving legitimate future readonly and unused-field cases. Due count, write permissions and callback lifetime remain open. Neither target calls CheckTimeout.

Each actual ChangeState invocation obtains another volatile sample. The native Rebind callback changes the clock between two state helper calls to distinguish those samples; no formal clock equality/value/initialization bridge is introduced. The fresh matched noRTOS C/H/private clock candidate permits only systemTicks effects with termination/no exits. Actual getter, range wrapper, state/time and lock bodies are independently selected. Existing helper declaration/definition gaps, getter initialization/union/memcmp model issues, skipped alignment/function-pointer checks and Send translation failures remain explicit. No primitive or security property is investigated.

The ten callers include actual Tick, sparse and readonly zero-lifetime Rebind, future Release, actual getter/Rebind, exhausted Release state/running assertions, and clock/range controls. Future values in fixture entry data do not establish which actual volatile branch is reached. Const-local assertions may fold and do not establish writability exclusion. Combined Eva/WP retains residual or pruned contexts; modular and combined counts are not independent general-body closure. Full seven-column From/Dead/Extern rows, continuations and duplicates are authoritative.

## Native scope

- `native-01`: {"original": {"checks": 461, "ticks": 2, "messages": 0, "callbacks": 3, "locks": 3, "unlocks": 3, "states": [0, 0, 0, 0, 0, 0, 0, 0, 99, 57, 0]}, "scoped": {"checks": 461, "ticks": 2, "messages": 0, "callbacks": 3, "locks": 3, "unlocks": 3, "states": [0, 0, 0, 0, 0, 0, 0, 0, 99, 57, 0]}}.

Both native views retain actual bodies and declared entry observers only. Six clock values, two active-lifetime bits and two matched-address bits exercise real Rebind getter branches. Release covers count at the limit, above it and UINT_MAX, with wrapped before/at/after deadlines. Complete context/interface frames and readonly quiet cases are checked. Actual Tick dispatch reaches both targets.

Two callbacks within one Rebind call discriminate the original cached interface from the changed context interface: the replacement interface contains preferred matching entries, but the next getter still sees the original invalid entries. Each state callback sees the reread context interface. Clock mutation separates first and second helper samples. The Release callback observes running FALSE and restores TRUE. Actual unlock/callback/relock argument order is checked, together with all three NetContext and both interface frames. These are finite observations, not arbitrary alias, initialization, reentrancy or ownership guarantees.

The 19 candidate-only controls separate four excluded initial-storage cases, seven admitted late-count/lifetime/readonly/context-or-cached-interface lifetime cases, four false oracles and four named raw-RNG/Send abort boundaries. The cached-interface case frees only the original interface while keeping the context live; its actual next getter read must match the predicted source and allocation geometry. Controls that free the context in a callback retain the later actual context-pointer reread. Release readonly faults at the running write before ChangeState, while Rebind readonly reaches the state helper write. The validator retains actual first fault/frame/source hash, access width, load start and reported invalid address separately. Nonmatches remain nonpositive.

Native byte patterns and ASan do not prove initialized abstract C values or general callback safety. No returning Send/error/OOM/backend path is fabricated, and no new production defect is inferred from deliberately admitted contract-domain or ownership violations.

## Provenance

The new fixed 15-second original baseline is diagnostic and has no SDK fingerprint. Every separate setup/identity/proof/native phase captures all 751 installed share files and 32,376 SDK/toolchain files from start; this is not a whole-host/Python-module freeze. Original source and actual helper bodies, matched target/clock C/H/private annotations, strict preprocessing identities, exact ordered commands and literal report bytes remain source-bound.

Qualification metadata:
{
  "target_domains": "Rebind requires initialized readable interface pointer and timer fields only; pointed interface remains unused on zero-lifetime future paths. Release requires initialized readable timers only, preserving future readonly storage and unused count/other fields. Late due count, reached lifetime/address/getter validity, transition writes and callback lifetimes remain admitted domain holes, not rejected-precondition successes or complete API theorems.",
  "samples": "Both targets use actual volatile clock. Rebind caches interface before clock; each ChangeState resamples independently. Native callback changes the clock between first and second state helper calls. No equality/value/init bridge.",
  "clock": "Fresh matched noRTOS C/H/private candidate terminates true/exits false/assigns systemTicks only, independently checked with actual body; unresolved model obligations remain.",
  "helper_model": "Actual getter/range/state/time/locks selected; inherited C/H/private getter/model/initialization and Typed union/skipped-check gaps retained. Send formal body separate; native primitive/Send/multicast abort-only. CheckTimeout extra helper diagnostic, neither target calls it. Functional range semantics only, no primitive/security analysis.",
  "native": "Both-view461checks predicted;19candidate-only controls:4excluded initial storage,7admitted lifetime/count/readonly/context-or-cached-interface lifetime,4false oracles,4abort boundaries. Three actual state callbacks: two Rebind callbacks discriminate cached versus changed interface and resample actual clock; Release callback restores runningTRUE after runningFALSE. Three NetContext and both interface frames. No returning send/error/OOM path, initialization or arbitrary callback theorem. Predictions must match raw closure.",
  "readonly": "Sparse zero-lifetime Rebind and future Release readonly paths retained. Const-local WP assertions may fold and do not establish exclusion; mprotect controls bind actual first WRITE.",
  "caller": "Actual Tick plus ten direct fixtures; entry future values do not constrain formal volatile samples. Modular entry and combined residual/pruned goals remain separate from independent full-body obligations. Full seven-column From/Dead/Extern/duplicate rows retained.",
  "provenance": "Fresh15s diagnostic baseline lacks SDK fingerprint. Every separate setup/identity/proof/native phase captures751shares/32376SDK from start; not a whole-host/Python-module freeze. Actual original source/helper bodies and fresh matched target/clock declarations pinned. No transfer from prior scopes.",
  "refinements": 0,
  "reviewed": false,
  "accepted": false,
  "certified": false,
  "initial_eva_observation": {
    "scope": "Read-only inspection of already completed first Eva fixtures, not a separately captured validator or proof. Full final recorded validator retains exact raw reports.",
    "sparse_rebind": "Actual volatile sample admits due branch; initialization alarm at retransmitCount read stops propagation on that branch. Entry timestamp=1 is not a formal future-clock premise. Future zero-lifetime path and Dead/pruned contexts stay separate.",
    "log": "/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-state-rebind-release/proof-01/scoped-proofRebindZeroSparse-eva/command.log",
    "log_sha256": "ae628e62bab893144b54b84e4dcf86dd37b968557afc172c87a3b6e31e401ca8",
    "source": "/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-state-rebind-release/primary/scoped/formal-unit.c",
    "source_sha256": "3ebf1e5f32397a64a1941ec6113ece085789fb9d935bb0e73daf2db2b2782551",
    "line": 2494,
    "literal": "if(context->retransmitCount == 0)",
    "exhausted_release": "Eva reports release_running assertion Unknown. Keep the actual conditional assertion and source semantics separate from proof status."
  },
  "inventory": {
    "phase": "inventory-01",
    "scope": "One Qed-only inventory pass over unchanged original/scoped Rebind after both portfolio attempts hit120s with noJSON. Same complete properties, sources/contracts/config/limits, no assumption or domain change. Preserve source/driver diff and two failed original schedules.",
    "counts": "Goal inventory and Qed statuses remain separate from original portfolio attempts and full independent provider closure. Native not rerun because executable/fixture inputs unchanged.",
    "contract_refinements": 0,
    "investigation_followups": 1
  }
}

Code-finding reconciliation:
{
  "new_production_defect_confirmed": false,
  "candidate_domain_controls": "Minimal-entry candidates admit reached lifetime/count storage, readonly transitions and callbacks ending context or cached-interface lifetime. These are candidate specification holes and ownership boundaries, not proof of valid public API misuse or network reachability. No new executable repair applied.",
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

Replay and read-only validator: `/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-state-rebind-release/REPLAY.md`. All reviewed/accepted/certified flags remain false; coordinator integration is separate.
